from agent.stem import Agent

def main():
    newAgent = Agent()
    userinput = input("Enter query/response (n to stop): ")
    while (userinput != "n"):
        newAgent.run(userMessage=userinput)
        userinput = input("Enter query/response (n to stop): ")
    print("Thank you for using the job application agent")

if __name__ == "__main__":
    main()