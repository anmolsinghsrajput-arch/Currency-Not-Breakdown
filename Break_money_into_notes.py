print('=======This program breaks down the given amount in 500,100,etc in notes========')



amount = int(input("Enter amount in rupees: "))

notes_500 = amount // 500
amount = amount % 500

notes_100 = amount // 100
amount = amount % 100

notes_50 = amount // 50
amount = amount % 50

notes_10 = amount // 10
amount = amount % 10  # remaining amount below 10, if you care

print("500 rupee notes:", notes_500)
print("100 rupee notes:", notes_100)
print("50 rupee notes:", notes_50)
print("10 rupee notes:", notes_10)

