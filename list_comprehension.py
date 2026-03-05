#pythonic list comprehension:

even_numbers = [x for x in range(5) if x % 2 == 0] 
print(even_numbers) #[0, 2, 4]

squares = [x * x for x in range(5)]
print(squares) #[0, 1, 4, 9, 16]

even_squares = [x*x for x in range(5) if x %2 == 0]
print(even_squares) #[0, 4, 16]

#transform lists in dictinaries or sets(conjunto)

square_dict = {x: x * x for x in range(5)}
print(square_dict) #{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

square_set = {x * x for x in [4, 2, 1, -1]}
print(square_set) #{16, 1, 4}

#multiple fors in a list

pairs = [(x,y)
        for x in range(5) 
        for y in range(5)]
print(pairs) #[(0, 0), (0, 1), (0, 2), ..., (4, 2), (4, 3), (4, 4)]

#this for can use values from the lasts 

double_pairs = [(x,y)
                for x in range(5)
                for y in range(x+2, 5)] #range(i,j) produce [(i, i+1, i+2, ..., j-1)]
print(double_pairs) #[(0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (2, 4)]


