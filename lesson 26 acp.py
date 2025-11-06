num = int(input("give me a number:"))
def odd_numbers(limit):
    return [i for i in range(1, limit) if i % 2 !=0]
result = odd_numbers(num)
print("the list of odd numbers less than", num, "is:", result)

fruits_list = ['banana', 'apple', 'orange', 'mango', 'durian']
capital_letters = [fruits.capitalize() for fruits in fruits_list]
print("lowercase:", fruits_list)
print("capital", capital_letters)