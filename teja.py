lt = list(map(int,input().strip().split()))
lt.pop(0)
print(lt)
def distribute_apples(apples):
    total_weight = sum(apples)
    if total_weight % 2 == 0:
        return "Yes"
    else:
        return "No"
result = distribute_apples(lt)
print(result)
