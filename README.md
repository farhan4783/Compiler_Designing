# Swap Function Compiler

A simple, conceptual compiler written in Python that is specifically designed to compile a `swap` function written in a subset of a C-like programming language.

## Overview

This educational compiler demonstrates the 6 core phases of compiler design. It processes source code step-by-step and outputs detailed logs for each phase, helping you understand how code gets transformed from raw text into assembly language.

### Supported Grammar / Language
The compiler specifically accepts a function that swaps two variables using a temporary variable `temp`.
Example valid code:
```javascript
function swap(a, b) {
    temp = a
    a = b
    b = temp
}
```

## Compilation Phases Demonstrated

1. **Phase 1: Lexical Analysis:** Tokenizes the source code into understandable symbols (e.g., `FUNCTION`, `IDENTIFIER`, `ASSIGN`, etc.).
2. **Phase 2: Syntax Analysis:** Parses the tokens to ensure they form a syntactically valid structure based on predefined rules. 
3. **Phase 3: Semantic Analysis:** Checks for semantic correctness (e.g., verifying that the variables being assigned actually exist, and that the swap logic accurately swaps `a` and `b` using `temp`).
4. **Phase 4: Intermediate Code Generation (3AC):** Converts the semantically valid syntax tree into Three-Address Code (TAC).
5. **Phase 5: Code Optimization:** Performs basic local optimization (e.g., removing redundant self-assignments like `a = a`).
6. **Phase 6: Target Code Generation:** Generates basic hypothetical Assembly code (`MOV` instructions) from the optimized TAC.

## How to Run

Ensure you have Python 3 installed. Run the compiler from your terminal:

```bash
python first.py
```

### Input
Once you run the script, it will prompt you to enter the source code for your swap function.
You can type or paste the code, and press **ENTER twice** when you are done. 
*(If you enter nothing, a default swap function will be used.)*

### Expected Output
The compiler will print out heavily detailed, phase-by-phase execution logs, showcasing exactly what happens under the hood during the compilation process.
