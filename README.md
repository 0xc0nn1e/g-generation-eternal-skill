# G Generation Eternal スキル集

[日本語](#日本語) | [廣東話](#廣東話)

## 日本語

BlueStacks Air 上の『SDガンダム ジージェネレーション エターナル』（日本版）で、日課やイベントを進めるための AI エージェント向けスキル集です。エージェントはローカル ADB で画面を確認しながら操作します。

### 前提

- macOS の BlueStacks Air にゲームをインストール済み
- BlueStacks のローカル ADB を有効化（`127.0.0.1:5555`）。リモート ADB は使わない
- ADB：`/Applications/BlueStacks.app/Contents/MacOS/hd-adb`
- 画面は 1920 × 1080 横向きで動作を確認済み

### スキル

| コマンド | 内容 |
| --- | --- |
| `/gundam-daily-task` | デイリーミッション 6 件と 50 ダイヤ受取、UPGRADE STAGES のまとめてスキップ、キャラリクエスト 3 件、プレゼントの受取 |
| `/gundam-event-new` | イベント一覧の先頭イベントのステージを HARD まで Auto で順にクリア |
| `/gundam-event-clearap` | 先頭イベントの HARD 直前の NORMAL ステージを手持ち AP でスキップ |
| `/gundam-boss-event-clearap` | 強敵襲来の先頭の敵を EXPERT で 6 回スキップ |
| `/gundam-boss-event-challenge` | 強敵襲来の敵（`1`〜`4` で指定、省略時は先頭）の CHALLENGE を Auto で最大 Lv20 まで順に挑戦し、負けたら報告 |
| `/gundam-task-clear` | キャラリクエスト 3 件を受注・納品・報告 |
| `/gundam-robot-develop` | 開いている開発経路図の未開発ユニットを全部開発（必要なら LV 上げや前の未所持ユニットを先に開発）し、完了後に右上の報酬 4 つを受取 |

`$gundam-daily-task` のように `$` でも呼び出せます。手順は `skills/<スキル名>/SKILL.md`（広東語）にあります。

### 方針

- ダイヤ、課金、補充アイテムは使わない。CAPITAL と一般素材のみ使う
- ロック中のユニットと覚醒 3 つ星のユニットは納品しない
- 操作前に画面を確認し、結果も画面で確認する

### リポジトリ

スクリーンショット（`*.png`）は `.gitignore` で除外しています。

## 廣東話

呢個係俾 AI agent 用嘅 skill 集，喺 BlueStacks Air 玩日版《SDガンダム ジージェネレーション エターナル》，幫手做日課同活動。Agent 會經本機 ADB 睇住畫面操作。

### 要準備

- macOS 嘅 BlueStacks Air 已經裝咗遊戲
- 開咗 BlueStacks 本機 ADB（`127.0.0.1:5555`），唔使開遙距 ADB
- ADB：`/Applications/BlueStacks.app/Contents/MacOS/hd-adb`
- 已經喺 1920 × 1080 橫向畫面試過

### Skill

| 指令 | 做咩 |
| --- | --- |
| `/gundam-daily-task` | 每日六個任務同領 50 石、UPGRADE STAGES まとめてスキップ、三個キャラリクエスト、收晒プレゼント禮物 |
| `/gundam-event-new` | 用 Auto 由頭打通活動列表第一個活動，包括 HARD |
| `/gundam-event-clearap` | 用手上 AP スキップ第一個活動 HARD 前最後一個 NORMAL 關 |
| `/gundam-boss-event-clearap` | 強敵襲來列表第一個敵人，EXPERT スキップ六次 |
| `/gundam-boss-event-challenge` | 強敵襲來指定敵人（加 `1`–`4` 揀第幾個，冇就第一個）用 Auto 逐關打 CHALLENGE，最多 20 關，輸咗就報告 |
| `/gundam-task-clear` | 接晒、交晒三個キャラリクエスト同領報酬 |
| `/gundam-robot-develop` | 將已經打開嘅開發經路圖入面未開發嘅機逐部開發晒（有需要就升 LV 或者先造前面未所持嘅機），完成後領右上方 4 個禮物 |

亦可以用 `$`，例如 `$gundam-daily-task`。詳細步驟喺 `skills/<skill 名>/SKILL.md`。

### 原則

- 唔用鑽石、真錢或者補充道具，只用 CAPITAL 同普通素材
- 唔交鎖咗嘅機，亦唔交三星覺醒嘅機
- 操作前先睇畫面，做完再睇畫面核實

### Repo

截圖（`*.png`）已經用 `.gitignore` 排除咗，唔會入 Git。
