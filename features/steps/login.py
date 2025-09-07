from behave import *
import main

output = None

@given("the user is in the program")
def step_impl(context):
   main.errorCount = 0
   assert main.database is not None, "Program failed to start"

@when("the user inputs a valid username and password")
def step_impl(context):
   global output
   output = main.attemptLogin(*main.database.getValidLogin())

@when("the user inputs a valid username and invalid password")
def step_impl(context):
   global output
   username, password = main.database.getValidLogin()
   password += '!'
   output = main.attemptLogin(username, password)

@when("the user inputs an invalid login {count:d} times")
def step_impl(context, count):
   global output
   username, password = main.database.getValidLogin()
   username += '!'
   password += '!'
   for i in range(count):
      output = main.attemptLogin(username, password)

@then("the program will output the \"{messageName}\" message")
def step_impl(context, messageName):
   if messageName == "successful login":
      assert output == main.SUCCESS_MESSAGE, "Improper message displayed"
   elif messageName == "invalid login":
      assert output == main.INVALID_MESSAGE, "Improper message displayed"
   elif messageName == "too many attempts":
      assert output == main.OVERLOAD_MESSAGE, "Improper message displayed"

