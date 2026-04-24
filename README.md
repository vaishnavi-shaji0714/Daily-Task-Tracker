Daily Task Tracker (CLI Based)

Daily Task Tracker is a simple command-line Python project that helps you organize your daily tasks and check how productive your day has been. It is designed as a beginner-friendly mini project that focuses on core Python concepts through a practical real-world idea.

What this project does

This program lets you enter tasks one by one, stop when you are finished, and then mark each task as completed or not completed. At the end, it shows your completed tasks and pending tasks in a clear format.

Main features

You can add tasks dynamically during runtime. The program checks user input carefully and accepts only yes or no when asking for task status. It also prevents empty task entries and displays the final result in a neat vertical layout.

How it works

First, the user enters tasks one at a time. When all tasks are entered, the user types `done`. After that, the program asks whether each task has been completed. Based on the answers, the tasks are separated into completed tasks and not completed tasks, and both sections are displayed clearly.

Example run

```text
Enter your tasks (type done if you are finished): Study
Enter your tasks (type done if you are finished): Gym
Enter your tasks (type done if you are finished): Read
Enter your tasks (type done if you are finished): done

Is the Study completed? yes
Is the Gym completed? no
Is the Read completed? yes

Completed Tasks:
- Study
- Read

Not Completed Tasks:
- Gym
```

Tech used

This project is built with Python. It uses loops, conditional statements, lists, and input handling to create a simple interactive CLI application.

Future improvements

This project can be improved further by saving tasks to a file, adding completion percentage, supporting date-based tracking, and building a menu-driven interface.

What I learned

This project helped me practice building logic step by step, handling user input properly, validating responses, and combining loops with conditions to make a useful mini project.

Author

Thekkekkara Vaishnavi

Closing note

If you find this project useful, feel free to share feedback or suggest improvements.
