
# import random

# def simulate(n, algo):
#     servers = [0, 0, 0]  # loads of 3 servers
#     i = 0

#     for r in range(1, n+1):
#         if algo == "rr":
#             s = i
#             i = (i + 1) % 3
#         elif algo == "rand":
#             s = random.randint(0, 2)
#         else:  # least connections
#             s = servers.index(min(servers))

#         servers[s] += 1
#         print(f"Req {r} -> Server {s+1}")

#         if random.choice([0,1]):
#             servers[s] = max(0, servers[s]-1)

#     print("\nFinal Load:", servers)

# # Main
# c = input("1.Round robin 2.Random 3.Least: ")
# simulate(10, "rr" if c=="1" else "rand" if c=="2" else "least")

import random

def simulate(n, algo):
	servers=[0,0,0]
	i=0
	for r in range(1,n+1):
		if algo=="rr":
			s=i
			i=(i+1)%3
		elif algo=="rand":
			s= random.randint(0,2)
		else:
			s=servers.index(min(servers))
		servers[s]+=1
		print(f"Req{r} -> Server {s+1}")

		if random.choice([0,1]):
			servers[s] = max(0, servers[s]-1)
	print("Final Laod:",servers)

print(simulate(5,'rr'))
print(simulate(5,'rand'))
print(simulate(5,''))