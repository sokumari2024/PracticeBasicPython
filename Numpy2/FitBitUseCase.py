import os
import gdown
import numpy as np

# 1. Download fit.txt into the current folder (Numpy2)
file_path = "fit.txt"
if not os.path.exists(file_path):
    url = "https://drive.google.com/uc?id=1vk1Pu0djiYcrdc85yUXZ_Rqq2oZNcohd"
    gdown.download(url, file_path, quiet=False)

# 2. Load the dataset
data = np.loadtxt(file_path, dtype="str")
#print(data)
print(data[0])  # <U5
print("Shape:", data.shape)  # (96, 6)
#Transapose the data to get the columns as rows
transposed_data = data.T
print("Transposed Shape:", transposed_data.shape)  # (6, 96)
print("Transposed Data:", transposed_data[0])  # First row of transposed data
date, step_count, mood, calories_burned, hours_of_sleep, activity_status = transposed_data

print("Date[0]:", date[0])
print("Step Count[0]:", step_count[0])
print("Mood[0]:", mood[0])
print("Calories Burned[0]:", calories_burned[0])
print("Hours of Sleep[0]:", hours_of_sleep[0])
print("Activity Status[0]:", activity_status[0])

print("Unique Moods:", np.unique(mood))  # ['Happy' 'Neutral' 'Sad']
print("Unique Activity Status:", np.unique(activity_status))  # ['Active' 'Inactive']
step_count = step_count.astype(int)
calories_burned = calories_burned.astype(int)
hours_of_sleep = hours_of_sleep.astype(int)
#ETA: Calculate the average step count for each mood category
print("Step Count (Happy):", step_count[mood == 'Happy'])
print("Step Count (Neutral):", step_count[mood == 'Neutral'])
print("Step Count (Sad):", step_count[mood == 'Sad'])
print("Average Step Count (Happy):", np.mean(step_count[mood == 'Happy']))
print("Average Step Count (Neutral):", np.mean(step_count[mood == 'Neutral']))
print("Average Step Count (Sad):", np.mean(step_count[mood == 'Sad']))
# mood when step count > 4000
print("Mood when step count > 4000:", np.unique(mood[step_count > 4000],return_counts=True))
print("Mood when step count < 2000:", np.unique(mood[step_count < 2000],return_counts=True))
print("Activity Status when step count < 2000:", np.unique(activity_status[step_count < 2000],return_counts=True))
print("Activity Status when step count > 4000:", np.unique(activity_status[step_count > 4000],return_counts=True))

#Explore these columns. date, calories_burned, hours_of_sleep

print("calories_burned (Happy):", np.mean(calories_burned[mood == 'Happy']))
print("calories_burned (Neutral):", np.mean(calories_burned[mood == 'Neutral']))
print("calories_burned (Sad):", np.mean(calories_burned[mood == 'Sad']))

print("hours_of_sleep (Happy):", np.mean(hours_of_sleep[mood == 'Happy']))
print("hours_of_sleep (Neutral):", np.mean(hours_of_sleep[mood == 'Neutral']))
print("hours_of_sleep (Sad):", np.mean(hours_of_sleep[mood == 'Sad']))

#sleep hr and steps count
print("Step Count (sleep well):", np.mean(step_count[hours_of_sleep >= 8]))
print("Step Count (sleep less):", np.mean(step_count[hours_of_sleep < 8]))
