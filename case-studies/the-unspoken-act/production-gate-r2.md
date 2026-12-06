# The Unspoken Act — R2 production gates and release (2026-12-06)

## Outcome
Independent game, PC-oriented HTML5 puzzle, released free at https://embertrail-studio.itch.io/the-unspoken-act. 30 scenes / 6 acts / 38 stages / two endings. Not a native Windows package, not an AAA certification.

## Evidence chain
- P1 fixed projection geometry and optical predicates, actual native geometry/negative routes tested.
- P2 original separately authored visual layers and procedural audio. Earlier native lamp rail cue was missing despite fixture-injected event passing; repair tested via actual input. Do not substitute manually fired events for genuine game event hooks.
- P3 R1 author integrated all 38 phases, but independent P4 rejected visual regression: tiny geometric mannequin, materially worse stage/role readability and generic flat UI. Also stale solo curtain text 100% while slider was 0%.
- R2 used original actor/witness art alpha within unchanged physical footprints, separate visually explicit character wing (not a projection), contextual role, richer evidence area, compact 12px+ semantic labels and 44px+ controls. Actual solo ending caption refreshed. Author and nonauthor tested the final exact bytes.
- Independent P4: 114/114 native phase records across 1280x720, 960x540, 640x360; 114 negative attempts did not mutate save; 114 stage-only inspector states and actual 240x128 earned photos; 15 reload checkpoints, two endings and replay; 21 actual audio events; zero error/viewport regressions. Original optical geometry remained unchanged. Do not replace physical stage values to make target screenshots larger.
- P5 exact web allowlist: 25 files, 24 runtime byte-identical to source, one release credits document (stale P2 note excluded). No author QA scripts, contract or proof included. Actual sustained browser frame p95 ~16.8ms across three sizes; two >50ms events at 640, no sustained stall. 2 fresh visible UI AI proxies completed first scene and entered scene2, not human retention/UX evidence. Native audio mixer peak 0.112 FS, mute tail zero; quiet intentional puzzle cues, no clipping.
- Actual hosted native keyboard: curtain100%, lamp87%, opening photograph Record→archive saved/scene1 phase2. Public listing verified, 24/25 hosted files byte exact; index contained whole original plus 87-byte itch helper. This is genuine uploader QA, not player analytics.

## Durable exact identifiers
- Source SHA256 df747cff07c8e02c9ded47b99a634856fb72e7c66429537df1ec1db37b690898
- Public runtime ZIP SHA256 32a05d9e81d1b393c50d4424d37490b6071c78704e28861a4774cc277d524553
- Independent P4 proof SHA256 e2a3cb2f27e6e060c1edf96c973981cb9ae875d66073b7656032550cb1af28db
- Independent P5 proof SHA256 8912779b7fd3088b48735071543ca409039589b37cfb01a1f4b85f8405f1ff2b
- Public proof SHA256 ef92d75faa2268f5d8d3d4ed84233a10fde89c82ee2654a603dbed58960ab1e1
- Private production branch final runtime commit 858b37b6d18cfc1dd30a30de6b30130d8abc69cb; proof/docs append a280e88f3603037f82817927f7a611c0b894320e. 
- itch game 5532737, browser host 21144226, video separate 21144237.

## Generalize (do not copy game rules/art)
1. **Same-camera visual gate after integration**: compare actual earlier approved runtime, target art and latest native output at the same dimensions; geometric correctness cannot pass visual regressions. Separate a nonphysical decorative role view from model/optical bounds if needed.
2. **Visible functional semantics**: actual state labels update on every direct state transition, including ending choices before reload. Test UI labels, model state, save and visible geometry together.
3. **Native photo evidence**: capture actual render after state predicate, persist immutable visual thumbnail and geometry; wrong attempts must not earn/save records. Reopen real stored thumbnail, not a regenerated illustration.
4. **Checkpoint evidence before long tests**: a cloud restart destroyed unarchived temporary QA runs, despite exact source surviving. Recover source by hash, rerun actual proof, publish only reproducible evidence.
5. **Release allowlist and public verification**: keep source scripts/private proof out of shipped package, disclose AI and provenance accurately; validate actual hosted game, compare every hosted byte, distinguish storefront uploads from game downloads and owner QA from player traffic.
