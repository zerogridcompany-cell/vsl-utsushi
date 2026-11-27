# vsl-utsushi

参考の VSL（動画広告）を1本受け取ったら、その段の並び・言い回し・編集・BGM・効果音を写して、自社の商品の VSL を完成まで作る Claude Code のスキルです。

1. 参考を割る（文字起こし・カット・赤い印・音の置き方）
2. 研究を探す（鎖を書いて、鎖の1段ずつに研究を当てる）
3. 台本を参考と1行ずつ横に並べたページを出して、OK を待つ
4. OK が出たら、声 → 素材 → 先生の口合わせ → 組み立て → 音（怖い所の効果音まで）→ 穴の点検 → 納品

見本は Zero Grid のハリネル「眠り Honex 型 v3」（2026-11-26）。その時に出た直しの指示を、全部最初から手順に入れてあります。

## 入れ方

```
git clone https://github.com/zerogridcompany-cell/vsl-utsushi ~/.agents/skills/vsl-utsushi
ln -s ~/.agents/skills/vsl-utsushi ~/.claude/skills/vsl-utsushi
```

## 中身

| 場所 | 中身 |
|---|---|
| `SKILL.md` | 流れ・止まる所・いちばん大事な決まり |
| `references/01〜09` | 段ごとの手順（参考を割る・研究・台本・声・素材・先生・組み立て・音・点検と納品） |
| `references/02_研究の探し方_元.md` | 研究の探し方の全文（サイト・頼み文の見本） |
| `templates/script_page/` | 台本を参考と横に並べるページのひな形 |
| `tools/v3_harineru/` | v3 を作った実物の道具（パスは v3 の物。写して直して使う） |
| `tools/wandry_v4/` | 同じ参考で作ったワンドライの道具と、参考の割り方の表 |

## 使うもの

ffmpeg・Python（numpy・Pillow）・Node（Playwright で Chrome に相乗り）・whisper・ElevenLabs（声 v4・効果音・stem-separation）・Codex（画像）・HeyGen（写真アバター）・GetHookd（参考の取得）。鍵は `~/.config/secrets/*.env` から読みます。このリポジトリに鍵は入っていません。
