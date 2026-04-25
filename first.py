import re

token_specification = [
    ('FUNCTION',   r'\bfunction\b'),
    ('IDENTIFIER', r'\b[a-zA-Z_][a-zA-Z_0-9]*\b'),
    ('LPAREN',     r'\('),
    ('RPAREN',     r'\)'),
    ('LBRACE',     r'\{'),
    ('RBRACE',     r'\}'),
    ('COMMA',      r','),
    ('ASSIGN',     r'='),
    ('SKIP',       r'[ \t]+'),
    ('NEWLINE',    r'\n'),
    ('MISMATCH',   r'.'),
]

tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)

def lexical_analyzer(code):
    tokens = []
    for match in re.finditer(tok_regex, code):
        kind = match.lastgroup
        value = match.group()

        if kind in ['FUNCTION','IDENTIFIER','LPAREN','RPAREN',
                    'LBRACE','RBRACE','COMMA','ASSIGN']:
            tokens.append((kind, value))

        elif kind in ['SKIP','NEWLINE']:
            continue

        elif kind == 'MISMATCH':
            raise RuntimeError(f"Lexical Error: Unexpected character: {value}")

    return tokens

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.symbols = {}   # Symbol table
        self.tac = []       # Intermediate code

    def current_token(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def match(self, expected):
        token = self.current_token()
        if token and token[0] == expected:
            self.pos += 1
            return token[1]
        else:
            raise SyntaxError(f"Syntax Error: Expected {expected}, got {token}")

    def program(self):
        print(" -> [Syntax] Parsing function declaration...")
        self.match('FUNCTION')
        fname = self.match('IDENTIFIER')

        self.match('LPAREN')
        p1 = self.match('IDENTIFIER')
        self.match('COMMA')
        p2 = self.match('IDENTIFIER')
        self.match('RPAREN')
        print(f" -> [Syntax] Function '{fname}' with parameters ({p1}, {p2}) parsed successfully.")

        self.match('LBRACE')
        print(" -> [Syntax] Parsing function body (swap block)...")

        print(" -> [Semantic] Adding parameters to symbol table...")
        self.symbols[p1] = "param"
        self.symbols[p2] = "param"
        print(f" -> [Semantic] Symbol Table State: {self.symbols}")

        self.swap_block(p1, p2)

        self.match('RBRACE')
        print(" -> [Syntax] Reached end of function block.")

        print("\n[OK] Phase 2: Syntax Analysis Passed")
        print("[OK] Phase 3: Semantic Analysis Passed")

    def swap_block(self, p1, p2):
        t1_l, t1_r = self.assignment()
        t2_l, t2_r = self.assignment()
        t3_l, t3_r = self.assignment()

        print(" -> [Semantic] Verifying swap logic semantics...")
        if t1_l != "temp":
            raise Exception("Semantic Error: First statement must assign to 'temp'")

        if t2_l != p1 or t2_r != p2:
            raise Exception(f"Semantic Error: Second statement must be '{p1} = {p2}'")

        if t3_l != p2 or t3_r != "temp":
            raise Exception(f"Semantic Error: Third statement must be '{p2} = temp'")
        print(" -> [Semantic] Swap logic is semantically correct.")

        self.tac.append(f"{t1_l} = {t1_r}")
        self.tac.append(f"{t2_l} = {t2_r}")
        self.tac.append(f"{t3_l} = {t3_r}")

    def assignment(self):
        left = self.match('IDENTIFIER')
        self.match('ASSIGN')
        right = self.match('IDENTIFIER')

        print(f"   -> [Syntax] Parsed assignment: {left} = {right}")
        
        if right not in self.symbols and right != "temp":
            raise Exception(f"Semantic Error: Undeclared variable '{right}'")

        self.symbols[left] = "var"
        return left, right

def optimize(tac):
    optimized = []
    for line in tac:
        if line.split(" = ")[0] == line.split(" = ")[1]:
            print(f" -> [Optimize] Removing redundant assignment: {line}")
            continue
        optimized.append(line)
    return optimized

def generate_assembly(tac):
    assembly = []
    for line in tac:
        left, right = line.split(" = ")
        assembly.append(f"MOV R1, {right}")
        assembly.append(f"MOV {left}, R1")
    return assembly

def print_header(title):
    print("\n" + "="*60)
    print(f" {title} ".center(60, "="))
    print("="*60)

if __name__ == "__main__":
    print("Enter your swap function code (press ENTER twice to finish):")
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "":
                break
            lines.append(line)
        except EOFError:
            break

    code = "\n".join(lines)
    if not code.strip():
        code = '''function swap(a, b) {
    temp = a
    a = b
    b = temp
}'''
        print("\nNo code entered. Using default swap function...")

    print_header("SOURCE CODE")
    print(code)

    try:
        # Phase 1: Lexer
        print_header("PHASE 1: LEXICAL ANALYSIS")
        tokens = lexical_analyzer(code)
        for t in tokens:
            print(f"Token: {t[0]:<12} | Lexeme: '{t[1]}'")
        print(f"\n[OK] Generated {len(tokens)} tokens.")

        # Phase 2 & 3: Parser + Semantic
        print_header("PHASE 2 & 3: SYNTAX AND SEMANTIC ANALYSIS")
        parser = Parser(tokens)
        parser.program()

        # Phase 4: Intermediate Code
        print_header("PHASE 4: INTERMEDIATE CODE GENERATION (3AC)")
        for i, line in enumerate(parser.tac, 1):
            print(f"({i})  {line}")

        # Phase 5: Optimization
        print_header("PHASE 5: CODE OPTIMIZATION")
        opt = optimize(parser.tac)
        if parser.tac == opt:
            print(" -> No redundant assignments found. Intermediate code is already optimal.")
        else:
            print(" -> Optimized out redundant assignments.")
            
        print("\nOptimized 3AC:")
        for i, line in enumerate(opt, 1):
            print(f"({i})  {line}")

        # Phase 6: Code Generation
        print_header("PHASE 6: TARGET CODE GENERATION (ASSEMBLY)")
        assembly = generate_assembly(opt)
        for line in assembly:
            print(line)

        print("\n" + "="*60)
        print(" COMPILATION COMPLETED SUCCESSFULLY ".center(60, "="))
        print("="*60 + "\n")

    except Exception as e:
        print("\n" + "!"*60)
        print(f" COMPILATION ERROR ".center(60, "!"))
        print(f"Error Details: {str(e)}")
        print("!"*60 + "\n")