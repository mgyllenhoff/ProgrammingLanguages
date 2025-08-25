# Parent method
class fruit:
    def printProduce(self):
        print("Print produce method")
        return

# Child methods
class apple(fruit):
    def printProduce(self):
        print("You have an apple")
        return
class banana(fruit):
    def printProduce(self):
        print("You have a banana")
        return

# Create instances
parentObject = fruit()
childObect = [apple(), banana()]

# Show dynamic binding
parentObject.printProduce()
for child in childObect:
    child.printProduce()