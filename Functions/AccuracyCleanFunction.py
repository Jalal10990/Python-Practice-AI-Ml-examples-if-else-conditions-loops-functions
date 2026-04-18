
data = [85, 40, 78, 30, 95]

def accuracy(pred, actual):
    correct = 0

    for i in range(len(actual)):
        if pred[i] == actual[i]:
            correct += 1
    
    return correct / len(actual)

print(accuracy([1,0,1], [1,1,1]))


def find_max(data):
    max_val = data[0]

    for x in data:
        if x > max_val:
            max_val = x
    return max_val
print(find_max([10,50,30]))

# Count Above Average Function
def count_above_avg(data):
    avg = sum(data) / len(data)

    count = 0
    for x in data:
        if x > avg:
            count += 1
        return count
print(count_above_avg([10,20,30,40]))

def clean_data(data):
    clean=[]

    for x in data:
        if x >= 0:
            clean.append(x)
    return clean
print(clean_data([10,-3,40,-1]))
