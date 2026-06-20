try:
    m=int(input("输入m:"))
    n=int(input("输入n:"))
    if m<n:
       m,n=n,m
    t=m%n
    while t!=0:
        m,n=n,m%n
        t=m%n
    print(n)
except Exception as e:
    print(e.args)
    print(str(e))
    print(repr(e))