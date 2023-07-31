def main():
    t = int(input())
    while t:
        t -= 1
        n = int(input())
        c = list(map(int, input().split()))
        h = list(map(int, input().split()))
        k = int(input())
        mp = {}
        for i in range(n):
            if h[i] in mp:
                mp[h[i]] = max(mp[h[i]], c[i])
            else:
                mp[h[i]] = c[i]
        if len(mp) < k:
            print(-1)
            return
        creativity = [mp[i] for i in mp]
        creativity.sort(reverse=True)
        ans = sum(creativity[:k])
        print(ans)
main()
