count_rock = 0
count_paper = 0
count_sci = 0

def prediction():
  if count_rock > count_paper and count_rock > count_sci:
    pred = 0
  elif count_paper > count_rock and count_paper > count_sci:
    pred = 1
  else:
    pred = 2
  return pred

def update_count(user_input):
  global count_rock , count_paper , count_sci
  if user_input == 0:
    count_rock += 1
  elif user_input == 1:
    count_paper += 1
  else:
    count_sci += 1

player_score = 0
computer_score = 0

def update_score(user_input):
  global player_score , computer_score
  pred = prediction()
  if user_input == 0:
    if pred == 0:
      print("You played ROCK, Computer played ROCK.")
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    elif pred == 1:
      print("You played ROCK, Computer played PAPER.")
      computer_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    else:
      print("You played ROCK, Computer played SCISSORS.")
      player_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
  elif user_input == 1:
    if pred == 0:
      print("You played PAPER, Computer played ROCK.")
      player_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    elif pred == 1:
      print("You played PAPER, Computer played PAPER.")
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    else:
      print("You played PAPER, Computer played SCISSORS.")
      computer_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
  else:
    if pred == 0:
      print("You played SCISSORS, Computer played ROCK.")
      computer_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    elif pred == 1:
      print("You played SCISSORS, Computer played PAPER.")
      player_score += 1
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    else:
      print("You played SCISSORS, Computer played SCISSORS.")
      print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)

valid_entries = [0,1,2]
user_name = input("Enter Your Name : ")
while True:
  user_input = int(input("Enter 0 for ROCK\nEnter 1 for PAPER\nEnter2 for SCISSORS.\n"))
  while user_input not in valid_entries:
    print(f"\n{user_name} this is Invalid Input!!")
    print("\nComputer Score :", computer_score, "\nPlayer Score :", player_score)
    user_input = int(input("Enter 0 for ROCK\nEnter 1 for PAPER\nEnter2 for SCISSORS.\n"))
  update_score(user_input)
  update_count(user_input)
  if computer_score == 10:
    print("\nComputer Won!!")
    break
  elif player_score == 10:
    print(f"\n{user_name} Won")
    break