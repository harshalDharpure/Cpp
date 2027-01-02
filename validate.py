"""Check the index and run all examples. Requires a trusted checkout and GNU g++."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import random
import re
import subprocess
from tempfile import TemporaryDirectory

from practice import ROOT, lesson, normalize

COUNT = 1015
BATCH = 40


def check_index():
    index = (ROOT / 'Categorised_Problem_Names.md').read_text(encoding='utf-8')
    ids = re.findall(r'\]\(problems/(\d{4})\.md\)', index)
    if ids != [f'{i:04}' for i in range(1, COUNT + 1)]:
        raise ValueError('Index must link each problem once in order')
    for path in [*ROOT.glob('*.md'), *ROOT.glob('problems/*.md')]:
        contents = path.read_text(encoding='utf-8')
        prose = re.sub(r'```.*?```', '', contents, flags=re.S)
        for target in re.findall(r'\]\(([^)]+)\)', prose):
            if target.startswith('https://'):
                continue
            name, _, anchor = target.partition('#')
            dest = path.parent / name if name else path
            if not dest.is_file():
                raise ValueError(f'{path.name} missing link {target}')
            if anchor and not re.search(r'^#+ ' + re.escape(anchor.replace('-', ' ')) + '$',
                                        index, flags=re.M | re.I):
                raise ValueError(f'{path.name} missing section {anchor}')


def array_tests(number):
    """Forty small inputs with direct, independently computed answers."""
    if number not in {85, 100, 166, 192, 208, 211, 212}:
        return
    rng = random.Random(1015)
    for _ in range(40):
        n = rng.randint(1, 14)
        a = [rng.randint(-9, 9) for _ in range(n)]
        k = rng.randint(-9, 9)
        sums = [sum(a[l:r]) for l in range(n) for r in range(l + 1, n + 1)]
        if number in {85, 166}:
            answer = sum(a[i] > a[j] for i in range(n) for j in range(i + 1, n))
        elif number == 192:
            answer = sums.count(k)
        elif number == 208:
            answer = max(j - i for i in range(n) for j in range(i, n) if a[i] <= a[j])
        elif number == 211:
            answer = max(sum((a + a)[i:i + h]) for i in range(n) for h in range(1, n + 1))
        else:
            answer = max(sums)
        values = [n, *a] + ([k] if number == 192 else [])
        yield ' '.join(map(str, values)), str(answer)


def verify(start):
    entries = {}
    program = ['#include <bits/stdc++.h>']
    calls = []
    for i in range(start, min(start + BATCH, COUNT + 1)):
        sample, expected, code = lesson(i)
        if not (code.startswith('#include <bits/stdc++.h>\nusing namespace std;')
                and 'int main()' in code and code.endswith('return 0;\n}\n')):
            raise ValueError(f'Unexpected template in {i}')
        entries[i] = [(sample, expected), *array_tests(i)]
        # Separate namespaces let us share the expensive standard headers.
        program.extend([f'namespace p{i} {{', code.split('\n', 1)[1], '}'])
        calls.append(f'case {i}: return p{i}::main();')
    program.extend(['int main(int argc, char** argv) {switch(std::atoi(argv[1])) {',
                    *calls, '}}'])
    with TemporaryDirectory() as directory:
        source = Path(directory) / 'batch.cpp'
        binary = source.with_suffix('.exe' if os.name == 'nt' else '.out')
        source.write_text('\n'.join(program), encoding='utf-8')
        subprocess.run([os.environ.get('CXX', 'g++'), '-std=gnu++17',
                        '-D_GLIBCXX_ASSERTIONS', str(source), '-o', str(binary)], check=True)
        for i, tests in entries.items():
            for data, expected in tests:
                result = subprocess.check_output([str(binary), str(i)], input=data + '\n',
                                                 text=True, timeout=20)
                if normalize(result) != normalize(expected):
                    raise ValueError(f'Problem {i}, input {data!r}, expected {expected!r}, got {result!r}')
    return sum(map(len, entries.values()))


if __name__ == '__main__':
    check_index()
    with ThreadPoolExecutor(max_workers=3) as pool:
        total = sum(pool.map(verify, range(1, COUNT + 1, BATCH)))
    print(f'{COUNT} problems passed {total} checks.')
