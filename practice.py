"""Extract a lesson's complete C++ program or run it against the example."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def lesson(number):
    page = ROOT / 'problems' / f'{number:04}.md'
    doc = page.read_text(encoding='utf-8')
    sample, expected, code = re.findall(
        r'^```(?:text|cpp)\n(.*?)\n```', doc, re.MULTILINE | re.DOTALL
    )
    return sample, expected, code + '\n'


def normalize(text):
    return [line.rstrip() for line in text.rstrip().splitlines()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('number', type=int, help='problem ID, 1 through 1015')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--save', type=Path, metavar='FILE', help='create a new C++ file')
    mode.add_argument('--stdin', action='store_true', help='read your own test from stdin')
    parser.add_argument('--compiler', default=os.environ.get('CXX', 'g++'))
    args = parser.parse_args()
    if not 1 <= args.number <= 1015:
        parser.error('problem ID must be between 1 and 1015')
    sample, expected, code = lesson(args.number)
    if args.save:
        try:
            with args.save.open('x', encoding='utf-8') as out:
                out.write(code)
        except FileExistsError:
            parser.error(f'{args.save} already exists. Choose a new filename.')
        print('Saved', args.save)
        return
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / 'main.cpp'
        binary = source.with_suffix('.exe' if os.name == 'nt' else '.out')
        source.write_text(code, encoding='utf-8')
        try:
            subprocess.run([args.compiler, '-std=gnu++17', '-O2', str(source),
                            '-o', str(binary)], check=True)
        except FileNotFoundError:
            parser.error('GNU g++ is required. Set CXX or pass --compiler.')
        if args.stdin:
            subprocess.run([str(binary)], check=True)
            return
        result = subprocess.run([str(binary)], text=True, input=sample + '\n',
                                stdout=subprocess.PIPE, timeout=15, check=True)
        print(result.stdout.rstrip())
        if normalize(result.stdout) != normalize(expected):
            raise SystemExit(f'Output differs from the example. Expected:\n{expected}')
        print(f'Problem {args.number} matched the sample.')


if __name__ == '__main__':
    main()
