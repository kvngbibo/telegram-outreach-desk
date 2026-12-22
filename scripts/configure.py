#!/usr/bin/env python3
"""Fills your own settings into the three workflow files and writes ready-to-import copies to ./configured/.

Usage:   python3 scripts/configure.py config.json
Nothing is sent anywhere. The script only reads workflows/*.json and your config file.
If any setting is missing or still says YOUR_..., it stops and tells you which one.
"""
import json, re, sys, pathlib
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = {
    'telegram_chat_id': ('__TELEGRAM_CHAT_ID__', r'^\d{5,15}$', 'digits only, your own Telegram user id (see docs/SETUP.md step 2)'),
    'sender_name': ('__SENDER_NAME__', r'^[^\n]{2,60}$', 'the name that signs your messages'),
    'company_name': ('__COMPANY_NAME__', r'^[^\n]{2,80}$', 'your business name'),
    'website_url': ('__WEBSITE_URL__', r'^https://[^\s/]+\.[^\s/]+(/\S*)?$', 'your website, starting with https://'),
    'one_line_pitch': ('__ONE_LINE_PITCH__', r'^[^\n]{20,300}[.!?]$', 'one sentence about what you do, ending with a full stop'),
    'outreach_gmail': ('__OUTREACH_GMAIL__', r'^[A-Za-z0-9._%+-]+@gmail\.com$', 'the Gmail address you send outreach from'),
    'n8n_base_url': ('__N8N_BASE_URL__', r'^https://[^\s/]+\.[^\s/]+$', 'your n8n address, https://... with no slash at the end'),
    'next_card_path': ('__NEXT_CARD_PATH__', r'^[a-z0-9-]{16,60}$', 'a long random text of your own (lowercase letters, digits, dashes), min 16 characters'),
    'timezone': ('__TIMEZONE__', None, 'for example Africa/Lagos'),
}
TABLES = {
    'leads': '__TABLE_ID_LEADS__',
    'cards': '__TABLE_ID_CARDS__',
    'do_not_contact': '__TABLE_ID_DNC__',
    'my_picks': '__TABLE_ID_PICKS__',
}

def fail(msg):
    print('STOP: ' + msg)
    sys.exit(1)

def js_safe(v):
    # a value that lands inside a '...' string of JavaScript code
    return v.replace('\\', '\\\\').replace("'", "\\'")

def fill(node, values, key=''):
    """Walk the parsed workflow. Plain settings (a name, an id, an address) are written as they are.
    Only text inside code (jsCode, or an expression that starts with =) gets JavaScript escaping."""
    if isinstance(node, dict):
        return {k: fill(v, values, k) for k, v in node.items()}
    if isinstance(node, list):
        return [fill(v, values, key) for v in node]
    if isinstance(node, str):
        in_code = key == 'jsCode' or node.startswith('=')
        for token, v in values.items():
            node = node.replace(token, js_safe(v) if in_code else v)
        return node
    return node

def main():
    if len(sys.argv) != 2:
        fail('usage: python3 scripts/configure.py config.json')
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
    values = {}
    for key, (token, rx, hint) in REQUIRED.items():
        v = str(cfg.get(key, '')).strip()
        if not v or 'YOUR_' in v or v.startswith('REPLACE'):
            fail(f'"{key}" is not filled in ({hint}).')
        if key == 'n8n_base_url':
            v = v.rstrip('/')
        if rx and not re.match(rx, v):
            fail(f'"{key}" does not look right ({hint}).')
        if key == 'timezone':
            try:
                ZoneInfo(v)
            except Exception:
                fail(f'"timezone" {v!r} is not a real time zone name (example: Africa/Lagos).')
        values[token] = v
    ids = cfg.get('table_ids', {})
    for key, token in TABLES.items():
        v = str(ids.get(key, '')).strip()
        if not re.match(r'^[A-Za-z0-9]{8,40}$', v):
            fail(f'table_ids.{key} is missing or not a table id (open the table in n8n, the id is in the address bar).')
        values[token] = v
    out = ROOT / 'configured'
    out.mkdir(exist_ok=True)
    for src in sorted((ROOT / 'workflows').glob('*.json')):
        text = json.dumps(fill(json.loads(src.read_text(encoding='utf-8')), values), indent=2, ensure_ascii=False)
        left = sorted(set(re.findall(r'__[A-Z0-9_]{3,}__', text)))
        if left:
            fail(f'{src.name} still has unfilled settings: {left}')
        json.loads(text)  # must still be valid JSON
        (out / src.name).write_text(text, encoding='utf-8')
        print('wrote', (out / src.name).relative_to(ROOT))
    print('\nDone. Import the files in ./configured/ into n8n (docs/SETUP.md step 6). Do not commit ./configured/ or config.json.')

main()
