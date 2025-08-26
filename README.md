# Fibonacci Analysis Project

A simple Python script that generates Fibonacci sequences and analyzes their mathematical properties.

## What it does

- **Generates Fibonacci sequences** with custom starting values
- **Analyzes unit digits** (last digit) of Fibonacci numbers
- **Creates visualizations** using matplotlib and seaborn

## Technical Details

### Core Functions

1. **`create_fib(u1, u2, iter)`**
   - Generates Fibonacci sequence starting with `u1` and `u2`
   - Creates `iter` number of terms
   - Returns list of Fibonacci numbers

2. **`unit_fib(nums)`**
   - Takes list of numbers
   - Calculates unit digit (modulo 10) of each number
   - Counts frequency of each unit digit (0-9)
   - Returns dictionary with unit digit counts

### Visualization

- **Line plot with bars**: Shows Fibonacci sequence growth
- **Unit digit frequency**: Bar chart showing distribution of last digits
- Uses pandas for data handling and seaborn for plotting

### Dependencies

- `seaborn` - Statistical data visualization
- `matplotlib.pyplot` - Plotting library
- `pandas` - Data manipulation

## Usage

Run the script and input:
1. Number of iterations
2. First starting number
3. Second starting number

The script will generate the sequence and display two charts.
