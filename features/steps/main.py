from database import Database

SUCCESS_MESSAGE = "Successfully logged in!"
INVALID_MESSAGE = "Invalid username or password."
OVERLOAD_MESSAGE = "Too many attempts. Try again later."
database = Database()
errorCount = 0

def main():
   username = input("Enter your username: ")
   password = input("Enter your password: ")
   while attemptLogin(username, password) != SUCCESS_MESSAGE:
      username = input("Enter your username: ")
      password = input("Enter your password: ")


def attemptLogin(username: str, password: str) -> str:
   global errorCount

   if errorCount >= 5:
      print(OVERLOAD_MESSAGE)
      return OVERLOAD_MESSAGE

   if not database.isValidLogin(username, password):
      errorCount += 1
      
      print(INVALID_MESSAGE)
      return INVALID_MESSAGE
  
   print(SUCCESS_MESSAGE)
   return SUCCESS_MESSAGE

if __name__ == "__main__":
   main()

