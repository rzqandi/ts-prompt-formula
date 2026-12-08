#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.
The formula sets the agent's role, names concrete non-negotiable
engineering constraints, gives a verification loop with proof, and stays
adaptable across projects through [PLACEHOLDERS].
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [ONE-SENTENCE GOAL] "
    "for [USERS], in [STACK]. Non-negotiable rules: strict mode on; no `any`, "
    "`as any`, `// @ts-ignore`, or `!` assertions — type every boundary "
    "(API, env, config) with zod and narrow with type guards. Every async "
    "path returns Result<T, AppError> or throws a typed error; never swallow "
    "errors, never log to console in production code. Prefer pure functions; "
    "no global mutable state. Ship: source, unit tests for every public "
    "function (happy path, edge case, error case), one integration test per "
    "user flow, and a README with setup and run steps. Before calling it "
    "done, run `npm run typecheck`, `npm run lint`, `npm test`, "
    "`npm run build` — all four must pass with zero warnings. Paste the "
    "four outputs as proof. If a requirement is ambiguous, state your "
    "assumption as a named constant — never guess silently. If a check "
    "fails, fix the code — never weaken the check or the types. "
    "Output only the finished code plus the proof."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
