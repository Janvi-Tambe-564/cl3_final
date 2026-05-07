# import Pyro4

# uri = input("Enter Server URI: ").strip()
# concatenator = Pyro4.Proxy(uri)          # connect to the remote object

# s1 = input("Enter first string: ")
# s2 = input("Enter second string: ")

# result = concatenator.concatenate(s1, s2)
# print("Concatenated Result:", result)

import Pyro4

uri=input("Enter Service uri: ").strip()
concatenator=Pyro4.Proxy(uri)

s1=input("Enter string one:")
s2=input("ENter s2:")

result=concatenator.concatenate(s1,s2)
print("Concatenated result: ", result)