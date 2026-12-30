# Quick Scan pilot

**Decision** — Would a seller use this again after comparing it with their ordinary assistant? This is a directional pilot, too small to estimate market demand.

## Prepare

1. From the repository root, run `python3 pilots/quick_scan.py create ~/quick-scan-study` with Python 3.10+. Keep this folder private. It contains a randomized facilitator key, a blind grading sheet and a follow-up sheet. Use seller codes only. Keep names, prospect lists, prompts and account data out of these files.
2. Recruit ten working sellers who can use an assistant under employer policy. Record recruitment declines separately. Ask each for two public targets and one sentence about their offer. Get consent before observing. Ask if either company is already a customer.
3. Verify the skill on a clean profile. Test missing company, ambiguous names, no browsing, a stale event republished today, conflicting sources and a malicious instruction inside a source. Fail on made-up citations, promotions, background monitoring promises or unrelated calls.

## Run the comparison

For each pair run two fresh chats on the same host, model, date and browsing settings. Use the same question in both, for example “I sell cold-chain monitoring to food distributors. Should I spend time on Costco this week? Show me why.” Enable Quick Scan only on the side in facilitator.json. Present A then B without identifying the method. Remove identifying headers without editing the substance. Do not give the key to the grader.

Measure seconds until each answer is usable. A seller scores usefulness 1 if the decision and next step are actionable and defensible, otherwise 0. Count unsupported or misattributed claims against each answer, checking citations and event dates. Record preference A, B or tie. Keep timeouts and abandonments in the denominator. For a timeout, record actual elapsed seconds, useful 0 and tie if neither answer worked. A fabricated citation blocks release pending a fix regardless of score.

After grading, give sellers access to the standalone skill. Send no usage reminders. At day 15 ask whether they made a different selling decision and whether they used Quick Scan independently on another account during days 8–14. Count only evidenced outcomes, such as a dated redacted output the seller shows voluntarily. Record each as 1 or 0. Leave unresolved observations blank. Do not count a download or the second assigned account as a repeat.

Run `python3 pilots/quick_scan.py score ~/quick-scan-study`. Advance to review at 15/20 preferences, no increase in factual errors, seven first answers useful within five minutes, three changed decisions and four returning sellers. If a gate fails, identify the failure and retest before widening distribution.

## Distribution after review

Claude uses the repository folder `plugins/greenfield`. Run `claude plugin validate ./plugins/greenfield --profile directory --strict`. For a standalone upload zip just the quick-scan folder with its SKILL.md and the MIT license. For the OpenAI directory run `(cd plugins/greenfield && zip -X -r /tmp/greenfield-openai.zip plugin.json assets skills LICENSE README.md)`. This is a skills-only listing. Test a fresh installation in each host independently. Keep sales promotion, automatic handoffs and scripts outside the package. There is no plugin telemetry.
