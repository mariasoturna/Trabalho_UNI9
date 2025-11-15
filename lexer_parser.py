import ply.lex as lex
import ply.yacc as yacc

tokens = ('PRINT', 'IF', 'STRING', 'LPAREN', 'RPAREN', 'INPUT',  'DOISPONTOS' , 'FUNCTION', 'FOR' , 'DOWHILE', 'WHILE')


t_DOWHILE = r'wer'
t_FOR = r'nit'
t_PRINT = r'IBM'
t_IF = r'ety'
t_DOISPONTOS = r'\;'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_ignore = ' \t\n'
t_INPUT = r'oioioi'
t_FUNCTION = r'macro'
t_STRING = r'\".*?\"'
t_WHILE = r'ici'


def t_error(t):
    t.lexer.skip(1)

lexer = lex.lex()

def p_stmt(p):
    '''
    stmt : PRINT LPAREN STRING RPAREN
         | INPUT LPAREN STRING RPAREN
         | IF LPAREN RPAREN DOISPONTOS
         | FUNCTION LPAREN STRING RPAREN DOISPONTOS
         | FOR LPAREN STRING RPAREN DOISPONTOS
         | DOWHILE LPAREN STRING RPAREN DOISPONTOS
         | WHILE LPAREN STRING RPAREN DOISPONTOS

    '''
    print('Comando reconhecido')

def p_error(p):
    print("Erro de sintaxe!")

parser = yacc.yacc()