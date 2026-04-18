
scores = [85, 40, 78, 30, 95]


def predict_pass(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"
    
print(predict_pass(85))
print(predict_pass(40))


def get_grade(score):
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    else:
        return "D"
print(get_grade(78))

# normalization

def normalize(scores):
    min_val = min(scores)
    max_val = max(scores)

    result = []
    for x in scores:
        result.append((x - min_val) / (max_val - min_val))

    return result

print(normalize([45,78,92]))
    

