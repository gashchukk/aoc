def works(line, p):
    for k in range( 0, p ):
        first = None
        for i in range (k, len(line), p):
            c = line[i]
            if c == '?':
                continue
            elif first is None:
                first = c
                continue
            elif c != first:
                return False
    return True

def task1():
    with open('input.txt', 'r') as file:
        data = file.readlines()
        lines = []
        for line in data:
            line = line.strip()
            lines.append(line)
        result = 0
        for line in lines:
            for p in range (1, len(line) + 1):
                if works(line, p):
                    result += p
                    break
            
        print(result)


def task2():
    with open('input.txt', 'r') as file:
        barcode = file.read()
        barcode = barcode.replace('\n','')
    result = 0
    for p in range (1, len(barcode) + 1):
        if works(barcode, p):
            result += p
            break
    print(result)
# task1()
task2()