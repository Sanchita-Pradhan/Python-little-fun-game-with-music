import random
import pygame
import time

# Initialize sound system
pygame.mixer.init()

# Load sounds
intro = pygame.mixer.Sound("MrBeen.mp3")
end = pygame.mixer.Sound("Doremon.mp3")

# ⏱ Intro music duration (YOU CAN CHANGE THIS)
intro_time = 5
# seconds

print(f"🎵 Intro music will play for {intro_time} seconds...\n")

# Play intro music
intro.play()
time.sleep(intro_time)

print("🎯 Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print("You have only 5 attempts to guess it.\n")

number = random.randint(1, 100)
attempts = 5

for i in range(attempts):
    try:
        guess = int(input(f"Attempt {i+1}/5 - Enter your guess: "))

        if guess == number:
            print(f"\n🎉 Correct! You guessed the number in {i+1} attempts.")
            break
        elif guess > number:
            print("📉 Too High!\n")
        else:
            print("📈 Too Low!\n")

    except ValueError:
        print("⚠ Please enter a valid number!\n")

else:
    print(f"\n❌ Game Over! The correct number was {number}.")

# ⏱ End music duration
end_time = 8  # seconds
print(f"\n🎵 Ending music will play for {end_time} seconds...")

end.play()
time.sleep(end_time)