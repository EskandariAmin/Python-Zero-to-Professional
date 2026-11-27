program = [('LOAD', 5), ('ADD', 3), ('STORE', 'result'), ('HALT', None)]
register = 0
memory = {}
for pc, (operation, operand) in enumerate(program):
    if operation == 'LOAD':
        register = operand
    elif operation == 'ADD':
        register += operand
    elif operation == 'STORE':
        memory[operand] = register
    print(pc, operation, register, memory)
    if operation == 'HALT':
        break
