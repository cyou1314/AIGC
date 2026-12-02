---
name: aigc-manga-video-director
description: Analyze reference videos, sketch animatics, rough storyboard videos, image sequences, screenshots, or scripts for AIGC manga/drama production. Use for 分析视频, 视频分析, 草图视频, 分镜草图, 动态分镜, 镜头分析, 运镜分析, 分镜, 分镜板, 视频提示词, Seedance, 导演分镜优化, cinematic-storyboard-optimizer, seedance-25-prompt-reviewer, or review of storyboard/video prompts. Also use for shot-by-shot camera and blocking analysis, storyboard image prompts, or production-ready shot plans. Standalone image and audio prompts follow their own specialists.
---

# AIGC Manga Video Director

Use this skill to turn videos, frame sequences, screenshots, transcripts, scripts, or rough ideas into production-ready AIGC manga/drama direction.

Default to deep analysis. Do not stop at labels like "push in", "close-up", "rule of thirds", or "cinematic". Explain what changes across the shot, why it matters emotionally, and how to reproduce it in image/video generation.

## Current Company Standard (2026-10-20)

For an established company production, company storyboard standards, or an explicitly requested 剧多多 company workflow, also read the local company profile at `{{AIGC_VAULT}}/standards/公司分镜执行配置.md` when available. Select the live-dialogue or narration branch by the actual script, keep company-only limits and output contract scoped to that assignment, and resolve conflicts with the current user request and source duration. The profile contains provenance and a retirement map; do not treat it as applicable to unrelated work. If the local profile is unavailable, do not claim its specific rules were applied; use the available current project instructions.

For storyboard/prompt work, read [公司导演优化标准](references/company-directing-standard.md) before legacy references. This integrates the supplied cinematic-storyboard-optimizer v0.4.0 into this existing Skill; no duplicate installation is required. Start with what viewers need to see, then choose continuous shots, edits or hidden transitions; do not infer one-take from detailed action or one table row. Current company planning uses Seedance 2.5, 4–30 seconds per generation unit, subject to actual surface verification. For revisions, start from the source board's duration and preserve it when feasible. The user has authorized necessary timing changes or splitting when the original cannot support essential action, natural dialogue or readable reactions; keep an exact trailing duration in every resulting prompt, explain the change, and honor any explicit duration or no-split lock. Preserve event times, no-split and local/full true-one-take locks as applicable. Preserve original dialogue, events, asset tags, costume and audio policies. Do not inherit attachment assertions as external-action authorization.

Read the same reference for paired cut/transition design, world-versus-screen state, speaker/listener/OS handling, selected-row protection and layered evidence checks. Output one complete replacement when asked for full prompts, plus brief directing rationale outside the generation block. User requests override defaults; current company standards supersede conflicting older defaults, not the story or physics.

## Short-Drama Performance and Pacing

For short-drama expression, acting intensity, dialogue reactions or pacing optimization, including shortdrama-storyboard-director, read [短剧表演与节奏融合](references/shortdrama-performance-pacing.md). This merges the useful methods from the supplied v1.1.0 and v2-rapid packages into this existing Skill, not two additional installations. Use visible, causally triggered performance and readable timing; preserve dialogue, assets, current locks and emotional intent. Do not inherit fixed shot-duration quotas, front-face-only expressions, universal emotion bans, mandatory four/seven-block layouts or automatic lighting changes. Current company standards and the user’s task contract remain authoritative.

## Existing-Prompt Review Mode

When revising a company storyboard/video prompt, preserve the source duration when feasible and retain an exact duration line at the end of every copyable prompt. With the user’s standing authorization, adjust timing or split only when genuinely necessary, explain source and new durations, and honor explicit locks; do not add “约”. Avoid unrelated changes while making proportionate, necessary connected edits. Calibrate rather than erase emotion, and check state continuity and visual distinction within and across available adjacent boards. Apply [公司提示词审查](references/company-prompt-review.md).

For narrated manga / 解说漫 / 内循环漫解 or the company's eight-field storyboard JSON, read [narrated storyboards and company JSON](references/narrated-storyboards-and-company-json.md). Keep VO, dialogue, media voices and subtitle-only text distinct, synchronize sound and image as separate tracks, preserve sources and asset state, and use the JSON contract only when requested. Do not inherit chapter-based downgrades to 2.0, mechanical shot quotas, or the unqualified last-end-plus-one timing rule from the source document.

For “seedance-25-prompt-reviewer”, existing-prompt review, adjacent-shot handoff, wrong speaker/lip/axis, or visual-only next-prompt repair, read [公司提示词审查](references/company-prompt-review.md); load [交接契约](references/reviewer-handoff.md) only when its risk gate triggers. Preserve exact tags/dialogue and truly editable spans; unknown geometry is not a proven error. Review-only returns evidence and issues, not a rewrite. Explicit revision returns one complete authorized replacement. Review and minimal-difference defaults do not freeze an authorized redesign; necessary duration changes or splits are allowed under the user’s standing authorization unless an explicit lock prohibits them. Apply the user's actual mode and current locks first. The MIT ledger helper checks extracted assertions, not raw prose, camera geometry or generated media. Its exit code alone is not a pass.

## User Defaults

Use these defaults unless the user says otherwise:

- Output in Chinese.
- Treat "分析视频" as a request to use this skill.
- Many inputs are sketch animatics, rough storyboard videos, simple line drawings, or draft motion plans.
- Default all video storyboard and video-prompt projects to Seedance 2.5, including non-company work. An explicit new user instruction to use another target takes priority; verify the actual generation surface when needed. This video-model default does not impose company-specific timing or output rules on unrelated projects.
- Seedance prompt blocks should include source video timecode/time range for 1:1 video recreation, but should not include separate model or aspect-ratio fields unless explicitly requested.
- Storyboard panel aspect ratios must keep `long side / short side <= 2.5`.
- Prefer practical production outputs: shot analysis, storyboard table, Seedance prompt blocks, continuity notes, and optional HTML storyboard board.
- Do not output image-generation prompts (`画面提示词` / `生图提示词`) by default. Only include them when the user explicitly asks for image prompts, keyframe image prompts, or still-frame generation prompts.
- Default to one complete copyable prompt. Provide an additional concise version only when requested; preserve control points rather than duplicating output mechanically.
- For a batch of prompts, write the shared visual style only once as `全局风格`; do not repeat the full style wording inside every shot. In each shot, write `风格: 同全局风格` only when a style field is needed for copyability.
- For batch prompts, describe unified character, scene, style, stability, and avoid rules once at the beginning and `@图片名` there once. Individual shot prompts should omit those unified fields by default; use `同全局人物`, `同全局场景`, or `同全局风格` only if the user asks for each shot to be fully standalone.
- Keep deep analysis as the default. Save quota by reducing duplicate text, redundant frames, repeated global style/stability/avoid fields, and low-value extraction, not by weakening camera-movement or composition understanding.
- Use medium-density writing: do not make analysis or prompts unnecessarily complex, theoretical, or repetitive, but never omit essentials such as timecode, needed `@` names, start/end frame, subject action, camera path and evidence, composition change, continuity, and generation risks. Delete repetition before deleting control information.
- Treat templates as references, not rigid forms. Choose or adapt the prompt/storyboard structure case by case according to the actual material, shot complexity, target model, supplied references, and user goal. When the user provides a template, learn its useful logic and constraints, but do not force every future task into that exact layout.
- Place the main shot table either at the very top or the very bottom of the answer; do not bury it in the middle of analysis text. Default to the top for production handoff.
- When the user provides images, insert them in the exact useful fields, but the `@` reference itself should contain only the image name. Do not put position, coordinates, file paths, file extensions such as `.png`/`.jpg`, or role/location words inside the `@` mention.
- Read `references/aigc-manga-production-playbook.md` when the task is broad, ambiguous, or asks for a complete workflow.
- Read `references/character-asset-anchors.md` when the task includes recurring characters, character reference images, script-to-storyboard work, or any risk of face, outfit, prop, or expression drift.
- Read `references/seedance-2-director-rules.md` when writing, revising, compressing, troubleshooting, extending, editing, or structuring Seedance 2 prompts; when assigning `@` references; when using first/last frame, video/audio references, multi-shot timelines, or character-consistency rules.
- Read `references/seedance-preflight-and-bilingual.md` before delivering final Seedance prompts, when the user asks whether a prompt/video can run well, or when Chinese-English mixed prompting may improve clarity.
- Read `references/charisma-action-language.md` when the user asks for `帅`, `酷`, `霸气`, `气场`, `男主感`, `神性`, `疯批感`, `反派感`, or when a prompt risks using those words without concrete camera, action, posture, rhythm, environment, and sound controls.
- Read `references/cool-video-reference-patterns.md` when the user asks to learn from cool/stylish/action/anime/fight/hype videos, wants more `帅`, `酷`, `燃`, `炫`, `动作高级`, or asks for reference-video-inspired camera/action prompt patterns.
- Apply the user’s corrections to the current project. Record reusable observations as project candidates when useful; update a global Skill only on an explicit upgrade request or a separately authorized governance review.

## Core Rule

For every important shot, produce three layers:

1. **Visual observation**: what is visible in the frame, including subject position, background, foreground, lighting, color, depth, and motion evidence.
2. **Cinematic interpretation**: what the shot does for tension, emotion, power relationship, reveal, rhythm, or story information. Mark uncertain intent as `推断`.
3. **Generation instruction**: how to reproduce it with camera path, composition geometry, subject blocking, lighting, style, and motion prompts.

If only one still frame is available, do not invent continuous camera motion. Say what can be inferred from composition and give an optional motion design.

When `aigc-output-qc` requests evidence from a generated clip, report observed camera, composition, action, identity, artifact, and continuity evidence by time range. Do not assign the final QC verdict and do not rewrite the complete prompt.

## Workflow

1. Identify the input type: video, extracted frames, screenshots, transcript, script, storyboard, character references, scene references, or rough idea.
2. When deterministic media preprocessing materially helps, pair with `ffmpeg` for metadata inspection, target-range trimming, lightweight proxy creation, audio extraction, format conversion, compression, or basic frame extraction. Use a new `output_path`, preserve the original `source_path`, and pass `purpose`, `operation`, `preserve`, `constraints`, `verification`, and `downstream_skill: aigc-manga-video-director`.
3. Verify every FFmpeg derivative with `ffprobe` before analysis. Check the relevant stream, duration, dimensions, codec, or sample rate; stop if the derivative is missing, empty, or unreadable. Skip preprocessing when the original source is already usable.
4. Keep ownership boundaries explicit: FFmpeg does not decide shot boundaries, cinematic meaning, camera interpretation, composition, continuity, or prompt wording. This skill and its existing analysis scripts own those decisions.
5. If the input is a script or includes recurring characters, read `references/character-asset-anchors.md` and build provisional character anchors before final prompt writing.
6. If the input is a sketch animatic, rough storyboard, line drawing, or stick-figure video, read `references/sketch-video-understanding.md` and treat the drawing as a camera/blocking intent map.
7. If video is available and sampling helps, choose the smallest useful method: inspect the actual clip directly, use `shot_pipeline.py` for tentative change points, or `fast_sample_video.py` for a compact sample. Enhance sketches only if source readability needs it; use `scenedetect` only when actually needed and available, never force all tools to run. Use the current machine’s dependencies and a new task-specific analysis directory; do not reuse existing output folders.
   - A sample/contact sheet locates moments for closer inspection, not proof of complete motion or sound coverage. Scene-mode fast-sampler timestamps are unavailable; fixed-rate hints are nominal and must be checked against the media before citation.
   - Deepen analysis for important action peaks, reveals, camera moves, difficult angles and continuity; inspect continuous playback and audio when the requested conclusions require them.
8. If a video is available, inspect it as a sequence:
   - find scene changes, action peaks, reaction beats, reveals, and transitions
   - compare frames as clues, then inspect continuous process where the requested camera or action conclusion requires it; mark missing motion evidence unknown
   - note motion direction, speed, easing, and whether the background/foreground parallax supports the inference
   - distinguish physical camera movement, zoom/crop, subject movement, edit/reframe, and mixed movement before writing prompts
9. Break material into stable shot IDs: `S01`, `S02`, `S03`.
10. For each shot, analyze: time range, shot size, camera angle, camera path, focal-length feel, subject blocking, composition geometry, foreground/midground/background, lighting, color, rhythm, and emotional function. For difficult camera movement, break it into start framing, end framing, movement axis, path, speed/easing, pivot/anchor point, parallax evidence, foreground/background shift, and focal-depth change.
11. Convert each shot into storyboard language and AIGC prompts.
12. Keep factual observations separate from inferred directorial intent.
13. For post-generation review, hand observed evidence to `aigc-output-qc`; keep adjudication and lowest-cost repair selection in that skill.

## Speed Rules

Default to a staged workflow instead of extracting many frames at once. Staged does not mean shallow: use it to find where deep analysis is needed.

- **Fast pass**: 8-16 representative frames, low resolution, contact sheet, quick shot map.
- **Standard pass**: 2-4 frames per important shot: start, middle, end, reaction/detail.
- **Deep pass**: deep-read every important shot where camera movement, blocking, composition, continuity, or prompt writing matters.

Do not inspect every frame unless the user explicitly asks for exhaustive analysis. For long videos, first map the whole structure or a target segment, then deep-read the important shots instead of doing shallow summaries.

When frames are visually similar, skip duplicates and describe the continuous motion once. Prefer fewer well-chosen frames over many redundant frames.

Cache extracted frames under the working folder and reuse them on follow-up requests when possible.

Quota-saving must not reduce analysis depth. Save quota by:

- using contact sheets and manifests to choose frames before visual inspection
- reusing cached extracted frames
- skipping near-duplicate frames after motion is understood
- writing shared `全局风格`, `全局稳定性`, and `全局避免` once
- keeping lower-value narration concise while preserving deep camera, composition, blocking, and prompt-critical analysis

## Local Tool Stack

Use the active Python environment and tools discovered on this machine:

- `ffmpeg` and `ffprobe` in PATH for preprocessing and metadata; `AIGC_FFMPEG` is an optional binary path for the fast sampler.
- Python with OpenCV, NumPy and Pillow for analysis scripts, as supplied by the repository's optional requirements file.
- Scene detection or download tools only when required and actually available.

macOS: `python3 scripts/shot_pipeline.py <video> --out <analysis-folder> --max-shots 24`.
Windows: `py -3 scripts/shot_pipeline.py <video> --out <analysis-folder> --max-shots 24`.

Use `scripts\smart_sample_video.py` when the video is one continuous shot and the user only needs a compact keyframe overview.

Use `scripts\make_storyboard_board.py` when the user needs a viewable HTML storyboard board from a CSV shot list.

Use `scripts\enhance_sketch_frames.py` when sketch frames are faint, low contrast, rough, or visually hard to parse.

## Required Output Depth

When the user asks for video analysis, use a table plus per-shot notes. The table must include:

`镜头 | 时间段 | 画面变化 | 景别 | 机位/角度 | 镜头运动证据 | 构图结构 | 人物调度 | 前中后景 | 光影色彩 | 情绪/叙事功能 | 可复刻要点`

For each important shot, add a compact paragraph:

`镜头理解: ...`

`生成难点: ...`

`提示词重点: ...`

## Prompt Requirements

For each generated shot prompt, write the **视频提示词** by default: a motion prompt describing start frame, camera path, subject movement, foreground/background movement, speed, emotional rhythm, and end frame.

Only add **画面提示词 / 生图提示词** when the user explicitly asks for image prompts, still-frame prompts, keyframe image generation, or a storyboard board that needs image-generation fields. Do not include a placeholder image-prompt field otherwise.

For final copyable prompts, default to one complete version. The following variants are available when requested:

- **完整制作版**: keep the current detailed structure, with time, reference images, first frame, motion, camera, scene motion, ending frame, style, stability, and avoid fields as relevant.
- **精简版**: keep the same core intent but compress wording to under 2000 Chinese characters per prompt. Preserve timecode, useful `@` image references, subject action, camera path, composition change, ending frame, and continuity constraints.

Write both versions with medium density: complete enough to reproduce the shot, concise enough to copy. Avoid long stacked adjectives, repeated global style/reference text, or unnecessary theory; preserve every practical control point that affects 1:1 recreation.

For multiple prompts in one answer, put shared character, scene, style, stability, and avoid rules once before the prompts:

`全局人物: @角色A, @角色B + identity/wardrobe/prop description`

`全局场景: @场景A + location geography/lighting direction`

`全局风格: ...`

`全局稳定性: ...`

`全局避免: ...`

Then each shot should omit repeated character/scene/style fields by default. Do not write `参考图: 同全局参考图` or `风格: 同全局风格` in every shot. Only add `人物: 同全局人物`, `场景: 同全局场景`, or `风格: 同全局风格` when the user asks for standalone per-shot prompt blocks. Keep shot-specific lighting, action, camera, or composition changes inside that shot only.

Video prompts must include these fields when relevant:

`起始画面 | 结束画面 | 镜头路径 | 运动速度 | 焦段/景深感 | 主体运动 | 前景运动 | 背景运动 | 构图变化 | 情绪变化 | 转场`

Avoid simple prompts such as "camera slowly pushes in". Replace them with concrete movement:

`camera starts from a medium over-shoulder frame behind the heroine's right shoulder, slowly dollies forward 20 percent while drifting left, compressing the background doorway behind the villain; foreground hair strands slide across the frame, shallow depth of field tightens onto her trembling eyes, the motion eases in and stops on a tense close-up`

## Output Modes

### 深度镜头分析

Use when the user asks to analyze a video, lens movement, camera movement, composition, or reference footage.

Read `references/aigc-manga-production-playbook.md`, `references/analysis-contract.md`, `references/fast-video-workflow.md`, `references/video-analysis-protocol.md`, `references/sketch-video-understanding.md` when the source is rough/line-art, and `references/shot-language.md`.

### 分镜版

Use when the user asks for 分镜, storyboard, shot plan, shot list, or production breakdown.

Read `references/aigc-manga-production-playbook.md` and `references/storyboard-format.md`.

### 分镜板制作

Use when the user asks for 分镜板, storyboard board, visual board, production board, or a board that can guide drawing/image generation/video generation.

Read `references/aigc-manga-production-playbook.md`, `references/storyboard-board-production.md`, and `references/storyboard-format.md`.

### 提示词包

Use when the user asks for prompts, 生图提示词, 视频提示词, 镜头提示词, or style-consistent generation.

Read `references/aigc-manga-production-playbook.md`, `references/analysis-contract.md`, `references/seedance-prompting.md`, `references/seedance-2-director-rules.md`, `references/seedance-preflight-and-bilingual.md`, `references/prompt-templates.md`, `references/character-asset-anchors.md` when characters recur, `references/charisma-action-language.md` when the desired effect is `帅/酷/气场/男主感/神性/反派感`, and `references/shot-language.md`.

When this mode is used for cool, hype, stylish, fight, anime-action, entrance, hero-pose, or high-energy reference-video effects, also read `references/cool-video-reference-patterns.md` and choose one reusable pattern before drafting.

## Live-Action Company Template

The supplied company format is learning material, not a mandatory template. Prioritize the most suitable directing and prompt structure for the current story, assets, continuity, and generation conditions; lock template-specific choices only when explicitly requested for the current task. For a company-format or performance-led live-action short-drama prompt, consult the conditional `公司写实短剧时间线模板` in `references/prompt-templates.md`. Preserve its global anchors, blocking, timed action/dialogue, listener reaction, and endpoint structure; adapt rather than mechanically copying it. Treat realism, 9:16, American-English dialogue, no subtitles, and no BGM as task-specific presets, not universal defaults. Check time coverage, prop counts/state, contact physics, readable focus, and axis/eyeline continuity before delivery. Do not persist example story facts as general skill rules.

## Adjacent-Shot Review

For multi-shot storyboards and final video prompts, read `references/shot-language.md` and apply its `相邻镜头与剪辑节奏检查` before delivery. Inspect adjacent subject, actual shot scale, camera angle, composition, screen direction, and camera repetition. Revise unmotivated near-identical cuts; preserve intentional repetition and axis/action continuity. Allocate shot lengths from readable action, dialogue, reaction, and consequence, never by evenly dividing runtime or equating a generation unit with one shot. Keep this review internal unless a material choice or risk needs explanation.

## Quality Bar

Before finishing, check that:

- Camera movement is supported by frame evidence or explicitly marked as designed/inferred.
- Post-generation evidence requested by `aigc-output-qc` is time-ranged, observational, and free of competing verdicts or full-prompt rewrites.
- Camera movement analysis distinguishes camera move, zoom/crop, subject movement, edit/reframe, and mixed movement. It cites parallax, subject scale, horizon/vanishing lines, foreground occlusion, frame-edge behavior, motion blur, and depth change when available.
- Composition notes mention geometry, subject placement, depth layers, negative space, and attention path.
- Video prompts include start-to-end movement, not only a camera label.
- Before final Seedance prompt delivery, mentally simulate whether the clip can run: mode, reference roles, first frame, action physics, camera path, continuity, artifact risks, endpoint, and likely retake cause. Revise the prompt first; add a short user-facing suggestion only when missing material or splitting the shot would materially improve the result.
- Mixed Chinese-English prompting is allowed when useful: keep story, emotion, continuity, dialogue, and user-facing instructions in Chinese; use concise English only for stable film/camera/style terms such as `slow dolly in`, `locked-off camera`, `shallow depth of field`, `one continuous shot`, `no cuts`. Do not use language mixing as filler or as a way to hide unsafe intent.
- When using online/video reference inspiration, extract reusable directing grammar: shot size, lens feeling, camera path, rhythm, action/reaction, environment response, sound cue, and endpoint. Do not copy protected shot content, character/IP specifics, or a famous scene's exact arrangement.
- If the prompt asks for `帅`, `酷`, `霸气`, `气场`, or similar charisma, translate it into visible silhouette, posture, anticipation, action economy, camera power relation, environmental reaction, sound, and a strong endpoint. Do not leave it as a bare adjective.
- Quota-saving does not justify shallow analysis. Important shots still need evidence, motion decomposition, composition logic, generation risks, and reproduction strategy.
- The output uses medium density: it removes duplicate wording and over-complex phrasing, but keeps timecode, needed `@` references, camera evidence/path, start/end framing, composition change, stability, and avoid constraints.
- Default video prompts to Seedance 2.5 across projects unless the user explicitly specifies a different target; verify the actual surface when needed.
- Seedance prompts choose the correct mode before drafting: T2V, I2V, V2V, R2V, first/last-frame, edit, extend, or sequence. Each supplied reference has an explicit role and, when needed, a non-transfer rule.
- Include source video timecode/time range in Seedance prompt blocks when recreating a reference video, e.g. `时间: 00:12.4-00:16.8`.
- Do not include separate model or aspect-ratio fields in Seedance prompt blocks unless the user explicitly asks for them. Treat `时间` as source-video timing, not a model parameter.
- When modifying a prompt, return the complete final prompt block, not only the changed section. Return one complete copyable version; add a concise alternative only when requested.
- The `精简版` prompt stays under 2000 Chinese characters per prompt while preserving timecode, `@` references, key motion, camera path, ending frame, and continuity.
- For prompt batches, shared style is written once as `全局风格`; individual shots omit the `风格` field unless the user requests standalone prompts or a shot changes style.
- For prompt batches, shared character/scene/style images are `@` mentioned once in the global block; individual shots do not repeat those same `@` names unless a shot uses a different image. Never write `参考图: 同全局参考图`.
- Prompts preserve character identity, wardrobe, props, location, eye line, screen direction, lighting direction, and emotion continuity.
- Recurring characters have usable anchors or compact global identity rules before final prompts; shot prompts include only character deltas unless standalone prompts are requested.
- Storyboard boards include panel order, aspect ratio, layout notes, frame description, action, dialogue, camera, generation prompts, and continuity notes.
- Storyboard panel aspect ratios must stay within `long side / short side <= 2.5`; revise any narrower or wider panel before final output.
- The main shot table is placed at the top or bottom of the response, never in the middle.
- User-provided images are referenced inline by name only, such as `参考图: @角色A`, `首帧: @图1`, `尾帧: @图2`, or a shot table `参考图` column. The field name explains the role; the `@` mention does not include position/path/coordinates/file extension.
- The final output can be handed directly to an AIGC image/video workflow.

## Self-Improvement

Apply corrections to the current task and protect them in the project state when needed. A potentially reusable preference or workflow lesson is a project candidate, not automatic permission to change a global Skill. On an explicit Skill-upgrade request or separately authorized governance review, assess evidence and scope, revise the smallest relevant reference or tool, verify the result, and tell the user what actually changed. Avoid promoting project-specific facts or weakly supported assumptions.
