def gcd(m, n):
  if n==0:
    return m
  elif n != 0:
    return gcd(n, m%n)

def fraction(m, n, x, y):
  m, n, x, y = int(m), int(n), int(x), int(y)
  #分數相加
  numerator = m*y + x*n
  denominator = n*y
  #最大公因數
  greatestCommon = gcd(numerator, denominator)

  return int(numerator/greatestCommon), int(denominator/greatestCommon)
  
m, n = input("輸入第一個分數的分子分母：").split(",")
x, y = input("輸入第二個分數的分子分母：").split(",")

a, b = fraction(m, n, x, y)
print("{}/{} + {}/{} = {}/{}".format(m, n, x, y, a, b))
