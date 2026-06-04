import matplotlib.pyplot as plt
def OUTPUT(head, size, arr, total, algorithm):
    plt.figure(algorithm)
    x = [0] + list(range(1, len(arr) + 1))
    y = [head] + arr

    plt.plot(x, y, marker='o')

    plt.gcf().canvas.manager.set_window_title(algorithm)

    plt.xticks(range(-1, len(arr) + 2))
    plt.yticks(range(0, size, 10))

    plt.xlim(-1, len(arr) + 1)
    plt.ylim(0, size - 1)

    plt.xlabel("Step")
    plt.ylabel("Disk Position")
    

    plt.text(
        0.5, 1.05,
        f"Total Head Movement = {total}",
        transform=plt.gca().transAxes,
        ha='center'
    )

    plt.grid(True)
    
results = {}
    
def FCFS(head, direction, size, queue):
    queue = queue.copy()
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "FCFS")
        return [head], 0
    total = 0
    first = head
    for i in range(len(queue)):
        total += abs(head - queue[i])
        print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
        head = queue[i]
    print(f"Total head movement: {total}")
    if (first==queue[0]):
        order = queue
    else:
        order = [first]+queue
    OUTPUT(order[0], size, order[1:], total, "FCFS")
    results["FCFS"] = total
    return order, total
    

def SSTF(head, direction, size, queue):
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "SSTF")
        return [head], 0
    queue = queue.copy()
    total = 0
    if head ==queue[0]:
        order =[]
    else:
        order = [head]

    while queue:
        distances = [abs(head - track) for track in queue]
        min_distance = min(distances)
        index = distances.index(min_distance)
        print(f"Move from {head} to {queue[index]} with distance {min_distance}")
        total += min_distance
        head = queue[index]
        order.append(queue[index])
        queue.pop(index)
    print(f"Total head movement: {total}")
    OUTPUT(order[0], size, order[1:], total, "SSTF")
    results["SSTF"] = total
    return order,total


def SCAN(head, direction, size, queue):
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "SCAN")
        return [head], 0
    queue = queue.copy()
    total = 0
    if head in queue:
        order =[]
    else:
        order = [head]
    if direction == "up":
        queue.append(size - 1)
        queue.sort()

        new =[]
        for i in range(len(queue)):
            if queue[i] < head:
                new.append(queue[i])
            else:
                total += abs(head - queue[i])
                print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
                head = queue[i]
                order+=[head]

        new.reverse()
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
    else:
        
        queue.append(0)
        queue.sort()

        new =[]
        right = []
        for i in range(len(queue)):
            if queue[i] <= head:
                new.append(queue[i])
            else:
                right.append(queue[i])
            

        new.reverse()
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]

        for i in range(len(right)):
            total += abs(head - right[i])
            print(f"Move from {head} to {right[i]} with distance {abs(head - right[i])}")
            head = right[i]
            order+=[head]
        

    print("Total head movement: " , total)
    OUTPUT(order[0], size, order[1:], total, "SCAN")
    results["SCAN"] = total
    return order,total


def LOOK(head, direction, size, queue):
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "LOOK")
        return [head], 0
    queue = queue.copy()
    total = 0
    if head in queue:
        order =[]
    else:
        order = [head]
    if direction == "up":
        
        queue.sort()

        new =[]
        for i in range(len(queue)):
            if queue[i] < head:
                new.append(queue[i])
            else:
                total += abs(head - queue[i])
                print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
                head = queue[i]
                order+=[head]

        new.reverse()
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
    else:
        
        
        queue.sort()

        new =[]
        right = []
        for i in range(len(queue)):
            if queue[i] <= head:
                new.append(queue[i])
            else:
                right.append(queue[i])
            

        new.reverse()
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]

        for i in range(len(right)):
            total += abs(head - right[i])
            print(f"Move from {head} to {right[i]} with distance {abs(head - right[i])}")
            head = right[i]
            order+=[head]
        

    print("Total head movement: " , total)
    OUTPUT(order[0], size, order[1:], total, "LOOK")
    results["LOOK"] = total
    return order,total


def CSCAN(head, direction, size, queue):
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "CSCAN")
        return [head], 0
    queue = queue.copy()
    total = 0
    if head in queue:
        order =[]
    else:
        order = [head]
    if direction == "up":
        queue.append(size - 1)
        queue.append(0)
        queue.sort()

        new =[]
        for i in range(len(queue)):
            if queue[i] < head:
                new.append(queue[i])
            else:
                total += abs(head - queue[i])
                print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
                head = queue[i]
                order+=[head]

        
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
    else:
        
        queue.append(0)
        queue.append(size -1)
        queue.sort()

        new =[]
        right = []
        for i in range(len(queue)):
            if queue[i] <= head:
                new.append(queue[i])
            else:
                right.append(queue[i])
        new.reverse()
        

        
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
        right.reverse()
        for i in range(len(right)):
            total += abs(head - right[i])
            print(f"Move from {head} to {right[i]} with distance {abs(head - right[i])}")
            head = right[i]
            order+=[head]
        

    print("Total head movement: " , total)
    OUTPUT(order[0], size, order[1:], total, "CSCAN")
    results["C-SCAN"] = total
    return order,total


def CSCANLOOK(head, direction, size, queue):
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "CSCAN With LOOK")
        return [head], 0
    queue = queue.copy()
    total = 0
    if head in queue:
        order =[]
    else:
        order = [head]
    if direction == "up":

        queue.sort()

        new =[]
        for i in range(len(queue)):
            if queue[i] < head:
                new.append(queue[i])
            else:
                total += abs(head - queue[i])
                print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
                head = queue[i]
                order+=[head]

        
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
    else:
        

        queue.sort()

        new =[]
        right = []
        for i in range(len(queue)):
            if queue[i] <= head:
                new.append(queue[i])
            else:
                right.append(queue[i])
        new.reverse()
        

        
        for i in range(len(new)):
            total += abs(head - new[i])
            print(f"Move from {head} to {new[i]} with distance {abs(head - new[i])}")
            head = new[i]
            order+=[head]
        right.reverse()
        for i in range(len(right)):
            total += abs(head - right[i])
            print(f"Move from {head} to {right[i]} with distance {abs(head - right[i])}")
            head = right[i]
            order+=[head]
        

    print("Total head movement: " , total)
    OUTPUT(order[0], size, order[1:], total, "CSCAN With LOOK")
    results["C-LOOK"] = total
    return order,total

def LIFO(head, direction, size, queue):
    queue = queue.copy()
    queue.reverse()
    if len(queue) == 0:
        print("Empty request queue")
        OUTPUT(head, size, [], 0, "LIFO")
        return [head], 0
    total = 0
    first = head
    for i in range(len(queue)):
        total += abs(head - queue[i])
        print(f"Move from {head} to {queue[i]} with distance {abs(head - queue[i])}")
        head = queue[i]
    print(f"Total head movement: {total}")
    if (first==queue[0]):
        order = queue
    else:
        order = [first]+queue
    OUTPUT(order[0], size, order[1:], total, "LIFO")
    results["LIFO"] = total
    return order, total
    


Head = 30
Direction = "up"
Size = 100
Queue = [30,65, 40, 18, 78]

FCFS(Head, Direction, Size, Queue)
SSTF(Head, Direction, Size, Queue)
SCAN(Head, Direction, Size, Queue)
LOOK(Head, Direction, Size, Queue)
CSCAN(Head, Direction, Size, Queue)
CSCANLOOK(Head, Direction, Size, Queue)
LIFO(Head, Direction, Size, Queue)


plt.figure("Comparison")
bars = plt.bar(results.keys(), results.values())
plt.xlabel("Algorithm")
plt.ylabel("Total Head Movement")
plt.title("Total Seek Distance Comparison")
plt.grid(True, axis='y')
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 2,
        str(height),
        ha='center',
        va='bottom'
    )
    
plt.show()