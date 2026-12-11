# ESP32-Haier-PreciProbe

Independent interoperability research for Haier HAIPSJ64MC and Preci Probe ET180. ECTherm ECPIN ET180 is an unverified OEM hypothesis. No confirmed protocol or working emulator yet.

## Local research (no paid API tokens)

Install Python 3, Java and [JADX](https://github.com/skylot/jadx/releases). Obtain an APK you are authorized to analyze (ECPIN, ECPin Pro or hOn). Verify its package name, version and signing certificate separately.

```powershell
python research.py C:\APK\ecpin.apk --jadx C:\jadx\bin\jadx.bat --output work/ecpin
```

On Linux/macOS, substitute the APK path and JADX executable. Use a fresh output directory for each run. To analyze selected source excerpts using local Ollama, append `--model qwen3-coder:30b` (check the installed model with `ollama list`).

Outputs: index.json (paths and line numbers), candidates.json (private excerpts), ai-report.json (if enabled), jadx/ (private source tree). Keep these local; do not commit APKs, proprietary source, captures, or AI output containing excerpts.

## GitHub Actions

The public workflow runs synthetic scanner tests only. APK research stays local to prevent publication of third-party code. A private research runner can be configured separately if authorized. No paid API or GitHub Models quota is required.

## Safety and evidence

Document only independently established protocol facts in docs/protocol.md. Confirm with actual BLE captures and a reference thermometer. Do not integrate with heating until failure behavior, loss of signal and stale measurements have been validated safely. No unattended heating or bypassing safety controls. This repository does not contain a functional emulator.

Run tests: `python -m unittest discover -s tests`.
