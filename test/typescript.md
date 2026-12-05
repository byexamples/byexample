# TypeScript runner regressions

Javascript and TypeScript prompts must not overlap.

```javascript
> var answer = "javascript"
> answer
'javascript'
```

```typescript
ts> const answer: number = 42
undefined

ts> answer
42
```

A compiler error must not execute the snippet, and the session must remain
usable afterwards.

```typescript
ts> console.log("must not execute"); const invalid: number = "wrong"
<...>error TS2322: Type 'string' is not assignable to type 'number'.

ts> answer
42
```

Output mismatches and unexpected compiler errors must make the CLI fail.

```python
>>> import os, subprocess, sys, tempfile
>>> from pathlib import Path
>>> def check_typescript(source, **env):
...     with tempfile.TemporaryDirectory() as directory:
...         path = Path(directory) / 'example.md'
...         _ = path.write_text('```typescript\n' + source + '```\n')
...         return subprocess.run(
...             [sys.executable, 'test/r.py', '-l', 'typescript',
...              '--pretty', 'none', '--timeout', '10', str(path)],
...             env=dict(os.environ, **env), capture_output=True, text=True,
...             timeout=30)

>>> result = check_typescript('ts> 2 + 2\n5\n')
>>> result.returncode
1
>>> 'Expected:' in result.stdout and 'Got:' in result.stdout
True

>>> result = check_typescript('ts> const x: number = "wrong"\nundefined\n')
>>> result.returncode
1
>>> 'TS2322' in result.stdout
True

The runner must still type check when the caller uses transpile-only elsewhere.

>>> result = check_typescript('ts> const x: number = "wrong"\nundefined\n',
...                           TS_NODE_TRANSPILE_ONLY='true')
>>> result.returncode
1
>>> 'TS2322' in result.stdout
True
```

The pipe-based process helper must distinguish a live process from a failed
one, terminate a running interpreter, and close its pipes.

```python
>>> import pexpect
>>> from byexample.runner import PopenSpawnExt
>>> def spawn_python(code):
...     return PopenSpawnExt([sys.executable, '-c', code],
...                          encoding='utf-8', echo=False, dimensions=(24, 80))

>>> child = spawn_python('import time; print("ready", flush=True); time.sleep(60)')
>>> try:
...     _ = child.expect_exact('ready', timeout=5)
...     print(child.isalive())
... finally:
...     child.close()
True
>>> child.proc.poll() is not None
True
>>> child.proc.stdin.closed and child.proc.stdout.closed
True

>>> child = spawn_python('raise SystemExit(7)')
>>> try:
...     _ = child.expect(pexpect.EOF, timeout=5)
...     _ = child.proc.wait(timeout=5)
...     print(child.isalive())
... finally:
...     child.close()
False
```
