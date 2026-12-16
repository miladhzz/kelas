class Game:
  def __init__(self, name):
    self.name = name
    self.__health = 100
    self._test = 1000

  def action(self, a):
    self.__health -= a

  def die(self):
    if self.__health == 0:
      print("die")


person1 = Game("ali")
print(person1.name)
print(person1._test)
person1.die()
