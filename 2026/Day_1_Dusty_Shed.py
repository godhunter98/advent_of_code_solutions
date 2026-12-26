import sys

id_num = sys.stdin.read().splitlines()
counts = {}

for i in id_num:
    i = int(i)
    if i in counts:
        counts[i]+=1
    else:
        counts[i]=1

# part -1 most common
sorted_counts = dict(sorted(counts.items(), key = lambda item: item[1],reverse=True))
all_product = list(sorted_counts.keys())
top_3_p = all_product[0] * all_product[1] * all_product[2]
print(top_3_p)

# part -2 least common
bot_3_p = all_product[-1] * all_product[-2] * all_product[-3]
print(bot_3_p)
