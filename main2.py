def split_pattern(s):
    result = [];
    i=0
    n=len(s)
    count=1
    while i<n:
        if i+1<n and s[i]==s[i+1]:
            count+=1
        else:
            result.append((s[i],count))
            count=1
        i+=1
    return result