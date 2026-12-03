
colors = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}

def task1(input):
    total = 0
    current = 0

    for char in input:
        target = colors[char]
        distance = (target - current) % 6
        if distance == 0:
            distance = 6
        total += distance
        current = target

    return total

def task2 (input):
    counts = { position : 0 for position in colors.values()}
    for char in input:
        counts[colors[char]] += 1
    
    total = 0
    current = 0
    while any(counts.values()):
        for distance in range(6,0,-1):
            target = (current + distance) % 6
            if counts[target] > 0:
                counts[target] -= 1
                total += distance
                current = target
                break
    
    return total

def main():
    with open('input.txt', 'r') as file:
        input = file.read()
        
        print(task1(input))
        print(task2(input))

if __name__ == "__main__":
    main()