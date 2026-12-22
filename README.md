# G Generation Eternal Skills

**日本語** · [廣東話](README.zh-HK.md)　｜　[はじめ方](#はじめ方) · [日課と開発](#日課と開発) · [イベントと強敵襲来](#イベントと強敵襲来) · [動画攻略](#動画攻略)

『SDガンダム ジージェネレーション エターナル』日本版を、Mac の BlueStacks Air で遊ぶための非公式スキル集です。Codex に日課やイベント攻略を任せたり、YouTube の攻略動画から手順を記録して、自分で用意した編成で再現したりできます。

| 出撃前 · V2ガンダムとネティクス | 4ターン目にクリア · 10,578点で星3 |
| :--- | :--- |
| [![フリー部隊の1枠目にV2ガンダム、3枠目にネティクスを配置した出撃準備画面](screenshot/missing-link-team.png)](screenshot/missing-link-team.png) | [![総力戦HARD-3のリザルト。敵29機を撃墜し、味方2機とも生還](screenshot/missing-link-score.png)](screenshot/missing-link-score.png) |

**実戦例**　MISSING LINK 後半「[SPECIAL] 総力戦HARD-3」で、攻略動画の手順を AUTO オフで再現しました。消費は10 AP。3ターン目に V2 が防御を選び、ネティクスが支援反撃した場面も記録しています。 [攻略動画](https://www.youtube.com/watch?v=CR8UiXZS4qs) · [実戦記録（広東語）](memory/method.md#2026-12-12-手動重現結果--gameid-cr8uixzs4qs)

## はじめ方

Mac のターミナルでリポジトリを取得し、フォルダに移動します。

```sh
git clone https://github.com/0xc0nn1e/g-generation-eternal-skill.git
cd g-generation-eternal-skill
```

Codex でこのフォルダを開きます。プロジェクトを信頼する前に、[実行ルール](.codex/rules/ggen.rules)と[操作ツール](scripts/ggen)を確認してください。Codex がプロジェクトのルールを読み込むと、`./scripts/ggen` の `see` や `tap` など、ルールに一致する操作をサンドボックス外で実行できます。 [Codex のルール設定](https://learn.chatgpt.com/docs/agent-configuration/rules)

**動画の記録だけなら**、[uv](https://docs.astral.sh/uv/) を入れて（例：`brew install uv`）[動画攻略](#動画攻略)へ進んでください。ゲームもブラウザも使いません。

**ゲームを操作する場合**は、まず画面の読み取りだけを試せます。

1. BlueStacks Air で日本版を起動し、ローカル ADB（`127.0.0.1:5555`）を有効にします。動作確認した画面は横向きの 1920 × 1080 です。共通ツールは macOS の Python 3、Swift コンパイラ、Vision を使います。
2. 同じターミナルで次のコマンドを実行します。初回は画面処理ツールのビルドと macOS Vision の日本語認識の準備で 1 分ほどかかります。2 回目以降は 1 秒ほどです。

   ```sh
   ./scripts/ggen see gundam-task-clear && open .ggen/view.jpg
   ```

   **今のゲーム画面が表示されれば接続成功です。** `see` は画面を読み取るだけで、タップも AP 消費もありません。

> [!IMPORTANT]
> ここからは**実際のアカウント**を操作します。AP、CAPITAL、強化素材を消費したり、ユニットを納品したりすることがあります。ダイヤ、課金、回復アイテム、貴重な機体や最後の1機が必要な場合は、先に確認します。ロック中または限界突破が星3の機体は納品しません。

最初はキャラリクエストだけを進める `$gundam-task-clear` がおすすめです。**Codex のチャット欄**に入力してください。Claude Code と OpenCode では `/gundam-task-clear` のように、以下の表の `$` を `/` に置き換えます。リンク先の手順書は広東語です。

**位置が固定のボタンは続けて押します。** ゲーム用スキルは [location.md](memory/location.md) の座標で複数のボタンを一度に押し、毎回押す前に画面を撮って文字を確認します。違えばそこで止まり、Codex に戻します。UI が変わったら、`$gundam-daily-task rescan` のようにコマンドの後ろに `rescan` を付けると、一歩ずつ画面を見て表を更新します。手動で対戦を再現する `$gundam-youtube-follow` は続けて押しません。

**ムービーと会話はスキップします。** 攻撃後の戦闘アニメや新ステージの会話は、SKIP が表示されたら押します。SKIP が出ないストーリー会話は MENU → SKIP を使います。ステージ画面で AP やチケットを使う「スキップ」は消費なので対象外です。各スキルの手順で回数と AP を確認してから押します。

## 日課と開発

| コマンド | 実行内容 |
| --- | --- |
| [`$gundam-task-clear`](skills/gundam-task-clear/SKILL.md) | キャラリクエストを最大3件受注し、納品・報告・報酬受取まで進めます。 |
| [`$gundam-daily-task`](skills/gundam-daily-task/SKILL.md) | デイリー6件を達成してダイヤ50個とイベントミッションの報酬を受け取り、UPGRADE STAGES の一括スキップ、キャラリクエスト3件、プレゼント受取を順に行います。 |
| [`$gundam-robot-develop`](skills/gundam-robot-develop/SKILL.md) | **先に目的の開発経路図を開いてください。** 前提機体の開発とレベル上げを進め、100%になったら報酬4つを受け取ります。 |
| [`$gundam-story-clearap`](skills/gundam-story-clearap/SKILL.md) | MAIN STAGE のストーリーを AP でスキップします。最後のシリーズから右→左の順に、各シリーズの HARD の当日回数（1ステージ1日3回）を使い切ります。HARD が終わって AP が残れば、最後のシリーズの最後の NORMAL から前へ、**AP がスキップ1回分を下回るまで**進めます。 |

| キャラリクエスト | 開発経路図 |
| :--- | :--- |
| [![グエルの依頼。水星の魔女の機体に強化データを5個使う条件が表示されている](screenshot/character-request.png)](screenshot/character-request.png) | [![地球連邦の開発経路図。登録状況100%で報酬4つにチェックが付いている](screenshot/development-map.png)](screenshot/development-map.png) |
| この依頼では対象シリーズと必要数を確認し、強化データを5個選びます。 | 左下のマップで未開発機を探し、右上で報酬の受取状況を確認します。 |

日課にはキャラリクエストも含まれます。両方を続けて依頼する必要はありません。Vガンダムの最後の3ステージは、50 AP の条件を満たした後も当日分の残り回数を使います。

<details>
<summary>デイリーミッションの画面を見る</summary>

[![ミッションのデイリータブ。AP 消費は50/50で、右下に一括受取](screenshot/daily-missions.png)](screenshot/daily-missions.png)

「ミッション → デイリー」で進捗を確認し、右下の「一括受取」を使います。ダイヤ50個の受取状況は、一覧を一番下までスクロールして確認できます。

</details>

| ストーリーのシリーズ一覧 | ストーリーのステージセレクト |
| :--- | :--- |
| [![シリーズ一覧は上・中・下の3段。左から UC、上段の閃光のハサウェイ、下段の AGE、NT](screenshot/story-series.png)](screenshot/story-series.png) | [![UC のステージセレクト。HARD 1 は残り3/3、HARD 2 は1/3、HARD 3 と 4 は0/3](screenshot/story-stages.png)](screenshot/story-stages.png) |
| 一覧は上・中・下の3段です。段に関係なく横の位置で右から左へ進みます。この画面では NT → 閃光のハサウェイ → AGE → UC。 | 各ステージの下の「n/3」が当日の残り回数です。HARD 3・4 は使い切り（回数上限）、HARD 2 は残り1回です。 |

AP が3回分に足りなくても、スキップ画面は3回が初期値で、AP がマイナス表示になります。スキルは回数を減らし、AP がマイナスでなくなってから実行します。

## イベントと強敵襲来

| コマンド | 対象と進め方 |
| --- | --- |
| [`$gundam-event-new`](skills/gundam-event-new/SKILL.md) | 一覧の先頭イベントで、未クリアのステージを SPECIAL HARD まで AUTO で進めます。シリーズ部隊は自動編成し、フリー部隊は維持します。 |
| [`$gundam-event-clearap`](skills/gundam-event-clearap/SKILL.md) | 先頭のイベントが「大規模攻略戦」なら2番目、それ以外は先頭を選びます。HARD 直前の NORMAL を**手持ち AP で可能な限り**スキップします。その後「ミッション → イベント」で、赤いひし形が点滅しているイベントのミッション報酬を受け取ります。 |
| [`$gundam-large-battle`](skills/gundam-large-battle/SKILL.md) | 「大規模攻略戦」の未コンプリート区域を PP の範囲で進めます。初回報酬のある戦闘を優先して AUTO で戦い、交信基地のブースト、コンテナを回り、指定機体の納品で仲間を強化します。AUTO で勝てない戦闘は報告します。補給基地は PP があふれない時に使い、**ダイヤで PP は回復しません**。 |
| [`$gundam-event-boss`](skills/gundam-event-boss/SKILL.md) | ストーリーイベント「ボスバトル」の EXPERT を、手持ちの挑戦チケットで毎回最大回数スキップします。Rare Boss が出たら先にスキップし、EXPERT に戻ってチケットが足りなくなるまで続けます。 |
| [`$gundam-boss-event-clearap`](skills/gundam-boss-event-clearap/SKILL.md) | 強敵襲来の先頭の敵を EXPERT で最大6回スキップします。回数は全敵で共通です。 |
| [`$gundam-boss-event-challenge 3`](skills/gundam-boss-event-challenge/SKILL.md) | 左から3体目に挑戦します。番号は `1`〜`4`。省略時は開いている敵のステージセレクトを使い、それ以外では先頭の敵を選びます。 |

| イベントのスキップ | 強敵襲来のステージセレクト |
| :--- | :--- |
| [![呪いの終焉のスキップに必要な10 APに対して残り8 AP](screenshot/event-stages.png)](screenshot/event-stages.png) | [![強敵襲来のステージセレクト。CHALLENGEはLv18、EXPERTはスキップ残り0回](screenshot/boss-challenge.png)](screenshot/boss-challenge.png) |
| この例では残り8 AP、必要量は10 AP。スキップはここまでで、AP は補充しません。 | 表示中の Lv18 が次の対象とは限りません。難易度設定で初回報酬とクリア状況を調べます。 |

CHALLENGE に鍵が付いている場合は、その敵の EXPERT クリアが必要です。必要 AP を伝え、了承を得てから EXPERT に出撃します。初挑戦の敵は Lv12 から始め、負けたら Lv10、Lv5 の順に試します。挑戦済みの敵は、初回報酬にダイヤがある未クリアの最低レベルから。勝利後は次のダイヤ報酬まで進み、敗北または対象がなくなった時点で終了します。上のレベルをクリアすると、未獲得の下位レベルの初回報酬もまとめて獲得できます。

## 動画攻略

以下は Codex のチャットに入力する例です。Claude Code と OpenCode では先頭の `$` を `/` に置き換えます。別の動画を使う場合は、1つ目のコマンドの URL と、2つ目と3つ目のコマンドの GameID を差し替えてください。 [Codex のスキル](https://learn.chatgpt.com/docs/build-skills) · [Claude Code のスキル](https://code.claude.com/docs/en/skills)

**1．[動画から記録する](skills/gundam-youtube-record/SKILL.md)**　[`scripts/ggen-video`](scripts/ggen-video) で動画をローカルに保存するので、広告は入りません。時刻入りのコマ一覧と原寸フレームで確認し、実際に攻撃・待機した場面を[手順](memory/method.md)に記録します。[パイロット](memory/pilot.md)と[機体・OP](memory/robot.md)のメモも更新します。ゲームには触れません。

```text
$gundam-youtube-record https://www.youtube.com/watch?v=CR8UiXZS4qs
```

**2．[動画の編成をそろえる](skills/gundam-team-setting/SKILL.md)**　動画 ID がそのまま GameID です。記録をもとに、出撃準備で動画の機体・パイロット・OP・サポーターをそろえます。持っていない機体は開発できるか調べ、LV、限界突破、使う武装の LV が足りなければ CAPITAL と強化素材で強化します。SP化が必要なときは先に確認し、手に入らないものは代わりを選んで報告します。出撃はしません。

```text
$gundam-team-setting CR8UiXZS4qs
```

**3．[ゲームで再現する](skills/gundam-youtube-follow/SKILL.md)**　対象ステージを開き、2 でそろえた部隊で実行します。冒頭の例は記録済みなので、対象ステージを選べる間は 2 から試せます。

```text
$gundam-youtube-follow CR8UiXZS4qs
```

敵のターンも AUTO を切り、記録に沿って反撃や支援を選びます。記録どおりに動けなくなったら、その場で止まり、どの行動ができないかを報告します。命中やダメージによって結果は変わります。

## 困ったとき

<details>
<summary>スキルが候補に出ない</summary>

チャットで手順ファイルを指定できます。例えば「`skills/gundam-task-clear/SKILL.md` を読んで、キャラリクエストを3件進めて」と依頼します。動画関連はコマンドに `skills/gundam-youtube-record/SKILL.md` または `skills/gundam-youtube-follow/SKILL.md` を添えてください。

</details>

<details>
<summary>ゲーム画面を読み取れない</summary>

BlueStacks Air とローカル ADB を確認し、ターミナルで接続し直します。`devices` に `127.0.0.1:5555` が `device` と表示されたら、もう一度 `see` を試してください。

```sh
/Applications/BlueStacks.app/Contents/MacOS/hd-adb connect 127.0.0.1:5555
/Applications/BlueStacks.app/Contents/MacOS/hd-adb devices
```

</details>

<details>
<summary>途中で止まったときはどこから再開する？</summary>

`./scripts/ggen status gundam-task-clear` で最後に保存した進捗を確認できます。新しいチャットで同じコマンドに「画面と保存済みの進捗を確認して、残りだけ続けて」と添えてください。納品や出撃の直後は特に、結果を確認してから再開します。

画面と操作ログは Git 管理外の `.ggen/` に保存します。公開用の画像は [screenshot/](screenshot/)、動画の攻略メモは [memory/](memory/) にあります。

</details>
