import assert from 'node:assert/strict';
import {
  mergeArenaHistory,
  mergeArenaMistakes,
  mergeArenaStatePayload,
  buildAttemptRecord,
  computeMistakesFromGrade,
  gradeExamSession,
} from '../src/utils/examArenaUtils.js';
import {
  LONG_TERM_SEMESTER,
  normalizeCourseAlias,
  inferItemSemester,
  collectSemesterOptions,
  isItemArchived,
  buildCourseSemesterMap,
  buildArchivedCourseSet,
} from '../src/utils/academicUtils.js';

// 1. mergeArenaHistory: equal-length distinct attempts from two devices MUST both survive
{
  const local = [{ id: 'att-web-1', subject: '作業系統', percentage: 30, updatedAt: '2026-12-24T08:00:00Z' }];
  const remote = [{ id: 'att-desk-1', subject: '經濟學', percentage: 70, updatedAt: '2026-12-24T07:00:00Z' }];
  const merged = mergeArenaHistory(local, remote);
  assert.equal(merged.length, 2, 'Equal-length distinct attempts must both be preserved');
  assert.equal(merged[0].id, 'att-web-1', 'Newest attempt should sort first');
}

// 2. mergeArenaHistory: same attemptId upgrades partial_review -> graded cleanly
{
  const partial = [{ id: 'att-os-1', status: 'partial_review', pendingCount: 8, percentage: 24, updatedAt: '2026-12-24T08:00:00Z' }];
  const graded = [{ id: 'att-os-1', status: 'graded', pendingCount: 0, percentage: 86, updatedAt: '2026-12-24T09:00:00Z' }];
  const merged = mergeArenaHistory(partial, graded);
  assert.equal(merged.length, 1);
  assert.equal(merged[0].status, 'graded');
  assert.equal(merged[0].pendingCount, 0);
  assert.equal(merged[0].percentage, 86);
}

// 3. computeMistakesFromGrade: skips pending calculation questions and never double-counts attemptId
{
  const exam = {
    id: 'os-test',
    title: 'OS Mock',
    subject: '作業系統',
    questions: [
      { id: 'q1', type: 'mcq', points: 3, chapter: 'Ch6', answer: 'C' },
      { id: 'q2', type: 'calculation', points: 10, chapter: 'Ch7', answer: '42' },
    ],
  };
  const responsesPartial = {
    q1: { answer: 'A', confidence: 'confident' },
    q2: { answer: 'some work', confidence: 'guessed' }, // pending!
  };
  const gradePartial = gradeExamSession(exam, responsesPartial);
  assert.equal(gradePartial.pendingCount, 1);
  const att = buildAttemptRecord({ id: 'att-1', exam, grade: gradePartial });
  assert.equal(att.status, 'partial_review');
  assert.equal(att.pendingCount, 1);

  const m1 = computeMistakesFromGrade({
    exam,
    responses: responsesPartial,
    grade: gradePartial,
    attemptId: 'att-1',
    existingMistakes: [],
  });
  assert.equal(m1.length, 1, 'Pending calculation question must not prematurely become a wrong mistake');
  assert.equal(m1[0].missCount, 1);

  // Re-save same attemptId after finishing q2 self-grade
  const responsesDone = {
    q1: { answer: 'A', confidence: 'confident' },
    q2: { answer: 'some work', confidence: 'guessed', selfGrade: 'wrong' },
  };
  const gradeDone = gradeExamSession(exam, responsesDone);
  assert.equal(gradeDone.pendingCount, 0);
  const m2 = computeMistakesFromGrade({
    exam,
    responses: responsesDone,
    grade: gradeDone,
    attemptId: 'att-1',
    existingMistakes: m1,
  });
  assert.equal(m2.length, 2);
  const q1Rec = m2.find((m) => m.question.id === 'q1');
  const q2Rec = m2.find((m) => m.question.id === 'q2');
  assert.equal(q1Rec.missCount, 1, 'Re-saving same attemptId must not double-increment missCount');
  assert.equal(q2Rec.missCount, 1);
}

// 4. mergeArenaStatePayload: unfinished drafts, legacy review migration, and tombstones
{
  const local = {
    history: [{ id: 'att-a', updatedAt: '2026-12-24T08:00:00Z' }],
    mistakes: [],
    drafts: {
      'ex-1': { examId: 'ex-1', currentIndex: 4, responses: { q1: { answer: 'B' } }, savedAt: '2026-12-24T08:10:00Z' },
      'ex-deleted': { examId: 'ex-deleted', currentIndex: 1, savedAt: '2026-12-24T07:00:00Z' },
    },
    legacyReviewDraft: {
      exam: { id: 'os-1', title: 'OS Final', subject: '作業系統', questions: [] },
      responses: { q1: { answer: 'C' } },
      savedAt: '2026-12-24T08:15:00Z',
    },
    deletedDrafts: {},
    deletedReviewDrafts: {},
  };
  const remote = {
    history: [{ id: 'att-b', updatedAt: '2026-12-24T08:05:00Z' }],
    mistakes: [{ key: 'k1', missCount: 2, recordedAttemptIds: ['att-b'], lastMissedAt: '2026-12-24' }],
    drafts: {
      'ex-1': { examId: 'ex-1', currentIndex: 6, responses: { q1: { answer: 'C' } }, savedAt: '2026-12-24T08:20:00Z' },
      'ex-2': { examId: 'ex-2', currentIndex: 2, savedAt: '2026-12-24T08:00:00Z' },
    },
    reviewDrafts: {},
    deletedDrafts: { 'ex-deleted': '2026-12-24T08:00:00Z' },
    deletedReviewDrafts: {},
  };
  const merged = mergeArenaStatePayload(local, remote);
  assert.equal(merged.history.length, 2);
  assert.equal(merged.mistakes.length, 1);
  assert.equal(merged.drafts['ex-1'].currentIndex, 6, 'Newer remote draft must win');
  assert.equal(merged.drafts['ex-2'].currentIndex, 2, 'Remote-only unfinished draft must appear');
  assert.equal(merged.drafts['ex-deleted'], undefined, 'Tombstone newer than draft must prevent resurrection');
  assert.ok(merged.reviewDrafts['rev-os-1'], 'Legacy single review draft must migrate cleanly');
}

// 5. Academic semester/archive/alias helpers
{
  assert.equal(normalizeCourseAlias('NCU_Economics', 'Test_Bank/Exam_paper/NCU_Economics/a.md'), '經濟學');
  assert.equal(normalizeCourseAlias('Prob_Stat', 'Test_Bank/Exam_paper/Prob_Stat/a.md'), '統計學');
  assert.equal(normalizeCourseAlias('資料結構', 'Study_Materials/資料結構/Trees_教材.md'), '資料與檔案結構');
  assert.equal(normalizeCourseAlias('台聯大計算機概論', 'Study_Materials/台聯大計算機概論/Chapter_2_教材.md'), '計算機概論');
  assert.equal(normalizeCourseAlias('Transfer', 'Test_Bank/Exam_paper/Transfer/微積分/a.md'), '微積分');
  assert.equal(normalizeCourseAlias('Transfer', 'Test_Bank/Exam_paper/Transfer/UST_Transfer_English/a.md'), '英文');

  const tracker = {
    current_semester: '115-2',
    courses: [
      { name: '作業系統', semester: '115-1', archived: true },
      { name: '演算法', semester: '115-2', archived: false },
      { name: '台聯大/台大轉學考', semester: LONG_TERM_SEMESTER, archived: false },
    ],
    deliverables: [
      { course: '作業系統', path: 'Study_Materials/作業系統/Chapter_1_教材.md' },
      { course: '微積分', path: 'Test_Bank/Exam_paper/Transfer/微積分/a.md' },
    ],
  };
  const semMap = buildCourseSemesterMap(tracker);
  const archSet = buildArchivedCourseSet(tracker);
  assert.equal(inferItemSemester(tracker.deliverables[0], semMap, '115-2'), '115-1');
  assert.equal(inferItemSemester(tracker.deliverables[1], semMap, '115-2'), LONG_TERM_SEMESTER);
  assert.equal(isItemArchived(tracker.deliverables[0], archSet), true);
  assert.equal(isItemArchived(tracker.deliverables[1], archSet), false);
  assert.deepEqual(collectSemesterOptions(tracker), ['115-2', '115-1', LONG_TERM_SEMESTER]);
}

// 6. mergeArenaMistakes: preserves higher missCount & attempt ID union
{
  const m = mergeArenaMistakes(
    [{ key: 'k', missCount: 1, recordedAttemptIds: ['a1'], lastMissedAt: '2026-12-20', resolved: false }],
    [{ key: 'k', missCount: 1, recordedAttemptIds: ['a2'], lastMissedAt: '2026-12-24', resolved: true, resolvedAt: '2026-12-24' }]
  );
  assert.equal(m.length, 1);
  assert.equal(m[0].missCount, 2);
  assert.deepEqual(m[0].recordedAttemptIds.sort(), ['a1', 'a2']);
  assert.equal(m[0].resolved, true);
}

console.log('ALL arena sync & semester helper tests passed!');
