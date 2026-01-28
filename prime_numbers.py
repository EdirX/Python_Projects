# Write a Python script to:
# Display all the prime numbers between 1 to 250.
# Store the results in a results.txt file.

numeri = range(1, 251)

with open("results.txt", "w") as file:
    for num in numeri:
        if num > 1:
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    break
            else:
                print(num)
                file.write(f"{num}\n")
