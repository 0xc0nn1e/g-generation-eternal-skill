---
name: gundam-event-boss
description: 喺 BlueStacks 用現有挑戰券掃 G Generation Eternal 故事活動「ボスバトル」嘅 EXPERT，每批設最大，出 Rare Boss 就優先掃，再返 EXPERT 直到唔夠券。玩家呼叫 /gundam-event-boss、$gundam-event-boss 或要求呢個流程時使用。加 rescan 可逐步核對固定掣位置。
---

# 故事活動 EXPERT Boss 掃券

## 基本規則

- Codex 共用批准規則喺專案 `.codex/rules/ggen.rules`。喺專案根目錄直接用 `./scripts/ggen`，每條指令獨立執行。`see`、`tap`、`hold`、`swipe`、`flow`、`five`、`watch` 如需申請沙盒外執行，`prefix_rule` 只用路徑同當次子命令兩項，例如 `["./scripts/ggen", "tap"]`。批准理由只講固定用途，例如「允許用 ./scripts/ggen tap 點按已核對嘅遊戲畫面嗎？」。畫面 ID、技能名、座標、時長同選項只放入實際 `cmd`，唔好包入批准前綴或理由。唔用 shell 包裝、變數或串連指令。`crop`、`mark`、`status` 留喺沙盒內。批准工具唔代表批准遊戲消耗。
- 喺 BlueStacks Air 開日版《SDガンダム ジージェネレーション エターナル》。已開就沿用目前畫面。只用本機 `/Applications/BlueStacks.app/Contents/MacOS/hd-adb -s 127.0.0.1:5555`，斷線先用同一個 hd-adb `connect 127.0.0.1:5555` 並核對 devices。唔開遙距 ADB，做完保持遊戲同本機 ADB 開住。
- 先睇現況，操作後核實結果。介面、任務、獎勵同重置時間會變。最新結果圖兼做下一步操作前檢查，冇轉頁就唔重複傳圖。中斷、有人操作、畫面過時或睇唔清要重新核對。唔好盲撳或按時間連撳。
- 只做指定任務，唔領無關獎勵、開無關戰鬥或改設定。優先 CAPITAL 同普通素材。涉及鑽石、真錢、補充道具、珍貴或唯一機體就停低問玩家。唔做額外不可逆操作。付款、消耗、交機、開發同出擊逐次睇原圖或局部原圖核對選項、數量、來源同成本，確認後查結果，唔確定有冇成功就先查進度，唔重送。
- 播片同對話一律跳過：出招後嘅戰鬥動畫、入新關或者戰鬥前後角色講嘢，畫面見到「SKIP」或「スキップ」就撳；劇情對話冇顯示 SKIP 就撳右上「MENU」再撳「SKIP」（預設版撳 MENU 嗰下加 `--then 会話SKIP`）。只撳畫面上已經見到嘅 SKIP，唔好預先盲撳，以免撳中下一個畫面；動畫一直郁令 `G tap` 被拒，就用 ADB `input tap` 撳同一位置再 `see`。關卡、活動或 Boss 頁用 AP 或券嘅「スキップ」係消耗，唔屬於呢條，照各自步驟核對先撳。
- 以畫面為準，報告實際結果、資源用量同未完成原因。

## 快速操作

- 喺專案根目錄用 `./scripts/ggen`。下文以 `G` 代表呢個路徑，`NAME` 用本 skill 完整名。先 `G see NAME` 核對裝置同畫面，之後用最新 JSON 嘅 `frame` 代入 `ID`。將指令同查看返回嘅一張圖放喺同一次工具呼叫。Codex 用一次 `functions.exec`，`workdir` 同 `yield_time_ms` 用預設：`const r=await tools.exec_command({cmd:"./scripts/ggen tap ID X Y"});text(r.output);const j=r.exit_code===0&&JSON.parse(r.output.trim().split("\n").pop());if(j.view)image((await tools.view_image({path:j.view})).image_url)`。冇 `exit_code` 即係仲跑緊，用 `write_stdin` 等完先睇圖，唔讀舊圖。平時只睇 `view`（最多 960×540），要細節用 `G crop ID X Y W H` 嘅 `crop` 或直接睇 `full`，兩者沿用原圖。座標一律用原圖，先核對方向同尺寸，1920×1080 原圖配 960×540 預覽就將 x、y 各乘 2。
- `G tap ID X Y`、`G hold ID X Y 毫秒`、`G swipe ID X Y X2 Y2 毫秒` 會先比對畫面，再操作同等過場。消耗或不可逆確認加 `--strict` 俾 tap。核實只係普通掣冇反應先試原位按 180 ms。手動戰鬥唔用 flow。其他任務收過獎並睇清「受取結果」先可用 `G flow ID receipt` 關閉 OK。見畫面變咗、逾時、辨識唔到或工具報錯，先睇結果圖同 `actions`，無圖先重新 see，唔好假設冇撳過。
- 每完成一段用 `G mark NAME '目標、已確認進度、累計消耗、下一步'` 更新短記，可同下一步放埋一次工具呼叫。接續先 `G status NAME` 再對照現況，唔靠舊圖重做。時間記喺 `.ggen/steps.jsonl`。如共用工具唔可用，直接用上述 ADB，將單步操作、等過場、`exec-out screencap -p` 同核實合併，仍然逐次檢查；只傳穩定結果，唔用固定座標串連操作。

## 兩個版本

- **預設**（指令冇加 `rescan`）：[memory/location.md](../../memory/location.md) 列咗位置固定、有字可以核對嘅掣。如果下一步係表入面嘅掣，就唔使先睇圖，喺上一個指令後面加 `--then 名稱`，可以連續加幾個，例如 `G tap ID X Y --then ホーム --then ミッション`。工具每撳一個之前都會截圖，見到字喺表列位置先撳；字唔啱、載入緊或者見到確認字眼就停低，返回嗰張圖，你睇圖接手。`actions` 會列出撳咗邊幾個名。如果停喺表入面嘅掣，就喺回報講低嗰個名要 rescan。要核對成本、次數、獎勵、結算、委託或交機嘅畫面，一定要停低睇圖，唔好連撳過去。
- **`rescan`**（指令後面加 `rescan`，可以同其他參數一齊用）：唔用 `--then`，逐步睇圖。經過表入面嘅掣，就用 `full` 或 crop 對照位置同字，有變就改嗰行嘅撳位、核對字或核對位。搵到其他位置固定、有清楚字嘅導航或關閉掣，就加一行。核對字要揀 OCR 讀得穩定嘅部分，例如「プレゼント」會讀成「ブレゼント」，所以用「レゼント」。唔好加任何會消耗、確認、交出或接受嘢嘅掣，例如実行、購入、納品、受注、報告、挑戦、出撃；工具亦會拒絕呢類名。最後回報改咗、加咗邊幾行。

## 步驟

1. 用 `./scripts/ggen see gundam-event-boss` 睇現況。已經喺「ボスバトル」就沿用目前活動同前半／後半，除非玩家指定其他目標。否則由「ステージ → EVENT」揀指定或畫面可確認嘅故事活動，經「イベントへ → ボスバトル」進入。預設版可以喺揀活動嗰下加 `--then イベントへ`，到活動主頁先核對期別同「ボスバトル」面板。目標期別會影響用邊種票，唔清楚就先核對。
2. 每輪先睇有冇「レアボス出現中」。兩張卡都可以寫 EXPERT，按 Rare Boss 標籤同敵人名分辨，位置以畫面為準。先核對右上角券數同各卡嘅單次成本。有 Rare Boss 而夠券就先掃佢，見「1回限定」就掃一次。可以掃普通 EXPERT 時，撳普通 EXPERT 嘅「スキップ」，用右邊雙箭咀 `>>` 設最大，已經係最大就直接核對。
3. 每次「実行」前睇原圖，核對目標、票種、次數、單次成本同預計餘額。只用現有該期 Boss 挑戰券。普通或 Rare Boss 嘅「スキップ」如果鎖住或無法執行，停低報告。遇到 `changed-or-expired-no-input` 且 `actions` 係空，先用新圖核對同一確認畫面；如果只係背景動畫令 `--strict` 拒絕，可用最新 frame 做一次普通 tap。其他執行錯誤或超時先查結算同券數。
4. 「SKIP RESULT」記實際次數同獎勵，睇清先撳 OK。即使設咗最大，Rare Boss 出現亦可以提早截停普通 EXPERT 嗰批；以結算同返到 Boss 頁嘅票數為準。見「WARNING」就等佢返回 Boss 頁，仍見「TAP TO NEXT」先撳。先處理新出現嘅 Rare Boss，掃完再返普通 EXPERT 重新設最大。
5. 每次返回 Boss 頁，核對券數同有冇 Rare Boss，並用 `mark` 記低已完成次數、餘額同下一步。中斷後用 `status` 對現況。冇可掃嘅 Rare Boss、券數又唔夠再掃一次普通 EXPERT，就完成。報告普通同 Rare Boss 各自掃咗幾多次、用咗幾多張券、剩餘券數、獎勵同阻礙。

MISSING LINK 後半實測普通 EXPERT 每次 120 張，Rare Boss「トーリスリッター」每次 60 張、每次出現限掃一次。5,431 張券先後掃咗普通 18、14、12 次，中間各掃一次 Rare Boss，結算共 2,500 枚獎章，剩 31 張。下次以畫面顯示嘅成本同結算為準。
