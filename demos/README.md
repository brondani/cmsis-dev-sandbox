# CMSIS-Dev demo series

Start with **01 Overview**. The sandbox branch contains a tiny Python fixture and a workspace-specific Action. The scenarios in this directory use the installed CMSIS-Dev VSIX in Microsoft VS Code.

| Demo | What to look for |
| --- | --- |
| 01 Overview | Actions grouped by task, saved Runs, workflow definitions and Chat Diagnostics |
| 02 Development and reviews | Start Work, Review Changes, Commit Changes, Create PR, Review PR and Review Commit |
| 03 Investigation and maintenance | Explain Issue, Explain CI Failure and Auto Rebase |
| 04 Workflow authoring | Installed defaults and the sandbox-only YAML Action |
| 05 Demo creation | A Git comparison, an editable storyboard, and the separate render follow-up |
| 06 Saved demo run | The real storyboard and its Render Demo Video follow-up |
| 07 Transcription | Where to launch the transcription workflow |
| 08 Investigate a sandbox failure | Real Explain CI Failure, Review PR, Explain Issue, and Plan Next Steps outputs |

For the GitHub-backed episodes, use the open sandbox issues and draft PRs. The sandbox smoke check provides a small reproducible CI target. Keep recordings in the local demo artifact directory.

## Reproduce the UI recordings

Build the base renderer at demo-creator revision `7e4aab3`, then run the navigation overlay from this checkout. The overlay allows VS Code commands that open the CMSIS-Dev sidebar and its views. The VSIX under test still supplies the views and workflow content. Use the Linux x64 VS Code archive for the same editor version used by the VSIX.

```powershell
python demos/prepare-recorder.py ../demo-creator ../cmsis-dev-demo-recorder
docker build --platform linux/amd64 -t localhost/cmsis-dev-demo-recorder:2 -f ../cmsis-dev-demo-recorder/Containerfile ../cmsis-dev-demo-recorder
python ../cmsis-dev-demo-recorder/demo record --source ../cmsis-dev/cmsis-dev-0.2.0.vsix --workspace fixture --script demos/01-overview.json --out ../cmsis-dev-demos/01-overview.webm --vscode ../cmsis-dev-demos/VSCode-linux-x64-1.148.0.tar.gz
```

The GitHub investigation uses issue [#3](https://github.com/brondani/cmsis-dev-sandbox/issues/3), draft PR [#4](https://github.com/brondani/cmsis-dev-sandbox/pull/4), and the deliberate [sandbox CI failure](https://github.com/brondani/cmsis-dev-sandbox/actions/runs/47381934023).

To reproduce the source walkthrough, fetch the PR branch, then run `demo render --script demos/05-storyboard-follow-up.json --out walkthrough.webm` from the sandbox repository. The reviewed storyboard records the base and head revisions.
