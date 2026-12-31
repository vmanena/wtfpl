"""Generate a static FTP-ready site from the HTML template and Markdown content."""
import html
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / 'content'
DIST = ROOT / 'dist'


def render_markdown(path):
    return subprocess.run(
        ['pandoc', '--from=commonmark-raw_html', '--to=html5', '--wrap=none', str(path)],
        check=True, capture_output=True, text=True, encoding='utf-8',
    ).stdout.strip()


def main():
    sources = [ROOT / 'index.html', *CONTENT.rglob('*'), ROOT / 'img', *(ROOT / 'img').rglob('*')]
    if CONTENT.is_symlink() or any(p.is_symlink() for p in sources):
        raise RuntimeError('Symlinks are not allowed in website sources.')
    source = (ROOT / 'index.html').read_text(encoding='utf-8')
    license_text = (CONTENT / 'WTFPL-2.0.txt').read_text(encoding='utf-8')
    fragments = {
        'LICENSE': html.escape(license_text, quote=False),
        'POUZITI': render_markdown(CONTENT / 'pouziti.md'),
        'FAQ': render_markdown(CONTENT / 'faq.md'),
        'PROJEKTY': render_markdown(CONTENT / 'projekty.md'),
    }
    for key, fragment in fragments.items():
        marker = f'<!-- CONTENT:{key} -->'
        if source.count(marker) != 1:
            raise RuntimeError(f'Expected exactly one placeholder: {marker}')
        source = source.replace(marker, fragment)
    if '<!-- CONTENT:' in source:
        raise RuntimeError('Unresolved content placeholder.')
    if DIST.is_symlink():
        raise RuntimeError('Output directory must not be a symlink.')
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / 'img', DIST / 'img')
    (DIST / 'index.html').write_text(source, encoding='utf-8')
    (DIST / 'license.txt').write_text(license_text, encoding='utf-8')
    print(f'Static site built: {DIST.relative_to(ROOT)}/')


if __name__ == '__main__':
    main()
