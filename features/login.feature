Feature: User login

   Scenario: User inputs valid username and password
      Given the user is in the program
      When the user inputs a valid username and password
      Then the program will output the "successful login" message

   Scenario: User inputs valid username and invalid password
      Given the user is in the program
      When the user inputs a valid username and invalid password
      Then the program will output the "invalid login" message
   
   Scenario: User inputs an invalid login too many times
      Given the user is in the program
      When the user inputs an invalid login 7 times
      Then the program will output the "too many attempts" message

   Scenario: User inputs valid credentials after too many attempts
      Given the user is in the program
      When the user inputs an invalid login 7 times
      And the user inputs a valid username and password
      Then the program will output the "too many attempts" message

