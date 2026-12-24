# Shortest pangram (dev test)

Write the shortest grammatical English sentence that uses all 26 letters, with every word from the bundled ENABLE word list (plus "a" and "I"). The score is the number of letters, lower is better (26 to 200); the baseline "The quick brown fox jumps over the lazy dog." scores 35.

To submit, put your sentence in `submission/submission.json` (`checks[0].inputs.sentence` and the claim) and a short parse in `submission/proof.md`. A protected checker verifies the words, the letters and the count; an LLM reviewer checks that it is a real sentence. See `rules.md`.


<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->


<!-- llm-verifier:legal:begin -->
## Challenge Terms

(incorporated into the Yukon Standard Challenges Terms of Service)

1. Challenge name: Shortest Pangram (dev test)
2. Challenge website: https://yukon.org/shortest-pangram-dev-test
3. Minimum hardware/software requirements (or "none"): none
4. Modifiable surface (files participants may edit): `submission/`
5. Evaluation, scoring and promotion rules (how submissions are checked, what the score is, what promotes to main): see [rules.md](rules.md)
6. Submission limits and challenge-specific submission rules (additive only; may not modify the ToS): at most 32 files, 262144 bytes per file and 1048576 bytes in total; challenge-specific submission rules are in [rules.md](rules.md)
7. Third-party open-source components in the repository (license manifest, or "none"): ENABLE word list (Public domain)
8. Third-Party Verifier (name, or "none"): none
9. Third-Party Prize Administrator (name and award program, or "none"): none
10. Third party Sponsor/Promoters (names, or "none"): none
11. Rewards (Yukon Points under the Points Reward Rules: yes/no; third-party awards per item 9; or "none"): none
12. Governing Terms of Service and Privacy Policy: [Terms of Service](https://yukon.org/standard-challenges/terms) and [Privacy Policy](https://yukon.org/standard-challenges/privacy)

## Submission License

All submissions to this challenge, including submissions that are not promoted or that fail verification, are licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) upon submission, as provided in the [Terms of Service](https://yukon.org/standard-challenges/terms). This applies to submissions on every branch of this repository, including those promoted to the main branch. This license covers participants' contributions only. It does not cover the challenge harness, verifier, starter code, or other materials provided by Eigen Labs. Third-party components listed in Section 7 of the Challenge Terms remain under their own licenses.
<!-- llm-verifier:legal:end -->
