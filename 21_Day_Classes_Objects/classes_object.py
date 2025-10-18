# Day 21: 30 Days Of Python Programming

# Exercises: Level 1
# 1. Python has the module called statistics and we can use this module to do all the statistical calculations. However, to learn how to make function and reuse function let us try to develop a program, which calculates the measure of central tendency of a sample (mean, median, mode) and measure of variability (range, variance, standard deviation). In addition to those measures, find the min, max, count, percentile, and frequency distribution of the sample. You can create a class called Statistics and create all the functions that do statistical calculations as methods for the Statistics class. Check the output below.

class Statistics:
    def __init__(self, data):
        self.data = data   # Store the dataset (a list of numbers)

    def count(self):
        # Returns how many items are in the dataset
        return len(self.data)
    
    def sum(self):
        # Adds all the numbers in the dataset manually (instead of using sum())
        total = 0
        for i in self.data:
            total += i
        return total
    
    def min(self):
        # Finds the smallest number in the dataset
        smallest = self.data[0]         # Assume the first number is the smallest
        for i in self.data:
            if i < smallest:            # If we find a smaller number, update smallest
                smallest = i
        return smallest

    def max(self):
        # Finds the largest number in the dataset
        largest = self.data[0]          # Assume the first number is the largest
        for i in self.data:
            if i > largest:             # If we find a bigger number, update largest
                largest = i
        return largest
    
    def range(self):
        # Range = max - min
        return self.max() - self.min()

    def mean(self):
        # Mean = (sum of values) / (number of values)
        return round(self.sum() / self.count())
    
    def median(self):
        # Median = middle value (if odd count), or average of two middle values (if even count)
        sorted_data = sorted(self.data) # Sort the dataset first
        n = len(sorted_data)
        mid = n // 2                    # Index of the middle element
        
        # ⚠ BUG in your code: "if n // 2 == 0" should be "if n % 2 == 0"
        if n % 2 == 0:                  # Even number of elements
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:                           # Odd number of elements
            return sorted_data[mid]
        
    def mode(self):
        # Mode = the value that appears most often
        max_count = 0
        max_value = None
        clean_data = sorted(set(self.data))  # Remove duplicates for easier counting

        for i in clean_data:
            counted_value = self.data.count(i)   # Count occurrences of each number
            if counted_value > max_count:        # If this value appears more often
                max_count = counted_value
                max_value = i
        
        return f'({max_value}, {max_count})'     # Return value and how many times it appears

    def var(self):
        # Variance = average of squared deviations from the mean
        deviations = []
        squared_deviations = []
        squared_deviations_sum = 0

        # Step 1: Calculate deviation from mean for each value
        for i in self.data:
            deviation = i - (self.sum() / self.count())
            deviations.append(deviation)

        # Step 2: Square each deviation
        for j in deviations:
            squared_deviation = j ** 2
            squared_deviations.append(squared_deviation)

        # Step 3: Add up squared deviations
        for k in squared_deviations:
            squared_deviations_sum += k

        # Step 4: Divide by number of data points
        variance = squared_deviations_sum / len(self.data)
        
        return round(variance, 1)

    def std(self):
        # Standard deviation = square root of variance
        deviations = []
        squared_deviations = []
        squared_deviations_sum = 0

        # Step 1: Calculate deviation from mean for each value
        for i in self.data:
            deviation = i - (self.sum() / self.count())
            deviations.append(deviation)

        # Step 2: Square each deviation
        for j in deviations:
            squared_deviation = j ** 2
            squared_deviations.append(squared_deviation)

        # Step 3: Add up squared deviations
        for k in squared_deviations:
            squared_deviations_sum += k

        # Step 4: Divide by number of data points (variance)
        variance = squared_deviations_sum / len(self.data)
        # Step 5: Take square root
        standard_deviation = variance ** 0.5
        return round(standard_deviation, 1)

    def freq_dist(self):
        # Frequency distribution = how often each number appears (in %)
        freq_dict = {}
        for age in self.data:
            if age in freq_dict:
                freq_dict[age] += 1          # Increment count if it exists
            else:
                freq_dict[age] = 1           # Otherwise start count at 1

        total = len(self.data)
        freq_percent = []
        for value in freq_dict:
            percent = (freq_dict[value] / total) * 100  # Convert count to %
            freq_percent.append((percent, value))

        # Sort by highest frequency first
        freq_percent.sort(reverse=True)

        return freq_percent


# --- Example usage for Statistics class ---
ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26] 
data = Statistics(ages)

print('STATISTICS')
print('Count:', data.count())
print('Sum:', data.sum())
print('Min:', data.min())
print('Max:', data.max())
print('Range:', data.range())
print('Mean:', data.mean())
print('Median:', data.median())
print('Mode:', data.mode())
print('Variance:', data.var())
print('Standard Deviation:', data.std())
print('Frequency Distribution:', data.freq_dist())

# Exercises: Level 2
# 1. Create a class called PersonAccount. It has firstname, lastname, incomes, expenses properties and it has total_income, total_expense, account_info, add_income, add_expense and account_balance methods. Incomes is a set of incomes and its description. The same goes for expenses.

class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = {}     # Dictionary to store income items {name: amount}
        self.expenses = {}    # Dictionary to store expense items {name: amount}

    # Add income item
    def add_income(self, name, amount):
        self.incomes[name] = amount   # Store income in dictionary

    # Add expense item
    def add_expense(self, name, amount):
        self.expenses[name] = amount  # Store expense in dictionary

    # Calculate total income
    def total_income(self):
        return sum(self.incomes.values())  # Add all income amounts

    # Calculate total expenses
    def total_expenses(self):
        return sum(self.expenses.values()) # Add all expense amounts

    # Calculate account balance
    def account_balance(self):
        return self.total_income() - self.total_expenses()

    # Summary of the account
    def person_account(self):
        return f'''
PERSON ACCOUNT
Account of {self.firstname} {self.lastname}:
Incomes:
{self.incomes}

Expenses:
{self.expenses}

Total Income: {self.total_income()}
Total Expenses: {self.total_expenses()}
Account Balance: {self.account_balance()}
'''


# --- Example usage for PersonAccount ---
p = PersonAccount('Arvin', 'Paguio')

# Add incomes
p.add_income('Basic Salary', 22000)
p.add_income('Meal Allowance', 3900)
p.add_income('Transpo Allowance', 2080)
p.add_income('Load Allowance', 500)

# Add expenses
p.add_expense('Transpo', 624)
p.add_expense('Meal', 3900)
p.add_expense('Hygiene', 2000)
p.add_expense('Load', 500)
p.add_expense('Money Sent to Parents', 5000)
p.add_expense('Medication', 3000)

print(p.person_account())