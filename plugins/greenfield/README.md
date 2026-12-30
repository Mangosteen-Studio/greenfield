# Greenfield Quick Scan

Decide whether one sales account deserves time this week. Give the assistant the target company and a sentence about what you sell.

> Should I pursue Costco this week? I sell cold-chain monitoring for distribution centers.

Expect a recommendation, dated evidence where available, a counterargument and a next step. Try a second account in the same conversation to reuse your offer.

## Access and limits

This plugin runs as a Markdown skill. It has no account, backend, telemetry or background monitoring. The host assistant processes the conversation and may use its own search tools. Follow your employer's data policy. Use public information and check original sources before contacting anyone. If the host cannot browse, provide a dated public excerpt.

## Installation

Once published, run `/plugin install greenfield-quick-scan --marketplace Mangosteen-Studio/greenfield` in Claude Code or upload the standalone quick-scan skill in an assistant that supports skill uploads. For local testing from this repository run `claude --plugin-dir ./plugins/greenfield` and invoke `/greenfield-quick-scan:quick-scan`.

Support and feedback are available through [GitHub issues](https://github.com/Mangosteen-Studio/greenfield/issues). Published by Mangosteen Studio under the MIT license.
