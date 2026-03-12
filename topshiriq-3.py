# def masalan_1(n):
#     if n >=0:
#         return format(n, '-5')
#     else:
#         return format((1 << 10) + n, '-5')
# n = -5
# print(masalan_1(n))   



#
def ajoyib_1(n):
 if n == 0: 
    return 1
 elif n == 1:
    return 1
 dp =[0]*(n+1)
 dp[0]=1
 dp[1] =1
 for i in range(2, n+1):
     dp[i]=dp[i-1]+dp[i-2] 
 return dp[n-1] 
n=int(input("zinopoyalar soni:" ))
print(f'azizni yuqoriga chiqish yo\'llari soni: {ajoyib_1(n)}')   
    
