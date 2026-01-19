import sys

def simp(p, r, t):
    return (p * r * t) / 100
def comp(p, r, t):
    return p*((1+r/100)**t)

if __name__ == "__main__":
    try:
        p = float(sys.argv[1])
        r = float(sys.argv[2])
        t = float(sys.argv[3])
    except IndexError:
        p = float(input("Enter principal: "))
        r = float(input("Enter rate: "))
        t = float(input("Enter time: "))
    except ValueError:
        print("Please enter valid numbers.")
        sys.exit(1)

    print("Simple Interest:", simp(p, r, t))
    print("compound Interest:", comp(p, r, t))
