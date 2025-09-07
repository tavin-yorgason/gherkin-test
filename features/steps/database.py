
class Database:
   def __init__(self):
      self.logins = {
         "gavinator": "ep1cG4mer#",
         "BOBBYboy": "Chedda!Muncha96"
      }

   def isValidLogin(self, username: str, password: str) -> bool:
      isValidUsername = username in self.logins
      return isValidUsername and self.logins[username] == password

   def getValidLogin(self) -> (str, str):
      username = list(self.logins.keys())[0]
      password = self.logins[username]
      return (username, password)

