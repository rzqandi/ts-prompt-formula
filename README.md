[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rzqandi/ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rzqandi/ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

Entry for the Make.fun bounty **"One-Shot TypeScript Prompt Formula"**
(`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`) — see the
[bounty page on make.fun](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

## What it is

`main.py` writes a single reusable prompt formula to `/output/entry.txt`.
A developer fills in four placeholders — `[APP]`, `[ONE-SENTENCE GOAL]`,
`[USERS]`, `[STACK]` — and pastes the result to an AI coding agent to ship
a clean, zero-bug TypeScript app in one shot.

## The formula

> You are a senior TypeScript engineer. Build [APP]: [ONE-SENTENCE GOAL] for
> [USERS], in [STACK]. Non-negotiable rules: strict mode on; no `any`,
> `as any`, `// @ts-ignore`, or `!` assertions — type every boundary (API,
> env, config) with zod and narrow with type guards. Every async path returns
> Result<T, AppError> or throws a typed error; never swallow errors, never
> log to console in production code. Prefer pure functions; no global mutable
> state. Ship: source, unit tests for every public function (happy path, edge
> case, error case), one integration test per user flow, and a README with
> setup and run steps. Before calling it done, run `npm run typecheck`,
> `npm run lint`, `npm test`, `npm run build` — all four must pass with zero
> warnings. Paste the four outputs as proof. If a requirement is ambiguous,
> state your assumption as a named constant — never guess silently. If a
> check fails, fix the code — never weaken the check or the types. Output
> only the finished code plus the proof.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Output: 991 characters, UTF-8 — inside the competition gate of 1–1000
characters.

## Files

- `main.py` — entrypoint; writes the formula to `/output/entry.txt`
- `LICENSE` — MIT
- `README.md` — this file
- `STRATEGY.md` — why this formula is built to win the judge's criteria
- `.makefun/owner.json` — payout wallet claim file
