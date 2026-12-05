# TypeScript

Run TypeScript examples with:

```shell
$ byexample -l typescript your-file-here       # byexample: +skip
```

Install Node.js, [ts-node](https://typestrong.org/ts-node/) and TypeScript
first. The `ts-node` executable must be on `PATH`, for example:

```shell
$ npm install --global ts-node typescript     # byexample: +skip
```

> **Stability**: `experimental` - non backward compatibility changes are
> possible or even removal between versions (even patch versions).

## Find interactive examples

Use `ts> ` for the first line and `... ` for continuation lines. These are
documentation prompts, chosen to distinguish TypeScript from Javascript
examples when both languages are enabled.
Examples can also appear inside `/* ... */` comments in `.ts` files.

```typescript
ts> function greet(name: string): string {
...   return "Hello, " + name + "!";
... }
undefined

ts> greet("Ada")
'Hello, Ada!'
```

Declarations and their types persist between examples in the same file.
As with the ordinary `ts-node` REPL, declarations and `console.log` also
produce `undefined`; include it in the expected output.

```typescript
ts> interface User {
...   name: string;
... }
undefined

ts> const user: User = { name: "Ada" }
undefined

ts> console.log(user.name)
Ada
undefined
```

Options use the same comment syntax as Javascript:

```typescript
ts> console.log("hello   world") // byexample: +norm-ws
hello world
undefined
```

## Type checking

The runner enables type checking, not just removal of type annotations.
Compiler diagnostics are part of the output and can themselves be tested.
Their line numbers depend on preceding examples:

```typescript
ts> const count: number = "not a number"
<...>error TS2322: Type 'string' is not assignable to type 'number'.
```

A compiler error where successful output was expected fails the example.

## Configuration and limitations

The default command is `ts-node --interactive --skip-project --typeCheck
--compiler-options '{"module":"CommonJS"}' --noExperimentalReplAwait`.
It ignores the local `tsconfig.json` and uses CommonJS so unrelated project
settings do not change the default REPL behavior. For project-specific
compiler settings or a different executable path, override the command using
[`-x-shebang`](/{{ site.uprefix }}/advanced/shebang).

The REPL runs through pipes to avoid terminal echo and does not save command
history. Interactive mode is not available. Top-level `await`, ESM-only
imports and JSX/TSX are outside this runner's default configuration.
After a timeout the execution is aborted, as with the Javascript runner.
