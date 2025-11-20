import random
n = int(input("Please Enter the grid size : "))
max_grid = n*n
player = {"player1" : {"dice_roll_history" : [], "position_history" :[],"status":0},"player2":{"dice_roll_history" : [], "position_history" :[],"status":0},"player3":{"dice_roll_history" : [], "position_history" :[],"status":0},"player4":{"dice_roll_history" : [], "position_history" :[],"status":0}}
final_position = 0
game_on = 1
while game_on==1:
    for i in range(0,4):
        position = 0
        dice_roll = random.randint(1,6)
        if len(player["player"+str(i+1)]["position_history"])>0:
            last_position = player["player"+str(i+1)]["position_history"][len(player["player"+str(i+1)]["position_history"])-1]
            position = last_position + dice_roll
        else:
            position = dice_roll
        player["player"+str(i+1)]["dice_roll_history"].append(dice_roll)
        player["player"+str(i+1)]["position_history"].append(position)
        #print("position is : ",position)
        if position==max_grid:
            player["player"+str(i+1)]["status"] = 1
            game_on = 0
            break
        
#print(player)
import pandas as pd
df = pd.DataFrame(player)
print(df)

    
