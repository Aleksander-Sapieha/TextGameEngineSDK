import bf

def run_brainfuck_code(code):
    interpreter = bf.BrainfuckInterpreter(code)
    interpreter.run()