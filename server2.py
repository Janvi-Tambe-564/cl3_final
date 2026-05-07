# import Pyro4

# @Pyro4.expose
# class StringConcatenator(object):
#     def concatenate(self, str1, str2):
#         return str1 + str2

# daemon = Pyro4.Daemon()                # make a Pyro daemon
# uri = daemon.register(StringConcatenator) # register the object

# print("Server URI:", uri)              # Print URI so client knows where to connect
# daemon.requestLoop()                   # start the event loop


import Pyro4

@Pyro4.expose
class StringConcatenator(object):
    def concatenate(self, s1, s2):
        return s1+s2

daemon=Pyro4.Daemon()
uri=daemon.register(StringConcatenator)

print("Service Uri : ", uri)
daemon.requestLoop()

