import { Code } from "@/components/code"
import { CopyButton } from "@/components/copy-button"
import { Docs } from "@/components/docs"
import { to } from "@/lib/site"

const PROMPT = `Write a Chemlean program for the science I describe.

First read the language reference: https://tinyhumansai.github.io/totum/llms.txt

Save the program as a file ending in .chem.py, then check it:

uvx chemlean file.chem.py

Each problem is printed as "file:line: error: message", and the exit code is 1. Fix the program until the check passes. Do not delete a theorem or weaken it to make it pass. If something I asked for is false, tell me.`

export default function Agents({ path }: { path: string }) {
  return (
    <Docs path={path} title="Use it with an agent">
      <div className="prose">
        <p>
          An agent can state science fluently and still be wrong. Chemlean gives
          it something that says no. The language is small enough to learn from
          one page, and the checker says what to fix and where.
        </p>
        <p>
          Give your agent this prompt, followed by the science you want checked:
        </p>
        <div className="rounded-lg border bg-card p-4 text-base whitespace-pre-wrap">
          {PROMPT}
        </div>
        <CopyButton text={PROMPT} label="Copy prompt" />
        <h2 id="what-it-reads">What it reads</h2>
        <p>
          The reference, the map of the library, and every example are in one
          plain-text file,{" "}
          <a className="link" href={to("/llms.txt")}>
            llms.txt
          </a>
          .
        </p>
        <h2 id="what-it-gets-back">What it gets back</h2>
        <p>
          Every false claim is reported in one run. An unbalanced reaction comes
          with the count of each element that is off:
        </p>
        <Code>
          {
            "burn.chem.py:3: error: not balanced: CH4 + O2 -> CO2 + H2O\n  H: 4 on the left, 2 on the right\n  O: 2 on the left, 3 on the right"
          }
        </Code>
        <h2 id="what-you-should-still-read">What you should still read</h2>
        <p>
          The checker tells you that a claim holds, and not that it is the claim
          you meant. Read the theorems. To see which of them rest on
          measurements, run{" "}
          <code className="rounded bg-muted px-1 py-0.5 font-mono text-[0.88em]">
            chemlean --evidence
          </code>
          . Checking a program runs it as Python, so only check programs you
          trust.
        </p>
      </div>
    </Docs>
  )
}
