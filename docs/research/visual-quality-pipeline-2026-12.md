# Visual quality pipeline for agents (research and proposal, 2026-12)

## Summary

The problem: today an agent gets a brief written on the fly, produces one version, and an image-only evaluator scores it /10. That plateaus at 6/10, and the owner is the one who finds the defects.

What the research says, in short:

- A VLM scores badly in absolute terms (scores bunch around 6-7) but compares two images side by side well. So compare, do not score.
- A judge has known biases: it prefers the first image, the longer answer and its own model's output. Swapping the order, mixing models and showing a reference reduce them.
- A judge is trustworthy only if it agrees with the owner on his past verdicts. Measure that agreement before delegating anything to it.
- Generating several candidates and then choosing (best-of-N, tournament) is one of the most solid and cheapest gains, especially at the concept stage.
- Specs written before coding help in theory, but the numbers are thin. The solid parts are checkable acceptance criteria and visual references.

Proposal, by impact:

1. A panel of 4 to 6 concepts per deliverable, narrowed by a tournament of comparisons, then the owner chooses among 2 or 3 finalists. This is the cheapest place for his opinion.
2. A standard brief with references and checkable criteria, reviewed by a second agent before generation.
3. A pairwise judge, anchored on a reference, calibrated on 30 to 50 of the owner's past verdicts. Minimum agreement required before use (80% on unambiguous pairs).
4. Checks without a VLM: palette, silhouette readability, text overflow, screenshot comparison.

Cost: about 3 to 5 times more tokens per visual deliverable, but fewer correction rounds and less owner feedback. Start with point 1 combined with collecting the owner's verdicts, which feeds point 3.

Limit: few sources cover pixel art or Minecraft GUIs. Many conclusions come from general imagery and the web. The 80% threshold is a starting choice, not a published result.

---

## 1. Evidence summary

Strength labels: **Strong** = peer-reviewed or replicated, multiple sources. **Moderate** = one good study or consistent practitioner reports. **Weak** = opinion, vendor claim or untested. Some 2026 items below were seen only as search snippets and are flagged "unverified details".

### 1.1 Spec and brief quality

- Spec-driven development is widely promoted in 2025-2026 (GitHub Spec Kit, AWS Kiro) but controlled evidence is thin. A 2026 repository study of 25,209 spec artifacts found they track task complexity, not fewer defects ([arXiv 2602.00180](https://arxiv.org/abs/2602.00180), 2026, unverified details). A descriptive study of spec files in 73k repos says benefits are "promised but rarely tested" ([arXiv 2608.25202](https://arxiv.org/pdf/2608.25202), 2026). A correlational report links high spec quality with fewer bug-fix commits ([arXiv 2610.07534](https://arxiv.org/pdf/2610.07534), 2026). Verdict: **Weak** that spec documents as such help. Plausible mechanism: less guessing.
- What does have support is the narrower claim that grounded examples improve critique and generation. UICrit showed few-shot examples drawn from designer critiques, with similar screens retrieved, improved LLM design feedback by about 55 percent, though still below human designers ([UICrit, UIST 2024](https://arxiv.org/abs/2407.08850)). **Moderate**.
- Anthropic's guidance on agent evals says to define success as checkable graders and to combine code, model and human graders ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), date not verified, 2025-2026). Exact wording not verified. **Moderate** as practice.
- Criteria are discovered while grading: people's criteria change as they see outputs ("criteria drift") ([Shankar et al., Who Validates the Validators, UIST 2024](https://arxiv.org/abs/2404.12272)). Implication: a brief cannot be perfect upfront, so briefs must be versioned and updated from the owner's verdicts. **Strong** (user study, cited widely).

### 1.2 VLM-as-judge

- Pairwise beats scoring. MLLM-as-a-Judge found models align with humans in pair comparison but diverge in scoring and batch ranking, with biases and hallucinated rationales even in GPT-4V ([Chen et al., ICML 2024](https://arxiv.org/abs/2402.04788)). **Strong**. This matches the observed 6/10 plateau.
- Text-judge biases: position and verbosity bias, plus self-enhancement ([Zheng et al., MT-Bench, 2023](https://arxiv.org/abs/2306.05685), cited from memory). Self-preference is shown directly in [Panickssery et al., 2024](https://arxiv.org/abs/2404.13076) and [arXiv 2410.21819](https://arxiv.org/pdf/2410.21819) (2024). Multimodal versions are benchmarked in [MM-JudgeBias, 2026](https://arxiv.org/pdf/2604.18164) and [arXiv 2604.11589](https://arxiv.org/pdf/2604.11589) (2026, snippet only). **Strong**.
- Mitigations: swap order and require consistency, chain of thought, and diverse-model panels. A panel of smaller judges from different families beat a single large judge on agreement and cost ([Verga et al., PoLL, 2024](https://arxiv.org/abs/2404.18796)). One 2025 study found debate setups can amplify bias while meta-judges resist it ([arXiv 2505.19477](https://arxiv.org/pdf/2505.19477), snippet only). **Moderate**.
- Calibration against humans is the accepted standard. Anthropic lists model graders as needing calibration against human graders, and recommends an "Unknown" option when evidence is insufficient (secondary reports, wording unverified). Re-run the human set whenever the judge model changes ([Arthur, 2025-2026](https://www.arthur.ai/column/can-you-trust-llm-as-judge-calibrating-automated-evals), vendor blog). **Moderate**.
- VLM critics in a refinement loop help for UI code: up to 17.8 percent gain over three cycles on WebDev Arena prompts, with a VLM judge that aligns with human votes ([arXiv 2604.05839](https://arxiv.org/abs/2604.05839), 2026). Specific numbers unverified. Few-shot imitation of critiques stays shallow ([PerceptUI, arXiv 2606.05697](https://arxiv.org/pdf/2606.05697), 2026). **Moderate**.

### 1.3 Divergent generation and selection

- Best-of-N with a verifier is a robust baseline for diffusion. Searching over initial noise with verifiers scales quality with compute, and later work treats best-of-N as the reference to beat ([Ma et al., CVPR 2025](https://arxiv.org/abs/2501.09732); [Sundaresha et al., ICLR 2026](https://arxiv.org/pdf/2512.08985)). Caveat: gains plateau and depend on verifier quality ([arXiv 2506.12633](https://arxiv.org/pdf/2506.12633), 2025). **Strong** that it works, **Moderate** on how far it scales.
- Pairwise votes converted to ratings with Bradley-Terry or Elo are the standard for large-scale preference ranking ([Chatbot Arena, 2024](https://arxiv.org/abs/2403.04132), cited from memory). Learned preference scorers for images exist: ImageReward ([2023](https://arxiv.org/abs/2304.05977)), HPSv2 ([2023](https://arxiv.org/abs/2306.09341)), Pick-a-Pic ([2023](https://arxiv.org/abs/2305.01569)), but these target photoreal and anime aesthetics, not Minecraft pixel art. **Strong** as method, **Weak** as transfer.
- Iterative critique loops: Self-Refine ([Madaan et al., 2023](https://arxiv.org/abs/2303.17651)) and visual critic loops (above). Critique helps when the critic is grounded in something checkable; ungrounded self-critique often does not improve results. **Moderate**.
- Evolutionary search with an automatic evaluator (AlphaEvolve, [DeepMind, 2025](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), cited from memory) works when the evaluator is reliable. For aesthetics it is not, so the human or calibrated judge is the bottleneck. **Opinion** for our case.

### 1.4 Human in the loop at the cheapest stage

- Preference learning from comparisons needs few labels: RLHF from human comparisons used only hundreds to a few thousand queries ([Christiano et al., 2017](https://arxiv.org/abs/1706.03741), cited from memory). For a judge, tens of labelled pairs are enough to measure agreement, not to train it.
- Practical rule from the evidence above: label at the earliest, cheapest artifact (concept thumbnails), because the judge is most reliable and the owner's time is cheapest per decision there. **Opinion**, consistent with what already works in Arffornia (mockup-first, concept-first).

### 1.5 Game industry practice

- Evidence is mostly press and talks, not studies. GDC 2025 coverage reports studios using generative AI as narrow tools such as sketching accelerators, with human review of finals, and quality control as a blocker to production use ([Creative Bloq, 2025](https://www.creativebloq.com/3d/video-game-design/gdc-2025-ai-isnt-the-creative-cure-all-that-some-hoped)). A GDC 2026 session description says VILLAIN uses AI for prototyping while final art stays human ([GDC schedule, 2026](https://schedule.gdconf.com/session/responsible-ai-presented-by-villain-studios/917118)). I found no GDC talk with published QC metrics or failure rates for AI art. **Weak**. The honest conclusion: nobody has published a validated visual gate for AI-generated game art, so ours must be self-calibrated.

### 1.6 Non-VLM checks

- Playtest bots: EA SEED reports RL agents for coverage and bug finding in Battlefield V and Dead Space, with heavy setup cost ([SEED, 2021-2023](https://www.ea.com/technology/news/seed-ml-research-aaa-game-testing)). Good for reachability and crashes, not aesthetics. **Moderate**.
- Visual regression (pixel and perceptual diff such as SSIM), layout lint (overlap, overflow, contrast, minimum text size), and pipeline checks (texture size, naming, budgets) are standard engineering practice; I did not find research quantifying their catch rate. **Opinion** from practice, but cheap and deterministic.
- Pixel-art specific checks can be computed exactly: palette size, hue and value ramps, orphan pixels, outline consistency, silhouette area and aspect against a reference, symmetry, texel density across faces. No published standard; design them ourselves.

## 2. Diagnosis of the current setup

1. Single-screenshot absolute scoring is the weakest mode in the evidence (1.2). A plateau at 6/10 is the expected result of score compression, not necessarily a quality ceiling.
2. One candidate per task means no selection pressure (1.3).
3. Unreviewed briefs push ambiguity into the artifact, and the judge has no reference to anchor on.
4. The owner's past verdicts are not used as data, so the judge is uncalibrated and the owner remains the only real detector.

## 3. Proposal for agent-kit

### (a) Brief template with a review gate

New skill `visual-brief`, output `brief.md` in the task folder, schema:

- Goal and player context: what the player does here, in one paragraph.
- References: 3 to 6 images with one line each saying what to copy and what to avoid. Include at least one in-game reference (Oritech, Create, Immersive Engineering for machines) and one prior owner-approved Arffornia asset. Anti-references from rejected work.
- Hard constraints, machine-checkable: palette (max colors, ramp), pixel size, texture resolution, bounding box, silhouette, GUI scale range, FR and EN string length limits.
- Acceptance criteria: 5 to 8 binary questions answerable from a screenshot ("is the input slot visibly distinct from the output slot at 2x scale?"), each tagged `code` or `judge` or `owner`.
- Non-goals and open questions.
- Brief version and link to the owner verdicts that shaped it.

Review gate: a separate `brief-reviewer` subagent (fresh context, opus) gets only the brief and returns: ambiguities, missing references, criteria that are not checkable, conflicts with the repo's rules. The brief does not go to generation until it returns no blocking items or the orchestrator records why it overrides. Cost is about one short opus call. Because of criteria drift (1.1), the brief is revised at the end of each task from the owner's verdict and stored as a new version. Evidence level for this gate: **Moderate to Weak**. It is cheap, so it is justified on low cost, not on proof.

### (b) Judge design

Replace the single-image /10 evaluator with `visual-judge`:

- **Mode**: pairwise only. Input is two candidates A and B, plus the reference board and acceptance criteria. Output per criterion: A, B, tie, or unknown, with one sentence of evidence tied to image regions, then an overall winner.
- **Bias controls**: run each pair twice with order swapped, accept only consistent verdicts, otherwise tie. Randomize file names. Cap rationale length. Do not tell the judge which candidate came from which model. Use at least two judge model families when affordable (PoLL idea); at minimum, never judge with the generator's own model alone.
- **Reference anchoring**: always include the best approved asset or best-so-far candidate as a fixed anchor. The question becomes "is this better than the anchor" which is what the owner cares about and avoids score compression. Absolute /10 scores are removed from the loop and kept only as a coarse sanity label.
- **Rubric**: criteria from the brief plus a fixed core (silhouette readability at distance, material and texture coherence, detail density, consistency with references, no artifacts). Each criterion judged separately, then combined by simple count, to avoid the single halo score.
- **Calibration set**: from the owner's past verdicts and comments, build 40 to 60 labelled pairs, including the owner-rejected assets versus the approved ones. Keep 30 percent as a held-out test. Add 10 hard cases where a plausible but wrong candidate was rejected.
- **Agreement metrics and threshold**: report raw agreement on non-tie pairs, Cohen's kappa, and the rate of order-swap inconsistency. Proposed trust gate (starting values, to be tuned, not published standards): agreement at least 80 percent and kappa at least 0.6 on the held-out set, inconsistency under 20 percent. Below the gate the judge may only rank, never reject, and every selection goes to the owner. Re-run the whole set when the judge model or rubric changes. Add every new owner verdict to the set.
- **What the judge may not decide**: final acceptance. It filters and ranks. The owner accepts.

### (c) Divergent candidates and tournament

Loop `diverge-and-select`, used at each existing stage (concept, storyboard, model, texture, screen):

1. Generate N candidates with forced diversity: N = 6 at concept, 4 at model or mockup. Diversity comes from different style anchors from the reference board, different seeds and different structural choices written into the prompt, not temperature alone.
2. Hard filter with non-VLM checks (section 3(d) below) to drop broken candidates before any VLM call.
3. Pairwise tournament with the judge. For 6 candidates, a round-robin is 15 pairs, 30 calls with order swap. Above 8 candidates use a Swiss format with 3 rounds. Rank with Bradley-Terry over the results, keep the top 2 or 3 and the anchor.
4. One refinement round on the winner: judge returns the 3 criteria it lost on, generator revises, the revision must beat the previous winner pairwise or it is discarded. Maximum 2 rounds. This prevents refinement drift, a risk with ungrounded critique.
5. Present finalists to the owner.

Stop rule from CLAUDE.md stays: two failed rounds, change method and ask.

### (d) Where the owner's review is cheapest

1. Concept thumbnails: one contact sheet of 2 to 3 finalists, labelled, with the judge's one-line reason. Choice takes seconds. This is the highest-value human decision (it fixes direction before expensive work).
2. Brief sign-off on references and acceptance criteria, once per project type, then reused. Shown as a page with images.
3. Calibration labels: a batch of 10 to 15 pairs ("which is better, or neither") in the status page, done in a few minutes, feeding the judge set. This is the only label type that scales.
4. Final acceptance on model or screen: one look at a small set, only items that passed the gates.

The owner should not review: unfiltered candidates, items that failed hard checks, or single images without an anchor beside them.

### (e) Cost in tokens and time

Rough estimates, assuming roughly 1.5k tokens per image input and 1k output per judgement. These are planning numbers, not measurements, and should be replaced by logged data in stage 1.

- Brief and brief review: about 15k to 30k tokens, 3 to 5 minutes.
- Concept stage with 6 candidates: generation dominated by the image tool; judging 30 calls at about 6k tokens is about 180k tokens, 10 to 15 minutes. A single panel with two judge families doubles that.
- Model stage with 4 candidates: 12 judge calls, about 70k tokens, plus the extra build time of 3 additional candidates. Build time is the real cost for Blockbench models, so run tournaments on concept and storyboard, and build only the winner. This is the main design choice that keeps cost bounded.
- Refinement rounds: 2 at about 40k tokens each.
- Expected total: roughly 3 to 5 times the current token spend for a visual deliverable, offset by fewer correction rounds. Owner time per deliverable should fall to two quick choices and a final look. This offset is a hypothesis to be measured.

### (f) Staged rollout

Stage 0, week 1: log every owner verdict as a structured record (pair or single, assets, outcome, reason). This is free and feeds all later stages.

Stage 1, highest leverage, weeks 1-2: divergent concepts plus pairwise selection at the concept stage only, with the owner choosing among finalists. Reason: it is the cheapest decision point, the evidence for best-of-N and pairwise judging is strongest, and it needs no calibration to be useful because the owner still decides. Measure: owner picks the judge's top-2 at least X percent of the time (use the held-out calibration set from the logs).

Stage 2, weeks 2-3: brief template and reviewer gate on all visual tasks. Measure rework rounds per task.

Stage 3, weeks 3-5: calibrate the judge on 40 to 60 pairs, report agreement and kappa. Only if the trust gate passes, let the judge reject candidates automatically before the owner sees them.

Stage 4, weeks 5-7: non-VLM checks wired as hooks (palette and ramp, silhouette, orphan pixels, text overflow per locale and GUI scale, screenshot diff against the approved reference).

Stage 5, later: tournament at the model and screen stages, multi-family judge panel, refinement loop with the "must beat previous winner" rule. Playtest bots only for reachability of tutorials and zones, not for aesthetics.

Each stage is kept only if it reduces owner-found defects in a before and after comparison on the next 3 to 5 deliverables.

## 4. Open risks

- No published evidence on VLM judging of pixel art, Blockbench renders or Minecraft GUIs. The calibration set is the only proof, and it can be wrong if the owner's taste shifts. Re-label periodically.
- Small calibration sets give wide confidence intervals. 40 pairs at 80 percent agreement has roughly a plus or minus 12 point interval, so the gate is a screening threshold, not a guarantee.
- Many 2026 arXiv items above were verified only through search summaries. Re-check numbers before quoting them outside this doc.
- Tournament cost explodes if candidates are built, not drawn. Keep candidates cheap (images, orthographic sketches) until the winner is chosen.

## 5. First run, 2026-12-16

The loop ran once, on the spec 028 Assembler concepts (6 directions x 2 seeds) and three item icon
sets, in Arffornia_Assets `concepts/spec028/` ([Assets#31](https://github.com/Arffornia/Arffornia_Assets/pull/31)).
Lessons, built into the agent-kit `visual-tournament` skill and its runner
([agent-kit#31](https://github.com/Arffornia/agent-kit/pull/31)):

- **The brief critique pays.** A separate agent, given only the brief, found 7 blocking issues before
  any image was generated. Keep the step.
- **One judge context per order.** The Sonnet judge scored each concept once and derived the pairs:
  absolute scoring in disguise, not pairwise judging. The Opus judge saw both orders of a pair in one
  context, recognised the swapped copy and wrote mirrored reasons. Both runs reported 0 swap
  inconsistencies, which therefore proved nothing about position bias. Fix: every order is its own
  fresh judge call, with random file names and no candidate ids.
- **The reference must be the same kind.** The anchor was an approved Smelter; it lost every pair
  because the Assembler criteria did not apply to it, so it anchored nothing.
- The two judges agreed on the top 3 (A1, A4, A5), which went to the owner as finalists.
- First calibration of the new runner (Opus judge, each order a separate call): 9/10 and then 8/10 agreement
  with 10 owner picks, 95% interval about 49-94%. Enough to rank, too few pairs to let the judge reject alone.
