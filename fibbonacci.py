#NOTE Works perfectly as intended

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


def create_fib(u1, u2, iter):
    fib_list = [u1, u2]
    count = 0

    while count < iter-2: #-2 because it takes 2 inputs from user to start sequence
        fib_list.append(fib_list[-1] + fib_list[-2])
        count += 1
    return fib_list


def unit_fib(nums):
    unit_fib_dict = {}
    unit_fib_list = [num % 10 for num in nums]

    for elem in unit_fib_list:
        if elem in unit_fib_dict:
            unit_fib_dict[elem] += 1
        else:
            unit_fib_dict[elem] = 1
    return unit_fib_dict


if __name__ == '__main__':
    iterations = int(input("Enter iterations: "))
    con1 = int(input("Enter first initial condition: "))
    con2 = int(input("Enter second initial condition: "))

    fib_list = create_fib(con1, con2, iterations)
    # Create a dataset of x and y values
    dataset_fib = [(i, value) for i, value in enumerate(fib_list)]
    df = pd.DataFrame(dataset_fib, columns=['x', 'y'])
    # Display the fibonacci sequence as a bar plot
    plt.figure()
    sns.lineplot(data=df, x='x', y='y', marker='o')
    sns.barplot(data=df, x='x', y='y', palette="Set2") # The hue is annoying for high numbers

    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.title('Fibonacci numbers')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xticks(rotation=45)

    ''''''

    # Display the units of the fibonacci sequence as a bar plot
    unit_list = unit_fib(fib_list)
    plt.figure()
    sns.barplot(data=unit_list, palette='plasma', legend=False) #x='Unit frequency', y='Fibonacci units', hue='Unit frequency'

    plt.xlabel('Unit')
    plt.ylabel('Unit frequency')
    plt.title('Fibonacci units')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xticks(rotation=45)


    plt.show()