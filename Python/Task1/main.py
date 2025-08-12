x=input("Enter you name : ")
print (f"Hello {x}, welcome to the chatbot! \n")
print("For mathethematical operations, press '1'2")
print("For any other question, press '2'\n")


response ={
    "hello" : 'Hi there !\n',
    "how are you" : "I'm fine, thank you\n",
    "what's your name" : "My name is chatbot\n"
}




choice = input("Enter your choice :")
if choice == '1':
    print ("Do you want 'Addition' or 'Subtraction' ?")
    print("Press '1' for Addition")
    print("Press '2' for Subtraction")
    operation = input("Enter your choice : ")
    if operation == '1' :
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : "))
        print("Result = ",num1+num2)
    elif operation == '2':
        num1 = int(input("Enter first number : "))
        num2 = int(input("Enter second number : ")) 
        print("Result = ",num1-num2)
    else :
        print("Invalid choice !\n")

elif choice == '2' :
    question = input("\nEnter your question : \n")
    if question == "hello" :
        print(response["hello"])
    elif question == "how are you" :
        print(response["how are you"])
    elif question == "what's your name" :
        print(response["what's your name"])
    else :
        print("Sorry i don't know this question !")
        




