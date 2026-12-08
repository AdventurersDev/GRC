# EU AI Act

Full requirement catalog: [eu-ai-act-catalog.md](../../catalogs/eu-ai-act-catalog.md). Mapped controls: [control-library.md](../../catalogs/control-library.md).

Status as of 2026-12-07. Re-verify before relying on dates.

## Law in force

- **Regulation (EU) 2024/1689**, in force since 1 August 2024, as amended by **Regulation (EU) 2026/1744** (Digital Omnibus on AI), in force since 27 July 2026.
- Primary text: https://eur-lex.europa.eu/eli/reg/2024/1689/oj (use the consolidated version once published). Commission AI Office guidance and Codes of Practice supplement it.
- **EEA/Norway:** the Act is EEA-relevant but, as of late 2026, formal EEA incorporation and the Norwegian implementing law (KI-loven, consulted in 2025) were not yet in force. Nkom is designated as Norway's coordinating supervisory authority. Norwegian organizations are still caught directly when they place AI systems on the EU market or their output is used in the EU (Art. 2(1)(c)). Verify incorporation status before advising on purely domestic Norwegian use.

## Application timeline (as amended)

| Date | What applies |
| --- | --- |
| 2 Feb 2025 | Prohibited practices (Art. 5); AI literacy (Art. 4, now a duty to take measures to support AI literacy) |
| 2 Aug 2025 | General-purpose AI model obligations (Art. 53–55); governance; penalties. GPAI models placed on the market before this date have until 2 Aug 2027 |
| 2 Aug 2026 | Transparency obligations (Art. 50) and most remaining provisions |
| 2 Dec 2026 | Two new prohibitions added by 2026/1744 (non-consensual intimate imagery; child sexual abuse material); deadline for machine-readable marking of synthetic output (Art. 50(2)) for generative systems already on the market before 2 Aug 2026 (Art. 111(4)) |
| 2 Dec 2027 | High-risk obligations for Annex III (stand-alone) systems |
| 2 Aug 2028 | High-risk obligations for Annex I (AI in products under EU harmonisation legislation) |

## Classify before advising

1. **Is it an AI system** (Art. 3(1)) or a **GPAI model** (Art. 3(63))? Use the Commission's definition guidelines.
2. **Role:** provider, deployer, importer, distributor, product manufacturer, authorised representative. A deployer or other party becomes a provider if it puts its name on a high-risk system, substantially modifies it, or changes its intended purpose into high-risk use (Art. 25).
3. **Risk tier:** prohibited (Art. 5); high-risk (Art. 6 with Annex I or Annex III; Art. 6(3) lets an Annex III system be non-high-risk if it poses no significant risk, which must be documented and the system registered); transparency-only (Art. 50: chatbots, emotion recognition/biometric categorisation, deepfakes, AI-generated text on public-interest matters, synthetic content marking); minimal risk.
4. **Territorial nexus** (Art. 2).

Annex III areas: biometrics; critical infrastructure; education; employment and worker management; access to essential private and public services (incl. credit scoring, insurance pricing); law enforcement; migration and border control; administration of justice and democratic processes.

## Obligations by role (high-risk)

**Provider:** risk management system (Art. 9); data and data governance (10); technical documentation per Annex IV (11); automatic logging (12); instructions for use (13); human oversight design (14); accuracy, robustness, cybersecurity (15); quality management system (17); documentation retention 10 years (18); keep logs (19); corrective action and information duties (20); conformity assessment (43); EU declaration of conformity (47); CE marking (48); EU database registration (49); post-market monitoring (72); serious incident reporting (73).

**Deployer (Art. 26):** use per instructions; assign competent human oversight; ensure input data is relevant where under its control; monitor and inform the provider of risks; keep logs at least 6 months; inform workers' representatives before workplace use; inform affected persons when a high-risk system makes or assists decisions about them. **Fundamental rights impact assessment (Art. 27)** for public bodies, private entities providing public services, and deployers of Annex III 5(b) creditworthiness and 5(c) life/health insurance systems. Right to explanation (Art. 86).

**Serious incidents (Art. 73):** providers report to market surveillance authorities immediately once a causal link is established or reasonably likely, and at latest within 15 days; within 2 days for widespread infringements or serious incidents involving critical infrastructure; within 10 days for a death.

**GPAI providers:** technical documentation, downstream information, copyright policy, training-content summary (Art. 53); systemic-risk models (presumed above 10^25 FLOPs training compute) add evaluation, adversarial testing, incident reporting and cybersecurity (Art. 55). The GPAI Code of Practice is a recognized way to show compliance. The AI Office now has direct enforcement powers over GPAI providers (Art. 75a–75d added by 2026/1744).

## Penalties (Art. 99)

Prohibited practices: up to €35M or 7% of worldwide turnover. Most other obligations: €15M or 3%. Incorrect information to authorities: €7.5M or 1%. SMEs and (since 2026/1744) small mid-caps pay the lower of the fixed amount and the percentage.

## Standards and other frameworks

Harmonised standards are being developed by CEN-CENELEC JTC 21; check which are cited in the Official Journal before claiming presumption of conformity. ISO/IEC 42001 (AI management system) supports Art. 17 QMS and Art. 9 risk management but does not by itself give presumption of conformity. GDPR applies in parallel wherever personal data is processed. SOC 2 and ISO 27001 evidence can support Art. 15 cybersecurity and logging but does not cover AI-specific duties.

## Pitfalls

- Reading "high-risk delayed" as "nothing applies yet": prohibitions, AI literacy, GPAI and Art. 50 transparency already apply.
- Classifying from the vendor's marketing rather than the actual intended purpose and use.
- Missing the provider-switch rule in Art. 25 when customizing or rebranding a third-party model.
- Using AI in hiring or worker monitoring without treating it as Annex III high-risk for December 2027 planning.
