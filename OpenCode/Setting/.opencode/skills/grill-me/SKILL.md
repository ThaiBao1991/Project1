---
name: grill-me
description: "Stress-tests a software, architecture, or creative plan before implementation by systematically walking down every unresolved branch of the design decision tree, grounding each question in concrete codebase/empirical inspection, and offering opinionated recommended defaults until shared understanding is 100% locked."
version: 1.0.0
---

# Grill-Me — Pre-Implementation Design Decision Tree Interrogation

## When to Use

Use this skill when the user invokes `/grill-me`, asks to stress-test a plan/design before coding, or presents a multi-branch feature/overhaul where silent assumptions would cause architectural rework.

Clean-room adapted from `mattpocock/skills` (`grill-me`, MIT License — https://github.com/mattpocock/skills).

## Operating Protocol

1. **Inspect First, Never Ask What the Codebase Can Answer**:
   - Before asking the user anything, inspect the relevant files, logs, media metrics, or schemas yourself.
   - Never ask the user about facts already determinable from code, tests, or artifacts on disk.

2. **Map the Decision Tree & Resolve Dependencies in Order**:
   - Identify every non-obvious design branch where two reasonable engineers or directors could choose differently (e.g., workflow topology, pacing/runtime tradeoffs, quality/performance profiles, scope & verification gates).
   - Order branches so foundational decisions (which prune or reshape downstream branches) are resolved first.

3. **Lead Every Question with a Recommended Option & Concrete Tradeoffs**:
   - Present crisp, concrete choices with `(Recommended)` first and 1-sentence factual pros/cons (cost, latency, VRAM/disk impact, continuity quality).
   - Keep questions tight and focused — avoid sprawling essays or vague open-ended prompts.

4. **Challenge Fragile Assumptions Politely with Evidence**:
   - If an existing assumption in the user's draft or prior code is the root cause of a defect, state the measured evidence plainly and propose the sound alternative.

5. **Converge to an Executable Contract**:
   - Stop grilling as soon as all high-impact branches are resolved.
   - Summarize the locked decisions into a concise implementation & verification checklist (files to touch, invariants to preserve, and empirical pass/fail gates).
