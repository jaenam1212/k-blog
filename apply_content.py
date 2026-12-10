#!/usr/bin/env python3
"""Merge editorial sections + FAQ into existing Supabase post rows.

Usage: python3 apply_content.py content_batchN.json [--dry-run]

The post row's `data` jsonb is replaced as a whole, so this reads the current
value, merges only i18n.<lang>.sections / i18n.<lang>.faq, and writes it back.
Everything else (images, exampleItems, prices, translations) is preserved.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
import urllib.error

ENV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env.local')


def env(name):
    for line in open(ENV_PATH, encoding='utf-8'):
        if line.startswith(name + '='):
            return line.split('=', 1)[1].strip()
    raise SystemExit(f'{name} missing in .env.local')


SUPABASE_URL = os.environ.get('NEXT_PUBLIC_SUPABASE_URL') or env('NEXT_PUBLIC_SUPABASE_URL')
SERVICE_KEY = os.environ.get('SUPABASE_SERVICE_ROLE_KEY') or env('SUPABASE_SERVICE_ROLE_KEY')
HEADERS = {
    'apikey': SERVICE_KEY,
    'Authorization': f'Bearer {SERVICE_KEY}',
    'Content-Type': 'application/json',
}


def request(url, method='GET', payload=None, prefer=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = dict(HEADERS)
    if prefer:
        headers['Prefer'] = prefer
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    body = urllib.request.urlopen(req).read()
    return json.loads(body) if body else None


def clean_sections(items):
    out = []
    for item in items or []:
        heading = (item.get('heading') or '').strip()
        body = (item.get('body') or '').strip()
        if heading and body:
            out.append({'heading': heading, 'body': body})
    return out


def clean_faq(items):
    out = []
    for item in items or []:
        q = (item.get('q') or '').strip()
        a = (item.get('a') or '').strip()
        if q and a:
            out.append({'q': q, 'a': a})
    return out


def main():
    path = sys.argv[1]
    dry = '--dry-run' in sys.argv
    batch = json.load(open(path, encoding='utf-8'))
    for slug, per_lang in batch.items():
        rows = request(
            f"{SUPABASE_URL}/rest/v1/posts?select=id,slug,data&slug=eq.{urllib.parse.quote(slug)}"
        )
        if not rows:
            print(f'!! no row for {slug}')
            continue
        row = rows[0]
        data = row['data']
        for lang, payload in per_lang.items():
            content = data.get('i18n', {}).get(lang)
            if content is None:
                print(f'!! {slug}: no i18n.{lang}, skipped')
                continue
            sections = clean_sections(payload.get('sections'))
            faq = clean_faq(payload.get('faq'))
            if sections:
                content['sections'] = sections
            if faq:
                content['faq'] = faq
        size = len(json.dumps(data, ensure_ascii=False))
        print(f'{slug}: {size} bytes' + (' (dry run)' if dry else ''))
        if dry:
            continue
        request(
            f"{SUPABASE_URL}/rest/v1/posts?id=eq.{row['id']}",
            method='PATCH',
            payload={'data': data},
            prefer='return=minimal',
        )
    print('done')


if __name__ == '__main__':
    main()
