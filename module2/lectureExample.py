# see http://www.dabeaz.com/ply/ply.html
import ply.lex as lex

tokens = ( 'NAME', 'NUMBER', 'PLUS','MINUS', 'TIMES', 'DIVIDE', 'EQUALS' )

t_ignore = ' \t'
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_EQUALS = r'='
t_NAME = r'[a-zA-Z_][a-zA-Z0-9_]*'

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_error(t): # Error handling rule
    print(f'Illegal char {t.value[0]}')
    t.lexer.skip(1)

lexer = lex.lex() # Build the lexer
code_test = '''1 + 2 * 3 + -4 * A1 \
+ A2*A3/A4 '''

# Give the lexer some input
lexer.input(code_test)
tok = lexer.token() # Tokenize
while tok:
    print(tok)
    tok = lexer.token()