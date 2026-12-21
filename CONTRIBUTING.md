# Contribution Guide

Thanks for your interest in contributing to `saddu-auto-reels`!

## How to Contribute

1. **Fork the repository** and create a feature or fix branch from `main`.
2. **Install dependencies locally**:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
3. **Keep changes focused**:
   - Never commit API keys, `.env` files, Meta tokens, or FTP credentials.
   - Avoid committing rendered media artifacts (`*.mp4`, `*.mp3`, `*.wav`) or `__pycache__/`.
4. **Test with dry run**:
   - Run the GitHub Actions workflow with `dry_run: true` to confirm rendering works without publishing live posts.
5. **Open a Pull Request** describing what changed, why, and how you tested it.

## Reporting Issues

Open a GitHub Issue with steps to reproduce, workflow logs (with secrets redacted), and expected vs. actual behavior.
