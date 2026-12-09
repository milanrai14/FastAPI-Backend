"""
Synchronous programming is a programming approach in
which instructions are executed sequentially, meanning one operation must finish before the next operation starts.
"""

import time 

#first task
def task_one():
    print("Task One Started")

    time.sleep(3)

    print("Task One Completed")

#Second task
def task_two():
    print("Task two started.")

    time.sleep(2)

    print("Task two completed")

def main():
    start = time.time()
    task_one()
    task_two()

    end = time.time()

    print(f"Total time: {end -start:.2f} seconds")

main()