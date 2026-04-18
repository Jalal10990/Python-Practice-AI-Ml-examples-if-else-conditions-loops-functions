def predict_student(marks, attendance):
    if marks >= 50 and attendance >= 75:
        return"Pass"
    else:
        return"Fail"
print(predict_student(60,80))

# Loss function

def calculate_loss(actual, predicted):
    loss = 0

    for i in range(len(actual)):
        loss += abs(actual[i] - predicted[i])


    return loss
print(calculate_loss([1,0,1],[1,1,0]))
