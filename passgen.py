import sys, string, secrets
L = int(sys.argv[1]) if len(sys.argv)>1 else 12
N = int(sys.argv[2]) if len(sys.argv)>2 else 1
alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
for _ in range(N):
    print(''.join(secrets.choice(alphabet) for _ in range(L)))
