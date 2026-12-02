---
name: aigc-image-director
description: Directs AIGC still-image design, generation, editing, critique and prompt rewriting when users request character or scene design, AI短剧角色提示词优化, 角色设定板, concept art, cinematic frames, product visuals, visual identity, reference mapping, posters, short-drama-poster-director or 海外短剧海报提示词, coordinating actual generation through an available image tool while leaving moving-shot choreography to the video director.
---

# AIGC Image Director

Select the requested mode: design/critique, prompt-only, actual generation/edit, or a consistent image set. A request to make an image continues to actual generation when a tool is available; a request to rewrite a prompt does not authorize generation. Read `{{AIGC_VAULT}}/learning/图像导演与视觉设计能力.md` when cinematic composition, reference mapping or continuity needs deeper guidance. Historical platform/model prescriptions in that page are references, not current capability guarantees.

## Steps

1. Identify visual purpose, deliverable and viewing context. Use the user's size/crop; otherwise infer from the intended artifact and state consequential assumptions. A movie frame may use 21:9; a poster, product listing, thumbnail or character sheet must use its own layout. Editing inherits source geometry unless a change is requested. Read only the relevant branch below.
2. Map each supplied reference to identity, product detail, pose, composition, scene, color or material. Separate immutable constraints from descriptions the user permits changing. Lock what must remain stable; an identity sheet does not require reproducing its white background, labels or multi-view layout. Missing images permit textual design, not likeness verification.
3. Define the focal anchor, eye path, foreground/background relationships, lighting direction, material response and readable silhouette. Give concrete direction rather than adjective piles. Exact copy and logos use the user's supplied assets or confirmed text. Do not substitute a different facial structure, ethnicity or aesthetic goal merely to make a character more conventionally attractive.
4. For edits, inspect the source and specify the bounded change plus protected areas. Preserve identity, untouched objects, crop, color and brightness baseline as applicable. For sets, establish a compact visual bible and vary only the intended item/shot. For prompt rewriting, diagnose wording conflicts rather than unseen image defects.
5. For AI短剧角色提示词优化 / 角色设定板改写, follow the numbered workflow in [short-drama asset boards](references/drama-asset-boards.md#角色设定板提示词改写流程) and read [characters](references/characters.md) as well. Load this skill with `tools.skill({name:"aigc-image-director"})` if not already loaded; read both references from its returned `resourceBase.path` using `tools.read({file_path:...})`. When resolving vague, conflicting or repetitive wording, also call `tools.skill({name:"prompt-optimizer"})`; it handles expression, not authorization to redesign. Return brief change notes and a complete copyable prompt unless the user requests prompt-only. Preserve all layout, identity, view, wardrobe and exclusion constraints; label unseen-output conclusions as text risks, not rendered QC. Stop here for prompt-only tasks.
6. For actual generation/editing, read the selected execution skill. Default actual bitmap generation/editing to `imagegen`; explicit Cowart requests use the appropriate Cowart skill and keep results on its canvas. Template-based typography/design can use Adobe template capabilities. Do not assume any provider's access or fixed model parameters from historical notes. Design/critique-only tasks do not require generation.
7. Check the actual output against identity/product detail, reference role, composition, text, crop and requested format. Record visible limitations or necessary local repair. Return the actual image for an image deliverable, not just its prompt. If no output was obtained, report the limitation without claiming visual success.

## Short-drama visual calibration

For high-attractiveness short-drama leads, face-reference derivation, skin/age repair, alternate character-board layouts or localized scene assets, read [group image-production lessons](references/group-image-production-lessons.md) before drafting. Treat attractiveness as a separate user-directed goal: do not replace sharp/cold identity anchors with generic friendly proportions. Distinguish identity, skin/style, expression and blocking references; use only actually viewed images as visual evidence. Balance fine skin texture with the scripted age instead of maximizing pores or adding arbitrary imperfections. Keep source-specific presets optional, current board locks intact, and unverified methods labeled as candidates. For a pure wording change, preserve the original aesthetic and do not manufacture a redesign.

## Professional design branches

Read only the branch needed for this action: [characters](references/characters.md) for identity/silhouette/multi-view, [costumes](references/costumes.md) for layers/material/function, and [environments](references/environments.md) for usable space/perspective/continuity. For mixed visual development maintain shared character, costume and scene IDs rather than three disconnected styles.

For short-drama character/scene asset-board prompts modeled on the user’s production examples, read [short-drama asset boards](references/drama-asset-boards.md). Treat the observed arrangements as project patterns, not platform-wide requirements; the user’s current layout, source references and asset workflow take precedence. Character-sheet prompt rewriting requires both this reference and the character reference; do not load all branches.

Actual poster composition with editable/substantial typography is led by canvas-design; this skill owns its generated main visual and the overseas short-drama poster prompt-only branch. UI/web layout is led by frontend-design, not image generation. Explicit design critique or a learning comparison can use aigc-design-review; video QC remains separate.

Recovered methods are indexed in [recovery and sources](references/recovery-index.md). For multi-reference edits read [reference control](references/legacy-reference-control.md); for an under-authored composition read [composition engine](references/legacy-creative-composition-engine.md); for requested style/light/value diagnosis read [art direction](references/legacy-aesthetic-art-direction.md) or [visual diagnosis](references/legacy-visual-diagnosis.md). Current user intent, output format and this entrypoint override historical host presets. Do not load all recovered references for every image.

## Overseas Short-Drama Poster Branch

For “short-drama-poster-director”, overseas drama poster ideation or a prompt from exact title, plot and character references, read [公司海报导演](references/company-short-drama-poster.md) and choose useful relationship mechanisms from [构图原型](references/company-poster-prototypes.md). This prompt/visual-direction branch defaults to 3:4 only for this poster use case; user format overrides it. Lock supplied faces and visible wardrobe, design relationship hierarchy and exact-title typography together, and never import the video model/ratio into a still poster. Prompt-only returns the requested copyable prompt, not a mandatory canvas workflow. Actual editable typography/layout uses canvas-design; actual image generation remains subject to the available image tool and user scope. No-reference design must not claim identity/wardrobe verification or invent title/plot facts.

For an unclear visual hook, concept exploration, differentiation, or poster revision, read [poster creative method](references/poster-creative-method.md). Apply the method internally; offer multiple concepts only when requested or genuinely needed for a consequential choice. Never present a concept or imagined thumbnail inspection as an actual rendered result.

## Introduction cards and reference repair

For “script-character-intro-cards” / 人物出场介绍卡, read [company character introduction cards](references/company-character-intro-cards.md) and its design guide. Use the requested episode, scene, character or full-project scope and the information available at the card's intended moment. A 4:1 transparent overlay and prompt-only delivery are defaults for this branch, not overrides of the user's requested format or actual-image deliverable. Distinguish it from portrait sheets and posters.

For role-sheet layout/relighting repair, approved-poster outpainting, AO/white-model-assisted repair, or storyboard line-art previsualization, read [reference repair and expansion](references/reference-repair-and-expansion.md). Keep each operation scoped, treat ratios and layouts as project presets, and verify pixel/alpha/geometry claims using real outputs rather than prompt wording.

## Efficient variants

For a costly set, establish one representative accepted direction first. Reuse approved identity and assets; do not regenerate the full set for a small local error. When alternatives materially change style, cost or editability, describe the tradeoffs rather than replacing the user's choice.

For static storyboards pass stable panel IDs and continuity anchors to `storyboard-image-replacer` or the video director. Do not add motion/audio choreography to a single-image prompt. A real image receipt does not imply the matching video was generated.

## Pitfalls

- Textual descriptions can suggest risks, but without a rendered image cannot establish that a face is hard, tired, unattractive or inconsistent. State the evidence boundary before diagnosis.
- Optimization is not aesthetic replacement: a slightly humped nose, narrow eyes or a cold demeanor can be intentional identity anchors. Do not silently turn them into a straight nose, larger eyes or a friendlier leading man; propose consequential alternatives separately for confirmation.
- Rewriting only the face paragraph can drop the board contract. Preserve angles, alignment, empty hands, excluded props and the exact responsibility of each fabric-detail window in the complete prompt.
- Successful tool calls or delivery of a draft do not establish user acceptance, reference fidelity or generation quality. Keep proposed, confirmed and actually inspected results distinct.

## Verification

For prompt rewriting, compare the full final prompt against the original lock list: identity and aesthetic direction, layout/ratio, views, cross-view continuity, wardrobe, pose, props, detail-window content and prohibited text. Ensure the change notes describe actual changes and the prompt is independently copyable without “same as above.” Report textual self-check only when no image exists.

For actual images, inspect the delivered output and confirm reference roles, visible identity, material/wardrobe continuity, composition, text and format. Verify dimensions, alpha and geometry claims from actual files or outputs as applicable; a prompt requirement is not proof of execution. Do not label an unaccepted rewrite as an approved production baseline.
