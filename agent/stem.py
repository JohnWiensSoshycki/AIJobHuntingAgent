from .brain import Brain, BrainResponse, BrainResponseType
from .purpose import getPurpose
import json
from .tools.read_resume import read_resume
from .tools.search_jobs import search_jobs
from .res.jobClass import JobPosting, JobManager




class Agent:
    def __init__(self):
        self.brain = Brain()
        self.purpose = getPurpose()
        self.messages = self.purpose.copy()
        self.loadedResume = None
        self.retryMessage = None
        self.jobManager = JobManager()


    


    def toolResponse(self, response: BrainResponse) :
        if (response.tool == None):
            raise ValueError(f"Tool is none")
        result="No result, invalid tool call made.  Valid tools include search_jobs, score_resume and read_resume"

        assistant_message = {
            "type": response.type.value,
            "message": response.message,
            "tool": response.tool,
            "parameters": response.parameters
        }

        self.messages.append({
            "role": "assistant",
            "content": json.dumps(assistant_message)
        })


        match response.tool:
            case "search_jobs":
                print("Searching Jobs... ")
                result = search_jobs(response.parameters)

            case "score_resume":
                print("Scoring resume...")
                result = "call scoreresume tool"

            case "read_resume":
                print("Reading resume..")
                result = read_resume(response.parameters)

            case _:
                raise ValueError(f"Unknown tool: {response.tool}")

        self.messages.append({"role" : "tool", "content" : json.dumps({
                                    "tool" : response.tool, "result" : result })})
        return result






    def run(self, userMessage):
        self.messages.append({"role": "user", "content": userMessage})
        print("Preparing to think...\n")
        errorAttempts = 1
        while True:
            if errorAttempts == 0:
                fullResponse = self.brain.think(self.retryMessage, '3m')
            else:
                fullResponse = self.brain.think(self.messages, '3m')
            response = fullResponse["mainResponse"]
            error = fullResponse["error"]
            print("Brain Responding!\n")



            print("\n\n***Debugging Block***")
            print("if you ar reading this then the response has been commented out")
            #print(response)
            print("\n\n\n")


            if (response.type == BrainResponseType.TOOL):
                print("Response of type tool detected\n")
                self.toolResponse(response=response)
          

            elif (response.type == BrainResponseType.FINAL):
                print(response.message)
                return
            
            elif (response.type == BrainResponseType.ERROR):
                print("Error: " + response.message)
                if (errorAttempts > 0):
                    errorAttempts-=1
                    self.retryMessage = self.messages.copy()
                    self.retryMessage.append({
                        "role": "user",
                        "content":
                        f"""
                        Your previous response was not valid JSON.

                        The Error made was:
                        {error}

                        Respond again.

                        Return ONLY valid JSON.
                        Do not include markdown.
                        Do not include explanations.
                        """
                            })
                    continue
                else:
                    return

            else:
                print("Something went wrong, response type not expected. ")

 




 
