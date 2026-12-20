# Local testing

Use a disposable colony and preserve your usual mod list. Test a clean package copy to catch missing files.

After A02, with RimWorld closed, run the following Bash commands from the repository root. The destination must be unused.

```bash
game="$HOME/.local/share/Steam/steamapps/common/RimWorld"
src="$PWD/mods/aramid/package"
dest="$game/Mods/SensibleRimWorld-Aramid"
test -f "$src/About/About.xml" && mkdir "$dest" && cp -R "$src/." "$dest/"
```

If the folder exists, inspect it and move the previous test copy aside outside Mods before repeating. Disable any Workshop copy of the same mod.

1. Activate Core and the local package only. Restart and inspect the startup log for new errors. This verifies the package works without Combat Extended.
2. Start a test colony. Use developer mode for setup, then use ordinary pawn jobs for the actual test.
3. Run each acceptance case in the [Aramid brief](../mods/aramid/README.md). Check the log again after reload.
4. Restore the previous mod list before opening regular saves.

For a compatibility target such as Combat Extended, repeat the relevant acceptance cases with the exact supported CE version enabled. Record the full mod list and versions. Confirm that Aramid appears as an allowed material in the intended composite armor bills and that the resulting apparel receives the intended CE material stats. Do not infer compatibility from a successful load alone.

## Test record

Append a dated section to the mod brief for the first run. Include commit, game build, OS, enabled packages in order, case, expected result, observed result, pass/fail and unresolved errors. Mark skipped cases explicitly. Summarize errors without committing raw logs.
