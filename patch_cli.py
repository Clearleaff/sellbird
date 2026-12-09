with open('sellbird/cli.py', 'r') as f:
    content = f.read()

old_cli = """        print(f"  Claude calls today:   {by_provider.get('claude', summary['usage_today'])}")
        if 'codex' in by_provider:
            print(f"  Codex calls today:    {by_provider['codex']}")"""
            
new_cli = """        print(f"  Claude calls today:   {by_provider.get('claude', summary['usage_today'])}")
        if 'codex' in by_provider:
            print(f"  Codex calls today:    {by_provider['codex']}")
        if 'gemini' in by_provider:
            print(f"  Gemini calls today:   {by_provider['gemini']}")"""

if old_cli in content:
    content = content.replace(old_cli, new_cli)
else:
    print("WARNING: Could not find CLI print block")

with open('sellbird/cli.py', 'w') as f:
    f.write(content)
