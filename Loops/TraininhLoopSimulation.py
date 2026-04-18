loss = 1.0
epoch = 1

while loss > 0.1:
    loss -= 0.1
    print("Epoch:", epoch,"Loss:",loss)
    epoch +=1


# noisy data
scores = [85, -1, 90, -5, 78]

for score in scores:
    if score < 0:
        continue
    print("Valid Score:", score)