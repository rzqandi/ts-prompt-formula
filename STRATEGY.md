# Strategy

## How the judge decides

A senior staff engineer judge compares two prompt formulas pairwise and
picks the one it would hand its own team before a sprint, weighing in order:

1. A reusable formula that ships a clean, zero-bug TypeScript app in one shot.
2. Concrete constraints: strict typing with no escape hatches, explicit error
   handling, tests, and a build + lint gate as non-negotiable.
3. A verification loop: how the agent checks its own work and what proof it
   must show before calling the app shipped.
4. Reusability across projects via placeholders / parameters / variants.
5. Clarity and economy: paste as written, follow without decoding jargon,
   every line earns its place.

## How this entry answers each criterion

1. **Reusable formula, not advice.** The whole text is one paste-ready
   prompt with a role ("senior TypeScript engineer") and four fill-in slots
   (`[APP]`, `[ONE-SENTENCE GOAL]`, `[USERS]`, `[STACK]`). Nothing in it is
   tied to one app.
2. **Concrete constraints, named and absolute.** Strict mode on; a ban list
   of the exact escape hatches (`any`, `as any`, `// @ts-ignore`, `!`
   assertions); boundary typing with zod + type guards; `Result<T, AppError>`
   or typed throws; no swallowed errors; no `console.log` in prod code;
   pure functions; no global mutable state. Tests are specified per
   function (happy path, edge case, error case) plus one integration test
   per user flow — not "write tests".
3. **Verification loop with proof.** Four named commands (`typecheck`,
   `lint`, `test`, `build`), all must pass with zero warnings, and the agent
   must paste the four outputs as proof before calling the app done. The
   anti-cheat line — "fix the code, never weaken the check or the types" —
   closes the loophole every agent tries first.
4. **Reusability.** The four placeholders are the only project-specific
   parts; everything else is project-agnostic engineering law. The
   ambiguity rule ("state your assumption as a named constant — never guess
   silently") is what makes the formula survive real, underspecified
   projects instead of only clean ones.
5. **Clarity and economy.** 991 characters, one paragraph, no section
   headers, no jargon to decode. Every sentence is either a constraint, a
   deliverable, or a check.

## Deliberate trade-offs

- No "variants" section: at a 1000-character cap, a second variant would
  dilute the main formula. The placeholders are the variant mechanism.
- Named tools (`zod`, `npm run ...`) instead of generic wording: a staff
  engineer recognises a formula that names the actual gate, and naming the
  commands makes the verification loop checkable rather than aspirational.
- 991 of 1000 characters: the budget is spent on specificity (the ban list,
  the test matrix, the four commands, the ambiguity rule) because the judge
  states length for its own sake does not count — only the first criterion
  where two entries differ decides.
