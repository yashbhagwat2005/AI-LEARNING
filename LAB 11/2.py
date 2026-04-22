letters = ['s','e','n','d','m','o','r','y']

digits = list(range(10))

def is_valid(assign):
    if len(set(assign.values())) < len(assign):
        return False

    if 's' in assign and assign['s'] == 0:
        return False
    if 'm' in assign and assign['m'] == 0:
        return False

    if len(assign) == 8:
        s = assign['s']
        e = assign['e']
        n = assign['n']
        d = assign['d']
        m = assign['m']
        o = assign['o']
        r = assign['r']
        y = assign['y']

        send = 1000*s + 100*e + 10*n + d
        more = 1000*m + 100*o + 10*r + e
        money = 10000*m + 1000*o + 100*n + 10*e + y

        return send + more == money

    return True


def backtrack(assign):
    if len(assign) == len(letters):
        return assign

    var = next(l for l in letters if l not in assign)

    for val in digits:
        assign[var] = val

        if is_valid(assign):
            result = backtrack(assign)
            if result:
                return result

        del assign[var]

    return None


result = backtrack({})

print(result)

if result:
    s,e,n,d = result['s'],result['e'],result['n'],result['d']
    m,o,r,y = result['m'],result['o'],result['r'],result['y']

    send = 1000*s + 100*e + 10*n + d
    more = 1000*m + 100*o + 10*r + e
    money = 10000*m + 1000*o + 100*n + 10*e + y

    print("send =", send)
    print("more =", more)
    print("money =", money)