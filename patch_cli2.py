with open('sellbird/cli.py', 'r') as f:
    content = f.read()

old_cli = """        by_provider = summary.get("usage_today_by_provider", {})
        print(f"  Claude calls today:   {by_provider.get('claude', summary['usage_today'])}")
        print(f"  Codex calls today:    {by_provider.get('codex', 0)}")"""

new_cli = """        by_provider = summary.get("usage_today_by_provider", {})
        print(f"  Claude calls today:   {by_provider.get('claude', summary['usage_today'])}")
        print(f"  Codex calls today:    {by_provider.get('codex', 0)}")
        print(f"  Gemini calls today:   {by_provider.get('gemini', 0)}")"""

if old_cli in content:
    content = content.replace(old_cli, new_cli)
else:
    print("WARNING: Could not find CLI print block")

with open('sellbird/cli.py', 'w') as f:
    f.write(content)
