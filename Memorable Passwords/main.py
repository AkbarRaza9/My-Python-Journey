

SECURE = (('s', '$'), ('and', '&'), ('a', '@'), ('o', '0'), ('i', '1'))


def SecurePassword(password):
  for a,b in SECURE:
    password = password.replace(a,b)
  return password  



if __name__== "__main__":
  password = input("Enter your Password")
  password = SecurePassword(password)
  print(f"Your secure password is {password}")
