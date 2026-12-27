Source: [https://github.com/philhanna/RPNCalculator](https://github.com/philhanna/RPNCalculator)

# OVERVIEW

***ev*** is a high-precision programmable RPN calculator.  (Type `help RPN`
for details about Reverse Polish Notation). It reads blank-delimited
tokens from the input stream and interprets them one at a time using
a syntax inspired by the FORTH programming language. Anything following
a '#' on an input line is considered a comment.

Besides simple calculations, ev supports variables, constants, and
function definitions. It also allows save and restore operations.

For help on an individual topic, type `help` *&lt;topic name&gt;*.

To see a list of topics, type `help topics`.

To exit from ev, type `q`

## Installation and setup

After cloning the project from GitHub, create a virtual environment
and install the project into it:

```bash
cd <install_dir>
python3 -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate
pip install .
```

To leave the virtual environment when you are finished, run `deactivate`.
To use `ev` again later, re-run the `source .venv/bin/activate` command first.

Then copy the mainline `ev` to a directory in your path.

## Strings

Enclose a string in double quotes. Spaces and case are preserved, and
`.` prints the value without the surrounding quotes. For example:

```
var greeting
"Hello World" greeting !
greeting @ dup . .
```

This prints `Hello World` twice. String literals use JSON escapes, so
`\"` represents a double quote and `\\` represents a backslash.

## Commands by category

* Arithmetic operations:   `+`, `-`, `*`, `/`, `%`, `/mod`, `**`, `1+`, `1-`, `abs`, `fact`, `int`, `sqrt`
* Commands:                `help`, `load`, `quit`, `save`, `see`, `shell`
* Configuration:           `profile`
* Constants:               `e`, `pi`
* Conversion functions:    `toDegrees`, `toRadians`
* Declaratives:            `const`, `define`, `digits`, `var`
* Log functions:           `exp`, `ln`, `log`
* Memory operations:       `@`, `!`
* Print functions:         `.`, `.c`, `.f`, `.s`, `.v`
* Stack functions:         `clear`, `depth`, `drop`, `dup`, `over`, `rot`, `swap`
* Trigonometric functions: `acos`, `asin`, `atan`, `atan2`, `cos`, `sin`, `tan`

## Reverse Polish Notation

Reverse Polish Notation (RPN) is a syntax for writing arithmetic expressions in which operands are pushed on a stack and
the operator follows the operands. For example,

```
2 + 3
```

is written

```
2 3 +
```

When this expression is evaluated, the two operands are popped from the stack, the sum is calculated, and the result 5
is pushed on the stack

RPN makes parentheses unnecessary:

```
(1 + 5) * (3 - 4)
```

is written

```
1 5 + 3 4 - *
```

It also makes rules about operator precedence unnecessary, since operators always take their operands from the top of
the stack and push their results onto the stack. While RPN may take a little getting used to, it is quite compact and
straightforward. It is the standard notation used by Hewlett Packard calculators.
