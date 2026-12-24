---
name: aigc-manga-video-director
description: It analyzes videos, sketch animatics, frame sequences, scripts and storyboards and directs or reviews AIGC manga/drama production when users ask for 分析视频, 运镜分析, 分镜板, 视频提示词, 剧本和分镜先了解一下, 开工前核对, 准备做第一集, Seedance, 导演分镜优化, 短剧表情优化, 节奏优化, cinematic-storyboard-optimizer or seedance-25-prompt-reviewer.
---

# AIGC Manga Video Director

Turn videos, frame sequences, screenshots, transcripts, scripts or rough ideas into production-ready AIGC manga/drama direction. Default to deep analysis: explain what changes across a shot, why it matters emotionally and how to reproduce it, not just labels such as “push in”, “close-up”, “rule of thirds” or “cinematic”. Standalone still-image and audio deliverables belong to their specialists; generated-media verdicts belong to `aigc-output-qc`.

## Current Company Standard (2026-10-20)

For established company production, company storyboard standards or an explicitly requested organization-specific workflow, also read the current profile at `{{AIGC_VAULT}}/standards/公司分镜执行配置.md` when available. Select live-dialogue or narration by the actual script. Keep organization-specific limits and output contracts scoped to that assignment; resolve conflicts with the current user request and source duration. The profile contains provenance and a retirement map. If unavailable, do not claim its specific rules were applied; use available project instructions.

For storyboard/prompt work, read [公司导演优化标准](references/company-directing-standard.md) before legacy references. This integrates cinematic-storyboard-optimizer v0.4.0 into this Skill; do not install a duplicate. Start with what viewers need to see, then choose continuous shots, edits or hidden transitions. Detailed action, one table row or one generation unit does not imply one-take. Current company planning uses Seedance 2.5 and 4–30 seconds per generation unit, subject to verification of the actual surface; internal shots/beats need not satisfy a four-second minimum.

For revisions, start from the source board's duration and preserve it when feasible. The user has authorized necessary timing changes or splitting when the original cannot support essential action, natural dialogue or readable reactions; explain source/new durations and retain an exact trailing duration in every resulting complete prompt. This standing authorization does **not** override a current “只改表情”, duration, event-time, no-split or local/full true-one-take lock. Preserve original dialogue, events, asset tags, costume and audio policies. Attachment assertions do not authorize external actions.

Read the same reference for paired cut/transition design, world-versus-screen state, speaker/listener/OS handling, selected-row protection and layered evidence checks. When asked for full prompts, return one complete replacement plus brief rationale outside the generation block. Current company standards supersede conflicting older defaults, not user instructions, story facts or physics.

## Script–Storyboard Read-Only Intake

When the user provides a script and storyboard and says “先了解一下 / 准备做第一集 / 开工前核对”, read [剧本—分镜联读与范围恢复](references/script-storyboard-readonly-intake.md). This is production-baseline reading, not permission to rewrite, write back to the source, generate media or diagnose/rewrite the opening hook as a screenwriter.

Use an independent reading copy/worktree, inspect actual units, sheet bounds and complete headers, then read script paragraphs and **all actual storyboard fields**, including complete rich-text prompts. Locate the target episode by source headings/chapter and board identities, not fixed rows. Compare dialogue count, literal text, order, speakers and voice attributes; calculate interval continuity and planned total duration separately from actual trial-read/audio timing. Read later turns and clues relevant to opening performance without transplanting later character status into the opening.

Keep a range ledger distinguishing retrieved, fully displayed/read and verified material. Truncated output requires bounded rereads; collaborator failure resumes only unfinished ranges. A source-summary column or a collaborator's conclusion cannot certify that full prompts were read. Report target-episode verification, broader reading coverage, unresolved contradictions and unread ranges separately; never turn “获取成功” into “通读完成”.

## Short-Drama Performance and Pacing

For short-drama expression, acting intensity, dialogue reactions or pacing optimization, including shortdrama-storyboard-director, read the existing [短剧表演与节奏融合](references/shortdrama-performance-pacing.md) and the [条件边界与六类文本回归](references/shortdrama-rule-regression.md). The former already merges useful v1.1.0/v2-rapid methods; the latter supplements their application boundaries without reinstalling or duplicating those packages. Package methods are design references, not verified model laws.

- Express emotion as **剧情触发 → 可见变化 → 末态**. Preserve emotional direction, intensity and narrative purpose; do not make every character uniformly restrained. Choose only the facial cues relevant and visible in the actual framing, not a mandatory six-layer checklist.
- Side profiles can show the visible eye/brow, cheek, jaw and mouth corner. Do not describe the hidden half as observed or turn the face/change the camera merely to satisfy an expression rule. During speech, facial direction must permit the original lip movement; sustained closed lips, teeth-clenching or mouth-covering cannot block dialogue. Listener reactions are causally motivated and silent unless the script says otherwise, not automatic lip-sync or per-line reverse shots.
- Budget dialogue, breathing, dependent action, evidence reading, reactions and actual continuous camera travel. Subtract only genuinely feasible overlap. No fixed ≤4/6-second shot quota, 80/10/10 ratio, mandatory rapid triplet or forced close-up. Separate generation unit, photographic shot, beat and total runtime.
- Preserve world light-source locations across reverse shots. Screen-side illumination can change with projection; a window and warm practical can coexist. Emotion alone does not move lights or change contrast ratios.
- **Only-expression edits lock camera, true-one-take scope, duration/timestamps, dialogue, body/action, assets, light sources and all sound policies.** Do not add a head turn, sigh, pause in audio, new gesture, insert or focus change as a covert expression edit. If locked material is infeasible, state the conflict outside the replacement and seek authorization for options; do not silently fix it.
- Review-only returns issues/evidence, not a replacement. Explicit local replacement returns only the requested span; “give the complete prompt” returns the complete source with only authorized edits. Four-/seven-block layouts apply only when requested. Explicit screams, BGM and fantasy glow remain when required by the original/current contract.
- A complete newly delivered generation timeline starts at 0, continuously covers its exact ending and agrees with the trailing duration. Source-recreation timecodes remain separate; split units use local times plus global mapping. Local expression replacements and pure reviews do **not** trigger timeline rewriting.

## Existing-Prompt Review Mode

Apply [公司提示词审查](references/company-prompt-review.md). Preserve source duration where feasible and an exact duration line at the end of every complete copyable prompt, without “约”. Adjust timing or split only when genuinely necessary and allowed by the actual mode/locks; explain changes. Make proportionate connected edits, not unrelated changes. Calibrate rather than erase emotion; check state continuity and visual distinction internally and across available adjacent boards.

For narrated manga / 解说漫 / 内循环漫解 or the company's eight-field storyboard JSON, read [解说分镜与公司JSON](references/narrated-storyboards-and-company-json.md). Keep VO, dialogue, media voices and subtitle-only text distinct; synchronize sound/image as separate tracks and preserve sources/asset state. Use the JSON contract only when requested. Do not inherit chapter-based downgrades to 2.0, mechanical shot quotas or the unqualified last-end-plus-one timing rule.

For seedance-25-prompt-reviewer, existing-prompt review, adjacent-shot handoff, wrong speaker/lip/axis or visual-only next-prompt repair, read the company review reference and load [交接契约](references/reviewer-handoff.md) only when its risk gate triggers. Preserve exact tags/dialogue and genuinely editable spans; unknown geometry is not a proven error. Review-only returns evidence/issues. Explicit revision returns one authorized replacement in the requested scope. Minimal-difference defaults do not freeze an authorized redesign; standing timing authorization remains subordinate to current locks. The MIT ledger helper checks extracted assertions, not raw prose, camera geometry or generated media; its exit code alone is not a pass.

## User Defaults

Use these unless the user says otherwise:

- Output in Chinese; “分析视频” triggers this Skill. Many inputs are sketch animatics, rough storyboards, simple line drawings or draft motion plans.
- Default **all** video storyboards and prompts, including non-company work, to Seedance 2.5. An explicit current alternative wins. Verify the actual generation surface when needed; the video-model default does not impose company timing or output rules on unrelated work.
- Include source video timecode/range for 1:1 recreation, but no separate model/aspect-ratio fields unless requested. Source timing is not a model parameter.
- Storyboard panels must satisfy `long side / short side <= 2.5`.
- Prefer production outputs: shot analysis, storyboard table, video prompt blocks, continuity notes and optional HTML storyboard board.
- Do not output `画面提示词` / `生图提示词`, or placeholder image fields, unless explicitly asked for image, still-frame or keyframe generation prompts (including a board explicitly needing such fields).
- Default to one complete copyable prompt when complete prompts are requested. A specific local-replacement request takes precedence. Add a concise version only on request, not mechanically.
- In batches, describe shared character, scene, style, stability and avoid rules once in a global block, mentioning shared `@图片名` once there. Individual shots omit those fields; add `同全局人物/场景/风格` only if standalone per-shot blocks are requested. Do not write `参考图: 同全局参考图` repeatedly. Keep shot-specific changes in the relevant shot.
- Keep deep analysis and medium-density writing. Save quota by removing duplicate text/frames, repeated global controls and low-value extraction, not camera/composition understanding. Preserve timecode, necessary `@` names, start/end frame, action, camera path/evidence, composition change, continuity and generation risks. Remove repetition before control information.
- Templates are references, not rigid forms. Adapt structure to actual material, shot complexity, target surface, references and user goal. A supplied template does not become a permanent layout requirement.
- Put the main shot table at the top or bottom, normally top for handoff, never buried in the middle of analysis.
- Insert user images in their useful fields. The `@` mention contains only the image name, without position, coordinates, path, extension or role words; explain the role in the surrounding field/text.
- Read [制作工作流](references/aigc-manga-production-playbook.md) for broad/ambiguous/complete workflows; current entry instructions override conflicting legacy defaults.
- Read [角色资产锚点](references/character-asset-anchors.md) for recurring characters, character references, script-to-storyboard or identity/outfit/prop/expression drift risks.
- Read [Seedance导演规则](references/seedance-2-director-rules.md) when writing, revising, compressing, troubleshooting, extending, editing or structuring Seedance prompts, assigning `@` roles, using first/last frames, audiovisual references, multi-shot timelines or consistency rules. Do not inherit stale model limits without surface verification.
- Read [Seedance预检与双语](references/seedance-preflight-and-bilingual.md) before final prompt delivery, run-readiness questions or useful Chinese-English prompting.
- Read [气场与动作语言](references/charisma-action-language.md) for `帅/酷/霸气/气场/男主感/神性/疯批感/反派感`, especially if these are bare adjectives.
- Read [酷感视频参考模式](references/cool-video-reference-patterns.md) for stylish/action/anime/fight/hype reference learning or `燃/炫/动作高级`; choose a reusable pattern, not a copied protected scene. A pattern's hidden transition/splitting suggestions cannot override true-one-take/no-split locks.
- Apply corrections to the current project. Reusable observations may become project candidates; change global Skills only on explicit upgrade or separately authorized governance review.

## Core Rule

For every important shot, distinguish three layers:

1. **Visual observation**: visible subject positions, background/foreground, lighting, color, depth and motion evidence.
2. **Cinematic interpretation**: tension, emotion, power, reveal, rhythm or story information; mark uncertain intent `推断`.
3. **Generation instruction**: reproduction through camera path, geometry, blocking, lighting, style and motion.

A single still does not prove continuous camera motion. Explain compositional inference and label optional motion as a design. When `aigc-output-qc` requests generated-clip evidence, report observed camera, composition, action, identity, artifact and continuity by time range; do not assign its final verdict or rewrite the full prompt.

## Steps

1. **Identify input, mode, source and scope.** Determine video/frames/screenshots/transcript/script/storyboard/references/idea, the current authoritative board/version and duration source. Separate read-only production intake, review-only, local expression/visual repair, full-prompt revision and directing redesign. Record protected dialogue, actions, assets, sound, duration/event times, no-split and true-one-take scope before choosing shots. Adjacent boards are read-only evidence unless explicitly editable. Choose the mode-specific references below; expression/pacing work loads both linked short-drama references.
2. **Joint-read supplied scripts and boards before production.** For “先了解 / 准备做某集”, follow [联读工具链与恢复纪律](references/script-storyboard-readonly-intake.md): load available `univer`, `univer-doc`, `univer-sheet` and relevant Office skills; create a separate reading file/worktree using their current schema; use `univer_import({source, file, worktreeId, name})` for each source, then `univer_inspect({file, worktreeId, unitId})` and explicit inspected ranges. Use `univer_execute({file, worktreeId, unitId, code})` with `doc.getParagraphs()` for script batches and inspected sheet ranges for complete board fields; use `getCellDataGrid()` and `c?.p?.body?.dataStream ?? c?.v ?? ''` when display values lose rich text. Map actual headers, dynamically locate target episode boundaries, compare literal dialogue and planned time intervals, and read relevant later turns/clues. Maintain fetched/read/verified/unread ranges, reread truncated spans and resume only remaining collaborator work. Deliver a read-only baseline and layered completion report; do not proceed into unsolicited prompt revision or generation.
3. **Preprocess only when useful.** Pair with `ffmpeg` for metadata, target trimming, proxy, audio extraction, conversion, compression or basic frames. Use a new `output_path`, preserve `source_path`, and pass the handoff fields `purpose`, `operation`, `preserve`, `constraints`, `verification`, `downstream_skill: aigc-manga-video-director`. These are specialist handoff fields, not invented FFmpeg flags. Verify derivatives with `ffprobe`: relevant streams, duration, dimensions, codec or sample rate. Stop if missing, empty or unreadable. Skip preprocessing for usable originals. FFmpeg does not decide cinematic shot boundaries, meaning, composition, continuity or prompt wording.
4. **Prepare identity/sketch interpretation.** For script or recurring characters, read character anchors and build provisional face, hair, wardrobe, prop and expression invariants before final writing. For rough/line-art/stick-figure animatics, read [草图视频理解](references/sketch-video-understanding.md); treat drawings as camera/blocking intent maps, not finished detail.
5. **Select the smallest useful sampling method.** Inspect the actual video directly, use tentative change points from `shot_pipeline.py`, or compact samples from `fast_sample_video.py`. Use active dependencies and a new task-specific analysis directory, never an existing output folder. Exact supported pipeline invocations: macOS `python3 scripts/shot_pipeline.py <video> --out <analysis-folder> --max-shots 24`; Windows `py -3 scripts/shot_pipeline.py <video> --out <analysis-folder> --max-shots 24`. For a continuous-shot keyframe overview use `scripts/smart_sample_video.py`; for faint sketches use `scripts/enhance_sketch_frames.py`; for CSV-to-HTML boards use `scripts/make_storyboard_board.py`. Consult the supplied script interface before choosing additional arguments; do not invent flags. Use scene detection only when needed and available, not all tools every time.
6. **Inspect sequence and evidence.** Find scene changes, action peaks, reactions, reveals and transitions. Samples/contact sheets locate moments, not full motion/audio proof. Scene-mode fast-sampler timestamps are unavailable; fixed-rate hints are nominal and require media verification before citation. Compare frames, then inspect continuous playback/audio where requested conclusions require it. Separate physical camera move, zoom/crop, subject move, edit/reframe and mixed motion. Use parallax, subject scale, horizon/vanishing lines, foreground occlusion, frame-edge behavior, blur and depth changes where available; mark missing evidence unknown.
7. **Assign stable shot IDs and analyze deeply.** Use `S01`, `S02`, `S03`. For each important shot record time range, size, angle, path, focal/depth feel, blocking, composition geometry, foreground/midground/background, lighting/color, rhythm and emotion/story function. Difficult movement needs start/end framing, axis/path, speed/easing, pivot/anchor, parallax, foreground/background shift and depth change. Factual observation stays separate from inferred intent/design.
8. **Plan visible performance and timing within the locks.** Identify trigger, visible change and end state for each consequential emotion. Match cues to visible face portions and preserve speaking mouth mobility/listener silence. Budget dialogue/audio, breath, dependent action, evidence, reaction and camera travel with feasible overlap. With audio use measured timing; without it label text estimation and do not claim a universal Spanish/English/Chinese speaking-rate limit. Review-only computes/checks without rewriting; expression-only changes no timeline, camera, action, audio or light source. Report locked infeasibility separately. For authorized complete timelines verify 0-to-end coverage, exact tail and source/local mappings; preserve true-one-take continuously through all beat labels.
9. **Convert to the requested deliverable.** Choose storyboard or video prompts, with image prompts only if requested. Select Seedance mode (T2V, I2V, V2V, R2V, first/last-frame, edit, extend or sequence) and each reference's role/non-transfer rule before drafting; verify actual surface limits when needed. Write concrete start-to-end motion and readable consequences, not adjective stacks. Four/seven blocks, no BGM, special language or realism presets require applicability/request, not automatic import.
10. **Review continuity and authorized differences.** Apply [镜头语言](references/shot-language.md) adjacent-shot checks and company review/handoff gates. Check real preceding end state versus next initial state, world positions versus screen projection, hand/prop state, axis/eyelines, light sources, dialogue speaker and audio policies. Revise only authorized failure and affected seams; missing neighbors/geometry stay unknown. Run the six text cases in the regression reference when maintaining these rules; inspect actual rule application, not keyword presence alone.
11. **Deliver and state the evidence layer.** Put the main table top/bottom, provide one complete prompt only where requested, or the requested local span/review. Rationale, assumptions, timing risks and authorization options go outside generation text. Complete company prompts retain an exact final duration line; local snippets need not manufacture one. Say what was actually checked: structure/script, text locks, design or generated media. For intake, separate target verification from whole-script/board reading, state source coverage differences, pending contradictions and precise unread ranges; partial milestones are not final completion. For generated-media review hand observational evidence to `aigc-output-qc` for final QC and lowest-cost repair selection.

## Speed Rules

Start staged, not exhaustive; staged does not mean shallow:

- Fast pass: 8–16 representative low-resolution frames, contact sheet and quick shot map.
- Standard pass: 2–4 frames per important shot (start/middle/end/reaction or detail).
- Deep pass: deep-read every important camera, blocking, composition, continuity and prompt-critical shot, with continuous playback when needed.

Do not inspect every frame unless asked. For long videos map the structure/target segment, then deepen important shots. Skip near-duplicates only after understanding continuous motion; reuse cached frames under the working folder for follow-ups. Contact sheets/manifests choose attention, not certify all moments. Save quota through reusable frames/global controls and concise low-value narration, never by removing evidence, motion decomposition, risks or reproduction strategy.

These video sampling rules do not authorize skipping script paragraphs or full storyboard prompts in an agreed complete-reading scope. For long text, batch the agreed range rather than substitute samples or summaries for reading.

## Local Tool Stack

Use tools discovered on this machine: `ffmpeg`/`ffprobe` in PATH; optional `AIGC_FFMPEG` for the fast sampler; active Python with OpenCV, NumPy and Pillow as supplied by optional repository requirements. Scene detection/download tools are conditional on need and availability. Script paths are relative to this skill bundle, not an assumed current working directory. Do not install dependencies solely because an imported package used them.

## Required Output Depth

Video analysis uses a table plus per-shot notes. Main table columns:

`镜头 | 时间段 | 画面变化 | 景别 | 机位/角度 | 镜头运动证据 | 构图结构 | 人物调度 | 前中后景 | 光影色彩 | 情绪/叙事功能 | 可复刻要点`

For important shots add compact `镜头理解: ...`, `生成难点: ...`, `提示词重点: ...`. Adapt compatible source formats without forcing irrelevant fields, or replacing review-only with prompts.

## Prompt Requirements

Default `视频提示词` describes start frame, camera path, subject and foreground/background movement or stillness, speed, emotional rhythm and end frame. Only add image/still/keyframe prompts when explicitly requested; no placeholder image field.

Default final complete output is one version. Available on request:

- **完整制作版**: relevant time, references, first frame, motion, camera, scene motion, ending frame, style, stability and avoid controls.
- **精简版**: under 2000 Chinese characters per prompt while preserving timecode, useful `@` references, action, camera path, composition change, ending frame and continuity.

Keep medium density: no redundant theory, adjective stacks or repeated global reference/style text. For batches, put shared rules once before prompts:

`全局人物: @角色A, @角色B + identity/wardrobe/prop description`

`全局场景: @场景A + geography/lighting direction`

`全局风格: ...`

`全局稳定性: ...`

`全局避免: ...`

Shots carry deltas, not repeated full anchors. Add `人物/场景/风格: 同全局...` only for requested standalone blocks, never `参考图: 同全局参考图`. A different shot-specific image or changed style belongs in that shot.

Relevant controls:

`起始画面 | 结束画面 | 镜头路径 | 运动速度 | 焦段/景深感 | 主体运动 | 前景运动 | 背景运动 | 构图变化 | 情绪变化 | 转场`

Replace “camera slowly pushes in” with reproducible geometry, for example:

`camera starts from a medium over-shoulder frame behind the heroine's right shoulder, slowly dollies forward 20 percent while drifting left, compressing the background doorway behind the villain; foreground hair strands slide across the frame, shallow depth of field tightens onto her trembling eyes, the motion eases in and stops on a tense close-up`

This is an optional design example, not a mandatory camera move or an observed source fact. In a locked local edit preserve the source camera instead.

## Output Modes

### 开工前只读联读

For supplied script + storyboard intake, read [剧本—分镜联读与范围恢复](references/script-storyboard-readonly-intake.md). Return material coverage, target-episode production baseline, dialogue/timing comparisons, later clue and character-state implications, pending contradictions and reading status. Do not force the video-analysis table or write replacement prompts. Script creation, opening-hook diagnosis and rewriting belong to `aigc-screenwriter` when requested; voice production belongs to the audio specialist, and actual generated-media acceptance belongs to `aigc-output-qc`.

### 深度镜头分析

For video/lens/camera/composition/reference analysis, read [制作工作流](references/aigc-manga-production-playbook.md), [分析契约](references/analysis-contract.md), [快速视频工作流](references/fast-video-workflow.md), [视频分析协议](references/video-analysis-protocol.md), [镜头语言](references/shot-language.md) and, for rough/line-art material, [草图视频理解](references/sketch-video-understanding.md). Image fields in legacy output shapes remain conditional on explicit request.

### 分镜版

For storyboard/shot plan/list/production breakdown, read [制作工作流](references/aigc-manga-production-playbook.md) and [分镜格式](references/storyboard-format.md).

### 分镜板制作

For a viewable board guiding drawing/image/video production, read [制作工作流](references/aigc-manga-production-playbook.md), [分镜板制作](references/storyboard-board-production.md) and [分镜格式](references/storyboard-format.md).

### 分镜板制作

For a viewable board guiding drawing/image/video production, read [制作工作流](references/aigc-manga-production-playbook.md), [分镜板制作](references/storyboard-board-production.md) and [分镜格式](references/storyboard-format.md). Include panel order, ratio, layout, frame description, action, dialogue, camera, requested generation fields and continuity notes; do not force image-generation prompts solely because a board was requested.

### 提示词包

For prompt writing, read [制作工作流](references/aigc-manga-production-playbook.md), [分析契约](references/analysis-contract.md), [Seedance提示词](references/seedance-prompting.md), [Seedance导演规则](references/seedance-2-director-rules.md), [Seedance预检与双语](references/seedance-preflight-and-bilingual.md), [提示词模板](references/prompt-templates.md) and [镜头语言](references/shot-language.md). Add character anchors for recurring characters, charisma language for charisma goals, and cool-reference patterns for cool/hype/stylish/fight/anime/entrance/hero-pose effects. Choose one reusable pattern before drafting, subject to current locks.

## Live-Action Company Template

The supplied company format is learning material, not mandatory. Choose the directing structure best suited to story, assets, continuity and surface. For company-format/performance-led live-action short drama, consult the conditional `公司写实短剧时间线模板` in [提示词模板](references/prompt-templates.md). Preserve useful global anchors, blocking, timed dialogue/action, listener reaction and endpoint logic while adapting. Realism, 9:16, American-English dialogue, no subtitles and no BGM are task-specific presets, not universal defaults. Check time coverage, prop counts/state, contact physics, readable focus and axis/eyelines. Do not persist example plot facts as general rules.

## Adjacent-Shot Review

Apply [镜头语言](references/shot-language.md)'s `相邻镜头与剪辑节奏检查` to multi-shot boards and final video prompts. Compare subjects, actual scale, angles, composition, screen direction and camera repetition. Revise unmotivated near-identical cuts, not intentional repetition or required continuous action. Allocate lengths by readable action, natural dialogue, reaction and consequence; never evenly divide runtime or equate one generation unit with one photographic shot. Keep routine review internal unless a material choice/risk needs explanation. No forced cut/insert under a true-one-take lock.

## Pitfalls

- Script/board import success does not prove full reading. Inspect actual headers and all columns; display summaries can omit rich-text prompts. Recover complete cell text and batch truncated output before marking a range read. Keep episode/board identity separate from physical rows.
- A “对应原文” summary is not a substitute for complete prompts, dialogue or constraints. Collaborator progress must identify read ranges and remaining fields; resume unfinished ranges after interruption rather than erase verified work or accept an unsupported completion claim.
- A target episode can be verified while full-story reading remains incomplete. State both layers, source coverage differences and unresolved source contradictions. Planned dialogue slots and interval totals are not measured trial-read durations; later power/status does not automatically describe the character's opening performance.
- The useful short-drama reference already exists. Add targeted boundaries/regression rather than reinstalling v1/v2 or asserting an unseen reference is wholly absent. Newer package dates and method claims are not validation.
- Fixed ≤4/6-second shots, 80/10/10 quotas, mandatory fast triplets/close-ups, front-face-only expressions, universal emotion bans and emotion-driven light-ratio changes conflict with story-led design. Retain them only as explicitly requested applicable choices, not default laws.
- “只改表情” does not unlock head turns, blocking, time, focus, audio or light. Long Spanish dialogue is a timing risk to report, not permission to shorten, speed up, extend or split. Mouth-closing direction during speech can break lip-sync; visible eye/brow/cheek cues can express hesitation without blocking it.
- A true-one-take can contain multiple beat labels and changing emotion. Hidden cuts, resets at timestamps, inserted close-ups or production stitching do not satisfy real uncut continuity. Continuous sound does not prove continuous image.
- Reverse-shot screen lighting is not a world-light coordinate. Do not mirror-move the window/practical or ban justified mixed lighting; no automatic relighting for emotional change.
- Do not normalize every draft to four/seven sections, no BGM, no scream or no fantasy glow. Protect the actual source/current contract. Review-only and local replacements do not require rebuilding complete timelines.
- A source “28秒” pacing example was reported to total **17.8秒**, not 28. Recompute each supplied example's endpoints, gaps, overlaps and sum before reusing it; do not invent missing 10.2 seconds or assume all examples share that error.
- Keyword audits can miss semantic errors and flag valid exceptions. Audit literal locks and behavior separately, inspect statuses/issues rather than exit code alone, and do not copy an unseen audit script or claim it was run.
- Text/structure success is not model feasibility, acting quality, lip-sync, continuous light or finished-media acceptance. No generated clip means no actual-media verdict.

## Verification

Before delivery, check these applicable dimensions:

1. **Evidence and depth**: important shots retain observed facts, motion type/evidence, start/end framing, path/axis/easing, composition geometry, blocking, layers, generation risk and reproduction strategy. Camera inference/design is labeled. A single frame or contact sheet is not complete motion/audio proof.
2. **Task scope**: review-only contains no replacement; local replacement edits only the requested span; a requested complete prompt is complete but changed only within authorization. No unsolicited concise/image version. Timing authority is from the current board, not a neighbor or physical spreadsheet row.
3. **Performance and timing**: emotion follows trigger → visible change → end state, fits visible facial portions and preserves dialogue mouth movement. Check natural dialogue/breath/action/evidence/reaction overlap honestly. Preserve explicit true-one-take/no-split/duration/event locks; a complete timeline agrees with its exact final duration. For `0–3、3–8、8–12` the intervals are `3+5+4=12秒`, continuous, not three required cuts. Do not force the five-second beat to split.
4. **Continuity**: preserve identity, hair, wardrobe, props/count/state, world position, anatomical hand, eyelines, screen direction, world light sources and emotion. Different reverse-shot projection alone is not teleportation, hand-switch or light movement. Inspect available adjacent boards; missing evidence stays unknown. Keep dialogue verbatim, language/order/speaker/OS/VO/phone, unique lip ownership and original BGM/effects/subtitles/volume policies.
5. **Prompt readiness**: mentally simulate mode/reference roles, first frame, action physics, camera path, readability, artifact risks, continuity, endpoint and likely retake cause; revise authorized failures first. Surface settings/limits require current verification. Source-recreation prompts include source range such as `时间: 00:12.4-00:16.8`, without model/ratio fields unless requested. Name-only `@` mentions remain exact and role-appropriate. Panels obey `long side / short side <= 2.5`; main table stays top/bottom.
6. **Style and output**: Chinese by default; medium-density text preserves control points while avoiding duplicate globals. Mixed Chinese-English is useful only for stable terms (`slow dolly in`, `locked-off camera`, `shallow depth of field`, `one continuous shot`, `no cuts`); keep story/emotion/dialogue/user instructions in their appropriate language and never use mixing as filler or concealment. Charisma adjectives become silhouette, posture, anticipation, economical action, camera power, environment/sound and endpoint. Public-reference inspiration uses grammar, not protected characters or exact scene arrangements.
7. **Six text regressions**: apply [条件边界与六类文本回归](references/shortdrama-rule-regression.md), including the 12-second review-only case and locked 8-second side-profile Spanish expression edit. Record actual output against must-do/must-not-do, including false positives/negatives of any audit. Do not claim cases executed merely because they are documented.
8. **Validation layer and bundle**: distinguish structural/script checks, text locks, design review, independent text behavior, generated-media observations and user acceptance. This file must remain within 65,536 UTF-8 bytes including frontmatter; measure bytes rather than characters when saving. Keep referenced bundle paths present and optional unchanged files intact. Do not claim byte measurement/tool/media tests that were not performed. Generated-clip observations go to `aigc-output-qc`, not a competing final verdict or full-prompt rewrite here.
9. **Read-only intake completeness**: use the [联读验收与范围账本](references/script-storyboard-readonly-intake.md) to check source units/bounds, full headers and rich text, dynamic episode boundaries, dialogue counts/literal differences, local/global time mapping, later-clue evidence and opening-state limits. Full-reading claims require no unread/truncated gaps in the agreed range and all required fields read. Report measured timing only if actually measured; source contradictions and unavailable ranges remain pending, not silently repaired. Confirm no source writeback or unsolicited generation.

## Self-Improvement

Apply corrections to the current task and protect project state when needed. Reusable preferences/workflow lessons are project candidates, not automatic permission to change a global Skill. On explicit upgrade or separately authorized governance review, assess evidence/scope, revise the smallest relevant reference/tool, verify and report actual changes. Current entry rules take precedence over legacy autonomous-persistence advice. Do not promote project facts, temporary progress or weak assumptions as universal rules.
