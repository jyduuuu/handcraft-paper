# Handcraft Paper — personal package

This is a private snapshot of the author's research harness, captured on 2026-12-20.

It bundles three peer skills:

- skills/research-handcraft/ — research questions, method judgment, manuscript argument, evidence and figure-role routing.
- skills/figure-craft/ — scientific figure design, editable source patterns, rendering and visual QA.
- skills/writing-dna-skill/ — an explicitly requested cross-text author-profile workflow.

## Intended use

Use this package as a personal, source-grounded harness. The Research Handcraft entrypoint contains a copyable startup prompt and routes work through two research routes: starting research and existing-work-first. The three skills are progressive: load only the references that can change the current decision.

This is a private package. It contains personal manuscript readers, figure snapshots and scripts, author-style records, and local provenance paths. Do not publish this ZIP or its contents publicly, and do not redistribute it without a separate privacy and licensing review. The bundled paper readers are reading aids, not final-author approval, fresh literature reviews, independent reproductions, or behavioral-evaluation evidence.

## Install a private copy

From the directory that contains this package:

    mkdir -p "$HOME/.codex/skills"
    cp -R handcraft-paper-personal-2026-12-20/skills/research-handcraft "$HOME/.codex/skills/"
    cp -R handcraft-paper-personal-2026-12-20/skills/figure-craft "$HOME/.codex/skills/"
    cp -R handcraft-paper-personal-2026-12-20/skills/writing-dna-skill "$HOME/.codex/skills/"

If your environment uses another skill root, copy the three directories there instead. Review the installed files and keep the package's source and private materials under an access-controlled location.

## Verification

SHA256SUMS.txt covers every payload file and package-manifest.json records the package version, source scope, and per-file hashes. Verify after transfer:

    cd handcraft-paper-personal-2026-12-20
    shasum -a 256 -c SHA256SUMS.txt

The package was checked for JSON validity, Markdown links, skill structure, whitespace errors, and personal-material source hashes before capture. Behavioral Eval 19 and P31 remain unverified; this package does not claim a broad behavior improvement or an independent reproduction environment.

## Figure and source caveats

The Figure Craft renderers are source patterns. Larger ICBR/RoboSoft renderers may expect their original analysis data paths. The included figures and fonts may have source-specific licensing or redistribution conditions; read skills/figure-craft/NOTICE before sharing the package with anyone else.
