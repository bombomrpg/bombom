# Quest book layout report - 2026-12-13

Task: fix the quest book so FTB Quests 1.20.1 loads the pack's quests
(bombomrpg/bombom issue 358 - owner: "Criei um mundo novo, abri o menu de
quests do ftb quests e nao tem nenhuma quest"). Branch
`fix/quest-book-layout-358`, PR against `main`.

## Root cause

FTB Quests 2001.4.22 (1.20.1) reads chapters only from
`config/ftbquests/quests/chapters/`. The pack kept its 9 chapter files (stub
entries) at `config/ftbquests/chapters/` - invisible to the mod - plus 67
flat per-quest `.snbt` files in `quests/` root, which the mod also never
reads. Result in game: an empty quest book. The instance mirrored the same
wrong layout.

## What changed

- `pack/overrides/config/ftbquests/quests/chapters/` - the same 9 chapter
  filenames, each quest now embedded in its chapter with the full body (id,
  dependencies, icon, x/y, shape, size, tasks, rewards) taken from the
  matching flat file. Ids, coordinates, the dependency graph and all
  task/reward content are unchanged; this was a layout and text repair only.
- Inline text: every quest carries `title`, `subtitle` and `description`.
  38 quests already had them; for the 29 without (tier1_1..12, tier3_1..8,
  tier4_1..5, tier5_1..4) the text was copied from the `quest.<id>.title` /
  `.quest_subtitle` / `.quest_desc` keys of `lang/pt_br.snbt`. No literal
  `&` exists in any text, so nothing needed the `\&` escape; the generators
  now apply it anyway.
- `lang/` moved to `quests/lang/` (same bytes), keeping the future
  quest-lang-files option open.
- `quests/` root now holds only `chapters/`, `lang/` - `chapter_groups.snbt`
  and `data.snbt` do not exist in the pack and were not invented: the game
  creates both on first load (the instance already has its own pair, dated
  Dec 8, left untouched).
- `tools/gerar-laterais.py` writes its 3 side chapters
  (opt_bosses, craft_trades, post_game) straight into `quests/chapters/`
  with full inline quest entries, and no longer writes flat quest files.
  Idempotency via `tools/ids-laterais.json` kept.
- `tools/verificar-quests.py` rewritten for the merged layout with 5 checks:
  unique hex16 quest ids; dependencies resolve with no cycles and every
  quest reachable from a root; every quest has inline title+subtitle+
  description (and no unescaped `&`); en/pt key parity in `quests/lang`;
  chain intact - `8000000000000005` exists and chapter
  `9000000000000100`'s first quest depends on it.

## Stub vs flat differences

None. A full parity pass over the 9 stub chapters found 67/67 ids matched,
with identical dependencies and x/y in every case - the flat file won by
default but never had to.

## Verifier output

```
PASS 1 ids de quest unicos hex16 (67 quests em 9 capitulos)
PASS 2 dependencias (55 distintas, 5 raizes)
PASS 3 texto inline (67 quests)
PASS 4 lingua en<->pt (259 chaves en, 259 chaves pt)
PASS 5 cadeia t2->t3 (8000000000000005 depende-9000000000000100)
---
5 verificacoes, 0 falhas
exit=0
```

## Idempotency proof (two consecutive runs)

`python tools/gerar-laterais.py` twice; sha256 over the
`quests/chapters` + `quests/lang` trees:

- run 1 == tree before the runs: true
- run 1 == run 2: true

```
chapters/craft_trades.snbt   c0b70cf65ae3ac4c...
chapters/opt_bosses.snbt     704d5c64639c89c4...
chapters/post_game.snbt      95709cc02370734e...
chapters/sidequests.snbt     60110dd97bd5b42d...
chapters/tier1_overworld.snbt 45ffcfcce6ae2566...
chapters/tier2_nether.snbt   ae079dc59389f639...
chapters/tier3_twilight.snbt 53efe1069e5b2eb6...
chapters/tier4_aether.snbt   2512ad76fc080c79...
chapters/tier5_end.snbt      9f55e811bbe40210...
lang/en_us.snbt              2d39eaa55524b897...
lang/pt_br.snbt              f77c94869f0ec2c1...
```

## Zip

`python tools/gerar-zip.py` rebuilt `bombom-0.0.3.zip` (62622.1 KB, 678
files in overrides + manifest). The zip's ftbquests section holds exactly
the 11 expected entries - `overrides/config/ftbquests/quests/chapters/*.snbt`
(9) and `overrides/config/ftbquests/quests/lang/*.snbt` (2) - with zero
entries under `overrides/config/ftbquests/chapters/` and zero loose
`.snbt` quest files in `quests/`.

## Instance sync

`python tools/sincronizar-instancia.py --aplicar` ended in
`EM SINCRONIA`. The stale layout the script never deletes was then removed
by hand, after a dated copy in `.backups/2026-12-13-instancia-ftbquests-antigo/`
(9 old stub chapters, 2 lang files, 67 flat quests):

```
config/ftbquests/quests/
  chapters/          9 chapters (byte-identical to the pack, sha256-verified)
  lang/              en_us.snbt, pt_br.snbt (byte-identical)
  chapter_groups.snbt   (game-written Dec 8, untouched)
  data.snbt             (game-written Dec 8, untouched)
```

No `config/ftbquests/chapters/` and no `config/ftbquests/lang/` left at the
ftbquests root, no flat quest `.snbt` in `quests/`.

## Backups taken (all in `.backups/`, outside git)

- `2026-12-13-quests-flat/` - the 67 flat quest files from the pack
- `2026-12-13-chapters/` - the 9 stub chapters from the pack
- `2026-12-13-lang/` - the 2 lang files before the move
- `2026-12-13-instancia-ftbquests-antigo/` - the instance's stale layout
- `2026-12-13-montar-capitulos.py` - the one-off assembly script used once
  to build the 6 non-side chapters; kept for reference, not part of the PR

## Not done / not touched

- The game was never launched (owner-only). The empty-book fix is proven by
  layout: the chapters now sit where FTB Quests 1.20.1 reads them, and the
  verifier's chain/parity checks pass.
- `manifest.json`, mods and jars untouched.
