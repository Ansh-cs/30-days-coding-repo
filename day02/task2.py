def results(list):
    
    total = sum(list)
    average = total / len(list)
    largest = max(list)
    con = [num for num in list if num>50]

    return total, average, largest, len(con)

l1 = [56,67,34,25,87,12,54,39,19,95]
l2 = [63,25,17,38,95,35,95,23,64,88]
l3 = []

tune = [l1,l2,l3]
for i in tune:
    if len(i) == 0:
        print("list is empty")
        continue
    t,a,l,c = results(i)
    print(f"for {l1}\n total score = {t}\n average of score = {a}\n largest score = {l}\n number of scores greater than 50 = {c}\n\n")

# for handling the empty list i checked if list is empty or not through if statement and if the list is found empty then i print that "list is empty" and continued without printing any values

