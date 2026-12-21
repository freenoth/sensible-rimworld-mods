# Steam Workshop release checklist

Release one package at a time. The publication workflow has not yet been tested on this machine.

## Before upload

- Confirm the package's applicable license, asset rights and attribution records, author name, stable package ID and supported game versions.
- Run offline checks and the full local test plan against a clean copy of the release candidate.
- Prepare About/Preview.png, gameplay screenshots, credits and a short changelog.
- Draft the listing in `mods/<slug>/WORKSHOP.md`. Explain the player-facing purpose, content, research, costs, dependencies, known issues and tested save behavior in English and any supported translations.
- Review the staged package file list. Exclude development files, local paths and logs.
- Ensure each bundled asset is original or authorized for redistribution, and that required credits are present in the package listing or credits file.

## First publication

1. Obtain explicit approval for upload and visibility. Confirm Steam is running under the intended account.
2. Verify the current upload controls in RimWorld's Mods screen. Select the tested local package and review the listing before submitting.
3. Record the item URL and preserve the generated About/PublishedFileId.txt for this package. Check it into Git after confirming ownership.
4. Disable the local copy, subscribe and repeat the smoke test. Record the result and tag the verified commit, for example aramid/v0.1.0.

## Updates

Match the existing item ID before uploading. Record compatibility changes and keep the last verified package available for rollback. If the ID is missing or unexpected, stop and verify the listing.
