---
id: feature-ui
kind: feature
title: UI feature — new or changed screens, layout or interaction
when:
  - adds or changes screens, components, layout or interaction
  - "make it look like", a mock or screenshot to build from, or "show me a few options"
not_when:
  - the change is behind the UI with no visible difference → feature-standard
  - several sessions or PRs of UI work → feature-large
  - a screen renders wrong or a control misbehaves → bugfix-wrong-output
  - a migration or restyle that must look identical → refactor
reply: what changed on which routes, the chosen variant and why, before / after screenshots per state and width, test output, and the accessibility result when checked
---

## Define
- [x] restate · Write the design contract: the screen's job, its primary action, required states (loading, empty, error, success) and one Out of scope line → gate: contract in the plan file
- [x] before · Screenshot the current route in each required state before changing it → gate: one saved screenshot per state, `new route` noted, or `no browser: <reason>` with the route's test output instead
- [ ] grilling · Ask the open product decisions (copy, flow, who sees it) in numbered rounds, each with a recommended answer · on when: the ask leaves product choices open → skill: grilling · gate: restate block confirmed by an unhedged user reply
- [ ] references · Study two or three reference screens in the product and name the pattern to borrow from each · on when: no mock or existing pattern covers this screen → gate: references listed in the plan file with one borrowed pattern each

## Build
- [ ] prototype · Build two or three structurally different variants on the real route behind one switcher, including one the user did not ask for · on when: the ask leaves layout or interaction open, or the user asks for options → skill: prototype · gate: one screenshot per variant and the user's pick recorded in the plan file
- [x] implement · Build the chosen or specified design with the project's own tokens and components; remove any switcher and losing variants → skill: implement · gate: diff holds only the chosen design
- [x] tdd · Test the behaviour (state transitions, handlers, validation) test-first at the component or route seam → skill: tdd · gate: test output shows red, then green
- [ ] source-check · Cite the docs for each UI library component or API used · on when: the change uses a component library API new to the repo → skill: source-check · gate: every API claim cited or marked `UNVERIFIED:`

## Prove
- [x] after · Screenshot the same states as before at 320, 768, 1024 and 1440 px, in each theme the change affects → gate: before / after pairs saved, each difference intended, or `no browser: <reason>` with the route's test output instead
- [x] prove · Run the suite, typecheck and lint, then complete the primary action on the real route → gate: suite passes and the action is shown in a screenshot or log
- [ ] a11y · Check keyboard path, focus order, labels and WCAG AA contrast with the project's own tooling · on when: the change adds controls, forms or colours → gate: zero serious violations, or each listed with its fix
- [ ] parity · Image-diff screens outside the scope against their before screenshots · on when: the change touches shared components or styles → gate: zero diff on out-of-scope screens

## Ship
- [x] review · Review the diff against the design contract and the repo's standards → skill: review-diff · gate: no open findings, or each one answered
- [ ] unslop · Tighten the user-facing copy · on when: the change adds or rewrites visible text → skill: unslop · gate: each string rewritten or kept with a reason
- [x] commit · Write the commit message and PR body with before / after screenshots under Verification → skill: commit-and-pr · gate: commit created
