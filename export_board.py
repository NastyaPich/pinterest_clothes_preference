"""Optional local export of the public Clothes board."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

URL = 'https://www.pinterest.com/anastasiapichulina/clothes/'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['rss', 'json'])
    parser.add_argument('--images', action='store_true', help='Cache images in JSON mode')
    args = parser.parse_args()
    root = Path('exports')
    root.mkdir(exist_ok=True)
    out = Path(tempfile.mkdtemp(dir=root, prefix=args.mode + '-'))
    if args.mode == 'rss':
        import pingrabber
        pingrabber.download(URL, output_dir=str(out))
        count = sum(f.is_file() and f.stat().st_size > 0 for f in out.rglob('*'))
    else:
        cmd = ['pinterest-export', URL, '-o', str(out)]
        if args.images:
            cmd.append('--cache-images')
        subprocess.run(cmd, check=True)
        count = len(json.loads((out / 'board.json').read_text(encoding='utf8'))['pins'])
    if not count:
        raise SystemExit('Пустая выгрузка. Проверьте доступ к доске.')
    print(f'{out}: {count} файлов или записей')


if __name__ == '__main__':
    main()
