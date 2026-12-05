r"""
TypeScript examples use distinct prompts so they can coexist with Javascript.

  ts> const answer: number = 42
  undefined

  ts> answer + 1
  43

  ts> function twice(value: number): number {
  ...   return value * 2;
  ... }
  undefined

  ts> twice(answer)
  84

  ts> interface Person {
  ...   name: string;
  ... }
  undefined

  ts> const person: Person = { name: "Ada" }
  undefined

  ts> console.log(person.name)
  Ada
  undefined

  ts> const invalid: number = "wrong"
  <...>error TS2322: Type 'string' is not assignable to type 'number'.

  ts> answer
  42

  ts> console.log("hello   world") // byexample: +norm-ws
  hello world
  undefined
"""

import os
import byexample.regex as re
from byexample.common import constant
from byexample.modules import javascript
from byexample.runner import ExampleRunner, PexpectMixin

stability = 'experimental'


class TypescriptPromptFinder(javascript.JavascriptPromptFinder):
    target = 'typescript-prompt'

    @constant
    def example_regex(self):
        return re.compile(
            r'''
            (?P<snippet>
                (?:^(?P<indent> [ ]*) ts>[ ] .*)
                (?:\n           [ ]* \.\.\.[ ] .*)*)
            \n?
            (?P<expected> (?:(?![ ]*$)
                            (?![ ]*ts>)
                            .+$\n?
                          )*)
            ''', re.MULTILINE | re.VERBOSE
        )

    def get_language_of(self, *args, **kargs):
        return 'typescript'

    def _remove_prompts(self, snippet):
        return '\n'.join(line[4:] for line in snippet.split('\n'))


class TypescriptParser(javascript.JavascriptParser):
    language = 'typescript'


class TypescriptInterpreter(javascript.JavascriptInterpreter):
    language = 'typescript'

    def __init__(self, **kargs):
        ExampleRunner.__init__(self, **kargs)
        PexpectMixin.__init__(
            self, PS1_re=r'(?m)^> ', any_PS_re=r'(?m)^(?:> |\.\.\. )'
        )

    def _run_impl(self, example, options):
        # A final empty input can re-evaluate the preceding ts-node expression.
        return self._exec_and_wait(
            example.source.rstrip('\n'), options, from_example=example
        )

    def get_default_cmd(self, *args, **kargs):
        return "%e %p %a", {
            'e':
            '/usr/bin/env',
            'p':
            'ts-node',
            'a': [
                '--interactive', '--skip-project', '--typeCheck',
                '--compiler-options', '{"module":"CommonJS"}',
                '--noExperimentalReplAwait'
            ]
        }

    def get_default_version_cmd(self, *args, **kargs):
        return "%e %p %a", {
            'e': '/usr/bin/env',
            'p': 'ts-node',
            'a': ['--version']
        }

    def initialize(self, options):
        cmd = self.build_cmd(options, *self.get_default_cmd())
        # Pipes disable readline's own echo, independently of terminal settings.
        self._spawn_interpreter(
            cmd,
            options,
            subprocess=True,
            env_update={
                'TS_NODE_HISTORY': os.devnull,
                'TS_NODE_PRETTY': 'false',
                'NO_COLOR': '1'
            }
        )
