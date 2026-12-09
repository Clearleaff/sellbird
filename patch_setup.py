with open('sellbird/setup.py', 'r') as f:
    content = f.read()

old_check = """        if self.brain_config.provider == "codex":
            await self._check_codex()
        else:
            await self._check_claude()"""

new_check = """        if self.brain_config.provider == "codex":
            await self._check_codex()
        elif self.brain_config.provider == "claude":
            await self._check_claude()"""

content = content.replace(old_check, new_check)

old_cli = """            ("Codex CLI (ChatGPT plan)" if self.brain_config.provider == "codex"
             else "Claude Code CLI"): (_check_codex_cli() if self.brain_config.provider == "codex"
                                      else _check_claude_cli()),"""

new_cli = """            ("Codex CLI (ChatGPT plan)" if self.brain_config.provider == "codex"
             else "Gemini API" if self.brain_config.provider == "gemini" else "Claude Code CLI"): (_check_codex_cli() if self.brain_config.provider == "codex"
                                      else True if self.brain_config.provider == "gemini" else _check_claude_cli()),"""

content = content.replace(old_cli, new_cli)

with open('sellbird/setup.py', 'w') as f:
    f.write(content)
