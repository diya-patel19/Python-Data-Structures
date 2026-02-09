class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def transform(lst):
    currentNode = lst
    finalList = []

    while currentNode != None:
        finalList.append(currentNode.data)
        currentNode = currentNode.next

    return finalList

def concatenate(lst1, lst2):
    if lst1 == None:
        return lst2

    if lst2 == None:
        return lst1

    currentNode = lst1

    while currentNode.next != None:
        currentNode = currentNode.next

    currentNode.next = lst2

    return lst1

def removeNodes(lst, i, n):
    currentNode = lst

    if i == 0:
        for y in range(n):
            currentNode = currentNode.next

        lst = currentNode

        return lst

    for x in range(i - 1):
            currentNode = currentNode.next      
    
    for y in range(n):
        currentNode.next = currentNode.next.next

    return lst

def removeDuplicates(lst):
    currentNode = lst

    while currentNode != None and currentNode.next != None:
        if currentNode.data == currentNode.next.data:
            currentNode.next = currentNode.next.next

        else:
            currentNode = currentNode.next
    
    return lst
