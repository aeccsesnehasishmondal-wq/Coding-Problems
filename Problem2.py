def min_operations_to_equal(A, K):
    n = len(A)
    
    for i in range(n):
        if (A[i] - A[0]) % K != 0:
            return -1
    
    B = [(A[i] - A[0]) // K for i in range(n)]
    
    B.sort()
    median = B[n // 2]
    
    operations = sum(abs(x - median) for x in B)
    
    return operations


n = int(input())
A = list(map(int, input().split()))
K = int(input())

print(min_operations_to_equal(A, K))
