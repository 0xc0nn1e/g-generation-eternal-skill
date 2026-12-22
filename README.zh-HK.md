# G Generation Eternal Skills

[日本語](README.md) · **廣東話**　｜　[第一次用](#第一次用) · [日課同開發](#日課同開發) · [活動同強敵襲來](#活動同強敵襲來) · [影片攻略](#影片攻略)

呢套非官方 skills 俾用 Mac 同 BlueStacks Air 玩日版《SDガンダム ジージェネレーション エターナル》嘅玩家用。你可以叫 Codex 做日課、打活動，亦可以俾佢睇 YouTube 攻略片，記低每步走位，再用你配好嘅隊伍試打。

| 出擊前 · V2 高達同ネティクス | 第 4 回合過關 · 10,578 分，三星 |
| :--- | :--- |
| [![自由部隊第 1 格放 V2高達，第 3 格放ネティクス](screenshot/missing-link-team.png)](screenshot/missing-link-team.png) | [![總力戰 HARD-3 結算，擊墜 29 部敵機，兩部我方機體都生還](screenshot/missing-link-score.png)](screenshot/missing-link-score.png) |

**實戰例子**　MISSING LINK 後半「[SPECIAL] 総力戦HARD-3」呢場用咗 10 AP，全程關 AUTO，跟住原片嘅打法過關。實戰有記低第 3 回合 V2 防禦、ネティクス支援反擊嗰一步。 [原片](https://www.youtube.com/watch?v=CR8UiXZS4qs) · [實戰筆記](memory/method.md#2026-12-12-手動重現結果--gameid-cr8uixzs4qs)

## 第一次用

喺 Mac 嘅「終端機」下載專案，再入專案目錄。

```sh
git clone https://github.com/0xc0nn1e/g-generation-eternal-skill.git
cd g-generation-eternal-skill
```

喺 Codex 開啟專案資料夾。信任專案之前，先睇[共用批准規則](.codex/rules/ggen.rules)同[操作工具](scripts/ggen)。Codex 載入專案規則之後，符合規則嘅 `./scripts/ggen` 操作，例如 `see` 同 `tap`，可以喺沙盒外執行。 [Codex 規則文件](https://learn.chatgpt.com/docs/agent-configuration/rules)

**淨係想睇片做筆記？** 裝好 [uv](https://docs.astral.sh/uv/)（例如 `brew install uv`），就可以跳去[影片攻略](#影片攻略)，唔使開 game 或者瀏覽器。

**想用 Codex 入 game 做任務？** 建議先試讀取畫面，確認連啱模擬器。

1. 用 BlueStacks Air 開日版遊戲，啟用本機 ADB（`127.0.0.1:5555`）。實測畫面係 1920 × 1080 橫向。共用工具會用到 macOS 嘅 Python 3、Swift 編譯器同 Vision。
2. 喺同一個終端機執行以下指令。第一次會先編譯畫面處理工具，再等 macOS Vision 準備日文辨識，大約要 1 分鐘；之後每次大約 1 秒。

   ```sh
   ./scripts/ggen see gundam-task-clear && open .ggen/view.jpg
   ```

   **見到同遊戲一致嘅畫面就連接成功。** `see` 只會截圖，唔會撳掣、接委託或者用 AP。

> [!IMPORTANT]
> 下一步會**實際操作你嘅遊戲帳號**。視乎任務，可能會用 AP、CAPITAL、強化素材，或者交出機體。要用鑽石、真錢、補充道具、珍貴機體或最後一部同款機時，會先問你。鎖咗或者限界突破三星嘅機唔會交。

第一次可以喺 **Codex 對話框**打 `$gundam-task-clear`，只做角色委託。用 Claude Code 或 OpenCode 嘅話，將下面表格入面嘅 `$` 換成 `/`，例如 `/gundam-task-clear`。撳指令連結可以先睇清楚每個 skill 會做啲乜。

**位置固定嘅掣會連撳。** 遊戲 skill 會用 [location.md](memory/location.md) 記低嘅座標，一次過撳幾個掣；每撳一個之前都會截圖核對字，唔啱就停低交返 Codex。遊戲介面有變，就喺指令後面加 `rescan`（例如 `$gundam-daily-task rescan`），逐步睇圖再更新個表。手動重現對戰嘅 `$gundam-youtube-follow` 唔會連撳。

**播片同對話會跳過。** 出招後嘅戰鬥動畫、入新關嘅角色對話，見到 SKIP 就撳；劇情對話冇 SKIP 掣就撳 MENU → SKIP。關卡頁用 AP 或券嘅「スキップ」會消耗資源，所以唔包括喺度，會照每個 skill 嘅步驟核對次數同 AP 先撳。

## 日課同開發

| 指令 | 會做啲乜 |
| --- | --- |
| [`$gundam-task-clear`](skills/gundam-task-clear/SKILL.md) | 接最多三張キャラリクエスト，完成要求、交任同領報酬。 |
| [`$gundam-daily-task`](skills/gundam-daily-task/SKILL.md) | 做每日六個任務領 50 石，領埋活動任務獎勵，再批量跳過 UPGRADE STAGES、做三張角色委託同收禮物。 |
| [`$gundam-robot-develop`](skills/gundam-robot-develop/SKILL.md) | **先打開你想完成嘅開發路線圖。** 按需要造前置機同升 LV，完成 100% 後領右上角四份獎勵。 |
| [`$gundam-story-clearap`](skills/gundam-story-clearap/SKILL.md) | 用 AP 掃 MAIN STAGE 故事關。由最尾系列開始，由右至左逐個系列用晒 HARD 關當日次數（每關每日 3 次）。HARD 全部掃完仲有 AP，就由最尾系列最後一關 NORMAL 向前掃，**掃到 AP 唔夠再掃一次**。 |

| 角色委託 | 機體開發 |
| :--- | :--- |
| [![古爾嘅委託要求用 5 個強化數據強化水星的魔女系列機體](screenshot/character-request.png)](screenshot/character-request.png) | [![地球聯邦開發圖顯示登錄 100%，四份獎勵都有剔號](screenshot/development-map.png)](screenshot/development-map.png) |
| 呢張委託指定《水星的魔女》機體。揀啱系列之後，再核對強化數據係咪用咗 5 個。 | 左下角細圖用嚟搵未開發機，右上角四個剔號就代表獎勵已領。 |

揀咗全套日課就唔使另外再叫一次角色委託。留意 V 高達最後三關會用晒當日剩餘次數，即使中途已經達到消耗 50 AP 嘅要求，仍然會繼續。

<details>
<summary>睇每日任務畫面</summary>

[![ミッション 嘅 デイリー 分頁顯示已用 50/50 AP，右下角係一括受取](screenshot/daily-missions.png)](screenshot/daily-missions.png)

去「ミッション → デイリー」睇進度，右下角「一括受取」可以一次過領獎。向下碌到列表最底，可以核對 50 石領咗未。

</details>

| 故事系列列表 | 故事關卡選關頁 |
| :--- | :--- |
| [![系列列表分上中下三行，由左至右係 UC、上行閃光のハサウェイ、下行 AGE、NT](screenshot/story-series.png)](screenshot/story-series.png) | [![UC 選關頁，HARD 1 剩 3/3、HARD 2 剩 1/3、HARD 3 同 4 係 0/3](screenshot/story-stages.png)](screenshot/story-stages.png) |
| 系列分上中下三行。唔理邊一行，淨係按橫向位置由右至左：呢度係 NT → 閃光のハサウェイ → AGE → UC。 | 每關下面嘅「n/3」係今日仲可以掃幾多次。呢度 HARD 3、4 用晒（回数上限），HARD 2 剩 1 次。 |

AP 唔夠掃三次嗰陣，スキップ視窗照樣預設 3 次，AP 會顯示負數。skill 會先減次數，等 AP 唔係負數先執行。

## 活動同強敵襲來

| 指令 | 打邊關、用幾多資源 |
| --- | --- |
| [`$gundam-event-new`](skills/gundam-event-new/SKILL.md) | 用 AUTO 打活動列表第一個活動未過嘅關，包括 SPECIAL HARD。會自動編成系列部隊，保留自由部隊。 |
| [`$gundam-event-clearap`](skills/gundam-event-clearap/SKILL.md) | 揀第一個活動，如果係「大規模攻略戦」就改揀第二個。掃 HARD 前面最後一關 NORMAL，**掃到剩低嘅 AP 唔夠再打一場**。掃完再去「ミッション → イベント」，領晒有紅色閃爍菱形嘅活動任務獎勵。 |
| [`$gundam-large-battle`](skills/gundam-large-battle/SKILL.md) | 入「大規模攻略戦」，用活動體力 PP 做晒未コンプリート嘅格，首通優先：AUTO 打仗、交信基地加成、コンテナ，再交指定機升活動夥伴。AUTO 打唔贏就報告。補給基地留到 PP 唔會爆上限先攞，**唔會用鑽石補 PP**。 |
| [`$gundam-event-boss`](skills/gundam-event-boss/SKILL.md) | 用手上嘅挑戰券掃故事活動「ボスバトル」嘅 EXPERT，每批設最大。出 Rare Boss 就先掃佢，再返 EXPERT，掃到張券唔夠為止。 |
| [`$gundam-boss-event-clearap`](skills/gundam-boss-event-clearap/SKILL.md) | 掃強敵襲來第一個敵人嘅 EXPERT，最多六次。所有敵人共用每日次數。 |
| [`$gundam-boss-event-challenge 3`](skills/gundam-boss-event-challenge/SKILL.md) | 挑戰由左數第三個敵人。可以指定 `1` 至 `4`。唔填數字就打目前ステージセレクト頁嗰個敵人，未入選關頁就揀第一個。 |

| 活動掃關 | 強敵襲來選關頁 |
| :--- | :--- |
| [![呪いの終焉每場要 10 AP，右上角剩低 8 AP](screenshot/event-stages.png)](screenshot/event-stages.png) | [![強敵襲來選關頁顯示 CHALLENGE Lv18 同 EXPERT 剩餘 0 次跳過](screenshot/boss-challenge.png)](screenshot/boss-challenge.png) |
| 呢關一次要 10 AP，右上角得返 8 AP。掃到呢度就停，唔會補 AP。 | 畫面顯示 Lv18，未必就係下一關。會先入「難易度設定」睇通關紀錄同首通獎勵。 |

如果 CHALLENGE 有鎖，就要先過同一個敵人嘅 EXPERT。出擊前會話你知要用幾多 AP，等你同意先打。未打過 CHALLENGE 就由 Lv12 開始，輸咗試 Lv10，再輸就試 Lv5。打過嘅敵人就由最低未過、首通有鑽石嘅等級開始。贏咗會跳去下一個有鑽石嘅等級，向上打到輸或者冇石可以攞就停。過咗高等級，較低等級未領嘅首通獎勵會一齊派。

## 影片攻略

以下兩個例子都係打入 Codex 對話框。用 Claude Code 或 OpenCode 就將開頭嘅 `$` 換成 `/`。想跟另一條片，就將第一步嘅網址同第二、三步嘅 GameID 換成嗰條片嘅資料。 [Codex Skills 文件](https://learn.chatgpt.com/docs/build-skills) · [Claude Code Skills 文件](https://code.claude.com/docs/en/skills)

**第一步 · [睇片記低打法](skills/gundam-youtube-record/SKILL.md)**　先用 [`scripts/ggen-video`](scripts/ggen-video) 將片下載到本機，冇廣告。再用有時間標示嘅縮圖表同原尺寸截圖逐段睇，確認機體真係出手或待機先寫入[打法筆記](memory/method.md)。同時更新[機師配搭](memory/pilot.md)同[機體、OP 道具](memory/robot.md)。呢一步唔會入 game。

```text
$gundam-youtube-record https://www.youtube.com/watch?v=CR8UiXZS4qs
```

**第二步 · [按片砌隊](skills/gundam-team-setting/SKILL.md)**　GameID 就係 YouTube 影片 ID。喺出撃準備照紀錄砌返片入面嘅機體、機師、OP 同支援者。冇嘅機會睇下開唔開發得到；LV、限界突破或者用到嘅武器未夠就補，會用 CAPITAL 同強化素材。要 SP化會先問你；真係攞唔到嘅就揀替代，再話你知。呢一步唔會出擊。

```text
$gundam-team-setting CR8UiXZS4qs
```

**第三步 · [用自己隊伍試打](skills/gundam-youtube-follow/SKILL.md)**　先打開對應關卡，用第二步砌好嘅隊伍，再執行指令。頁頂嗰場已經有筆記，揀得到嗰關就可以直接由第二步開始。

```text
$gundam-youtube-follow CR8UiXZS4qs
```

敵軍回合都會保持 AUTO 關閉，逐次核對反擊同支援。如果實戰已經跟唔到原定走位或行動，會停喺嗰一步，話你知原因。命中、傷害同編成差異都會影響結果。

## 常見問題

<details>
<summary>喺 Codex 搵唔到個 skill？</summary>

可以直接喺對話框指定檔案，例如「跟 `skills/gundam-task-clear/SKILL.md` 幫我做三張角色委託」。用影片指令時，可以附埋 `skills/gundam-youtube-record/SKILL.md` 或 `skills/gundam-youtube-follow/SKILL.md`。

</details>

<details>
<summary>讀唔到遊戲畫面？</summary>

確認 BlueStacks Air 同本機 ADB 已開，再喺終端機重新連線。見到 `127.0.0.1:5555` 旁邊顯示 `device`，就再試一次 `see`。

```sh
/Applications/BlueStacks.app/Contents/MacOS/hd-adb connect 127.0.0.1:5555
/Applications/BlueStacks.app/Contents/MacOS/hd-adb devices
```

</details>

<details>
<summary>做到一半停咗，點樣接住做？</summary>

喺終端機用 `./scripts/ggen status gundam-task-clear` 睇返上次記低嘅進度。開新對話再打原本條指令，加句「先對照目前畫面同已記錄進度，只做剩低嗰部分」。如果啱啱交機或出擊，先確認結果，避免重複操作。

本機截圖同操作紀錄放喺 `.ggen/`，Git 會忽略。公開示範圖放喺 [screenshot/](screenshot/)，影片筆記放喺 [memory/](memory/)。

</details>
