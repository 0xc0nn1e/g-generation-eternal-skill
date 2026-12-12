# G Generation Eternal Skills

[日本語](README.md) · **廣東話**　｜　[第一次用](#第一次用) · [日課同開發](#日課同開發) · [活動同強敵襲來](#活動同強敵襲來) · [影片攻略](#影片攻略)

呢套非官方 skills 俾用 Mac 同 BlueStacks Air 玩日版《SDガンダム ジージェネレーション エターナル》嘅玩家用。你可以叫 Codex 淨係做三張角色委託，亦可以俾佢睇一條 YouTube 攻略片，記低每步走位，再用你配好嘅隊伍試打。

| 出擊前 · V2 高達同ネティクス | 第 4 回合過關 · 10,578 分，三星 |
| :--- | :--- |
| [![自由部隊第 1 格放 V2高達，第 3 格放ネティクス](screenshot/missing-link-team.png)](screenshot/missing-link-team.png) | [![總力戰 HARD-3 結算，擊墜 29 部敵機，兩部我方機體都生還](screenshot/missing-link-score.png)](screenshot/missing-link-score.png) |

**實戰例子**　MISSING LINK 後半「[SPECIAL] 総力戦HARD-3」呢場用咗 10 AP，全程關 AUTO，跟住[原片](https://www.youtube.com/watch?v=CR8UiXZS4qs)嘅打法過關。想睇點解第 3 回合 V2 要防禦、留俾ネティクス支援反擊，可以直接睇[逐回合筆記](memory/method.md)。

## 第一次用

喺 Mac 嘅「終端機」下載專案，再入專案目錄。

```sh
git clone https://github.com/0xc0nn1e/g-generation-eternal-skill.git
cd g-generation-eternal-skill
```

喺 Codex 開啟專案資料夾。信任專案之前，先睇[共用批准規則](.codex/rules/ggen.rules)同[操作工具](scripts/ggen)。規則生效後，包括撳掣在內嘅 7 種操作都可以直接執行，唔使每組座標再批一次。

**淨係想睇片做筆記？** 準備好可以操作 Chrome 嘅擴充工具，就可以跳去[影片攻略](#影片攻略)，唔使開 game。

**想用 Codex 入 game 做任務？** 建議先試讀取畫面，確認連啱模擬器。

1. 用 BlueStacks Air 開日版遊戲，啟用本機 ADB（`127.0.0.1:5555`）。實測畫面係 1920 × 1080 橫向。共用工具會用到 macOS 嘅 Python 3、Swift 編譯器同 Vision。
2. 喺同一個終端機執行以下指令。第一次會先編譯畫面處理工具。

   ```sh
   ./scripts/ggen see gundam-task-clear && open .ggen/view.png
   ```

   **見到同遊戲一致嘅畫面就連接成功。** `see` 只會截圖，唔會撳掣、接委託或者用 AP。

> [!IMPORTANT]
> 下一步會**實際操作你嘅遊戲帳號**。視乎任務，可能會用 AP、CAPITAL、強化素材，或者交出機體。要用鑽石、真錢、補充道具、珍貴機體或最後一部同款機時，會先問你。鎖咗或者限界突破三星嘅機唔會交。

第一次可以喺 **Codex 對話框**打 `$gundam-task-clear`，只做角色委託。用 Claude Code 嘅話，將下面表格入面嘅 `$` 換成 `/`，例如 `/gundam-task-clear`。撳指令連結可以先睇清楚每個 skill 會做啲乜。

## 日課同開發

| 指令 | 會做啲乜 |
| --- | --- |
| [`$gundam-task-clear`](skills/gundam-task-clear/SKILL.md) | 接最多三張キャラリクエスト，完成要求、交任同領報酬。 |
| [`$gundam-daily-task`](skills/gundam-daily-task/SKILL.md) | 做每日六個任務領 50 石，領埋活動任務獎勵，再批量跳過 UPGRADE STAGES、做三張角色委託同收禮物。 |
| [`$gundam-robot-develop`](skills/gundam-robot-develop/SKILL.md) | **先打開你想完成嘅開發路線圖。** 按需要造前置機同升 LV，完成 100% 後領右上角四份獎勵。 |

| 角色委託 | 機體開發 |
| :--- | :--- |
| [![古爾嘅委託要求用 5 個強化數據強化水星的魔女系列機體](screenshot/character-request.png)](screenshot/character-request.png) | [![地球聯邦開發圖顯示登錄 100%，四份獎勵都有剔號](screenshot/development-map.png)](screenshot/development-map.png) |
| 呢張委託指定《水星的魔女》機體。揀啱系列之後，再核對強化數據係咪用咗 5 個。 | 左下角細圖用嚟搵未開發機，右上角四個剔號就代表獎勵已領。 |

揀咗全套日課就唔使另外再叫一次角色委託。留意 V 高達最後三關會用晒當日剩餘次數，即使中途已經達到消耗 50 AP 嘅要求，仍然會繼續。

## 活動同強敵襲來

| 指令 | 打邊關、用幾多資源 |
| --- | --- |
| [`$gundam-event-new`](skills/gundam-event-new/SKILL.md) | 用 AUTO 打活動列表第一個活動未過嘅關，包括 SPECIAL HARD。會自動編成系列部隊，保留自由部隊。 |
| [`$gundam-event-clearap`](skills/gundam-event-clearap/SKILL.md) | 揀第一個活動，如果係「大規模攻略戦」就改揀第二個。掃 HARD 前面最後一關 NORMAL，**掃到剩低嘅 AP 唔夠再打一場**。 |
| [`$gundam-boss-event-clearap`](skills/gundam-boss-event-clearap/SKILL.md) | 掃強敵襲來第一個敵人嘅 EXPERT，最多六次。所有敵人共用每日次數。 |
| [`$gundam-boss-event-challenge 3`](skills/gundam-boss-event-challenge/SKILL.md) | 挑戰由左數第三個敵人。可以指定 `1` 至 `4`。唔填數字就打目前ステージセレクト頁嗰個敵人，未入選關頁就揀第一個。 |

| 活動掃關 | 強敵襲來揀難度 |
| :--- | :--- |
| [![呪いの終焉每場要 10 AP，右上角剩低 8 AP](screenshot/event-stages.png)](screenshot/event-stages.png) | [![強敵襲來選關頁顯示 CHALLENGE Lv18 同 EXPERT 剩餘 0 次跳過](screenshot/boss-challenge.png)](screenshot/boss-challenge.png) |
| 呢關一次要 10 AP，右上角得返 8 AP。掃到呢度就停，唔會補 AP。 | 畫面顯示 Lv18，未必就係下一關。會先入「難易度設定」睇通關紀錄同首通獎勵。 |

打 CHALLENGE 時，未打過嘅敵人由 Lv12 開始，輸咗試 Lv10，再輸就試 Lv5。打過嘅敵人就由最低未過、首通有鑽石嘅等級開始。贏咗會跳去下一個有鑽石嘅等級，向上打到輸或者冇石可以攞就停。

## 影片攻略

以下兩個例子都係打入對話框。想跟另一條片，就將第一步嘅網址同第二步嘅 GameID 換成嗰條片嘅資料。

**第一步 · [睇片記低打法](skills/gundam-youtube-record/SKILL.md)**　用 Chrome 逐段睇片，確認機體真係出手或待機先寫入[打法筆記](memory/method.md)。同時更新[機師配搭](memory/pilot.md)同[機體、OP 道具](memory/robot.md)。呢一步唔會入 game。

```text
/gundam-youtube-record https://www.youtube.com/watch?v=CR8UiXZS4qs
```

**第二步 · [用自己隊伍試打](skills/gundam-youtube-follow/SKILL.md)**　GameID 就係 YouTube 影片 ID。頁頂嗰場已經有筆記。活動開放期間，揀好對應關卡同編成，就可以直接由呢一步開始。

```text
/gundam-youtube-follow CR8UiXZS4qs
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
