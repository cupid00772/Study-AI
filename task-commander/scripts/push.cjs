const { execSync } = require('child_process');
const path = require('path');
const fs = require('fs');

function run(cmd, options = {}) {
  return execSync(cmd, { stdio: 'inherit', ...options });
}

function getOutput(cmd, options = {}) {
  try {
    return execSync(cmd, { encoding: 'utf-8', ...options }).trim();
  } catch {
    return '';
  }
}

async function main() {
  const rawArgs = process.argv.slice(2);
  const forceBuild = rawArgs.includes('--build');
  const skipBuild = rawArgs.includes('--skip-build');
  const skipCloud = rawArgs.includes('--skip-cloud');
  const forceCloud = rawArgs.includes('--cloud');
  const stageAll = rawArgs.includes('--all');
  const msgParts = rawArgs.filter((a) => !a.startsWith('--'));

  console.log('=====================================================');
  console.log('       🚀 Task Commander - GitHub 自動推送腳本       ');
  console.log('=====================================================\n');

  // 1. 定位專案根目錄與 task-commander 目錄
  let repoRoot;
  try {
    repoRoot = getOutput('git rev-parse --show-toplevel');
  } catch {
    console.error('❌ 錯誤：找不到 Git 儲存庫根目錄！請確保在 Git 專案內執行。');
    process.exit(1);
  }

  const taskCommanderDir = path.join(repoRoot, 'task-commander');
  if (!fs.existsSync(taskCommanderDir)) {
    console.error(`❌ 錯誤：找不到 task-commander 目錄 (${taskCommanderDir})`);
    process.exit(1);
  }

  // 2. 檢查目前分支
  const currentBranch = getOutput('git rev-parse --abbrev-ref HEAD');
  console.log(`📌 當前工作分支: ${currentBranch}`);

  // 3. 暫存相關變更檔案（先 stage 再智慧判斷是否需要 build / cloud sync，避免無謂重跑！）
  console.log('\n[1/5] 暫存 Task Commander 變更檔案與聯動資料...');
  if (stageAll) {
    run('git add -A', { cwd: repoRoot });
  } else {
    const targets = [
      'task-commander/',
      'academic_tracker.json',
      'Review_Dashboard/Active_Recall_Flashcards.md',
      'Review_Dashboard/flashcards_store.json',
      '.gitignore',
      '.gitattributes',
      'push_task_commander.bat',
      'update_task_commander.bat',
      '_Tools/eeclass_crawler.py',
      '_Tools/sync.bat',
    ].filter((rel) => fs.existsSync(path.join(repoRoot, rel)));
    if (targets.length > 0) {
      run(`git add ${targets.map((t) => `"${t}"`).join(' ')}`, { cwd: repoRoot });
    }
  }

  const stagedFilesRaw = getOutput('git diff --staged --name-only', { cwd: repoRoot });
  const stagedFilesList = stagedFilesRaw ? stagedFilesRaw.split(/\r?\n/).filter(Boolean) : [];

  // 檢查遠端是否有未推送的提交
  let unpushedCommits = 0;
  let unpushedFilesList = [];
  if (currentBranch) {
    const aheadCount = getOutput(`git rev-list --count origin/${currentBranch}..HEAD`, { cwd: repoRoot });
    unpushedCommits = parseInt(aheadCount || '0', 10);
    if (unpushedCommits > 0) {
      const diffRaw = getOutput(`git diff --name-only origin/${currentBranch}..HEAD`, { cwd: repoRoot });
      unpushedFilesList = diffRaw ? diffRaw.split(/\r?\n/).filter(Boolean) : [];
    }
  }

  if (stagedFilesList.length === 0 && unpushedCommits === 0) {
    console.log('✨ 提示：Task Commander 目前沒有任何新變更或待推送提交，遠端已是最新狀態！');
    process.exit(0);
  }

  const allTouchedFiles = [...new Set([...stagedFilesList, ...unpushedFilesList])];
  const needsBuild = !skipBuild && (
    forceBuild || allTouchedFiles.some((f) => /^task-commander\/(src|public|electron|index\.html|vite\.config\.js|package\.json|package-lock\.json)/.test(f))
  );
  const needsCloudSync = !skipCloud && (
    forceCloud || allTouchedFiles.some((f) => /^(academic_tracker\.json|Study_Materials\/|Test_Bank\/|Review_Dashboard\/)/.test(f))
  );

  // 4. 僅在前端/Electron 程式碼有變動（或指定 --build）時才執行編譯檢查
  if (needsBuild) {
    console.log('\n[2/5] 偵測到程式碼變更，驗證前端建置 (npm run build)...');
    try {
      run('npm run build', { cwd: taskCommanderDir });
      console.log('✅ 前端建置成功！代碼無語法或打包錯誤。');
    } catch {
      console.error('❌ 前端建置失敗！請先修復編譯錯誤後再進行推送。');
      process.exit(1);
    }
  } else {
    console.log('\n[2/5] 僅資料／文件變更，略過前端建置（如需強制驗證可加 --build）。');
  }

  // 5. 提交變更 (若有已暫存檔案)
  if (stagedFilesList.length > 0) {
    console.log(`\n[3/5] 建立 Commit 提交紀錄（共 ${stagedFilesList.length} 檔）...`);

    const customMsg = msgParts.join(' ').trim();
    let commitMsg = customMsg;
    if (!commitMsg) {
      const now = new Date();
      const pad = (n) => String(n).padStart(2, '0');
      const timestamp = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())} ${pad(now.getHours())}:${pad(now.getMinutes())}`;
      commitMsg = `feat(task-commander): update [${timestamp}]`;
    }

    try {
      run(`git commit -m "${commitMsg.replace(/"/g, '\\"')}"`, { cwd: repoRoot });
      console.log(`✅ 已完成 Commit: "${commitMsg}"`);
    } catch (err) {
      console.error('❌ Commit 失敗：', err.message);
      process.exit(1);
    }
  } else {
    console.log('\n[3/5] 無新檔案變更，將推送本地先前尚未推送的 Commit...');
  }

  // 6. 從遠端拉取並整併 (Pull with Rebase & Autostash)
  console.log(`\n[4/5] 正在從 GitHub 拉取最新進度 (git pull origin ${currentBranch} --rebase --autostash)...`);
  try {
    run(`git pull origin ${currentBranch} --rebase --autostash`, { cwd: repoRoot });
    console.log('✅ 遠端進度整併完成。');
  } catch {
    console.error('❌ 拉取或 Rebase 失敗，可能存在衝突。請手動解決後再推送。');
    process.exit(1);
  }

  // 7. 推送至當前分支
  console.log(`\n正在推送至 GitHub (origin/${currentBranch})...`);
  try {
    run(`git push origin ${currentBranch}`, { cwd: repoRoot });
    console.log(`✅ 已成功推送到 origin/${currentBranch}！`);
  } catch (err) {
    console.error(`❌ 推送至 origin/${currentBranch} 失敗：`, err.message);
    process.exit(1);
  }

  // 8. 若在 feature/desktop-app 分支，自動將最新進度整併至 main 分支
  if (currentBranch === 'feature/desktop-app') {
    console.log('\n[5/5] 自動整併並同步至 main 分支...');
    try {
      run('git branch -f main feature/desktop-app', { cwd: repoRoot });
      run('git push origin main', { cwd: repoRoot });
      console.log('✅ main 分支已成功同步推送到 GitHub！');
    } catch (err) {
      console.warn('⚠️ main 分支同步推送未完成 (可能遠端 main 有獨立提交需手動整併)：', err.message);
    }
  } else {
    console.log('\n[5/5] 已完成推送，無需跨分支同步。');
  }

  console.log('\n=====================================================');
  console.log('       🎉 Task Commander 全部進度已同步至 GitHub！    ');
  console.log('=====================================================\n');

  // 9. 僅在資料檔有異動或指定 --cloud 時才跑 Supabase 資產上傳（避免每次改 UI 都重掃全部檔案）
  const envLocalPath = path.join(taskCommanderDir, '.env.local');
  if (needsCloudSync && fs.existsSync(envLocalPath)) {
    const withTrackerFlag = allTouchedFiles.includes('academic_tracker.json') ? ' --with-tracker' : '';
    console.log(`☁️  偵測到學習資料變更，正在增量同步至 Supabase${withTrackerFlag ? '（含 tracker）' : ''}...`);
    try {
      run(`node scripts/sync-cloud-assets.cjs${withTrackerFlag}`, { cwd: taskCommanderDir });
    } catch (err) {
      console.warn('⚠️ 雲端資產同步未完成（GitHub 已推送成功，可稍後手動執行 npm run sync:assets）：', err.message);
    }
  } else if (!skipCloud && fs.existsSync(envLocalPath)) {
    console.log('ℹ️ 本次僅更新程式碼，已略過 Supabase 教材重掃（如需強制同步可加 --cloud）。');
  }
}

main().catch((err) => {
  console.error('執行過程發生未預期錯誤：', err);
  process.exit(1);
});
