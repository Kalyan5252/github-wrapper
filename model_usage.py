from github_models_wrapper import GitHubModelsChat
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GITHUB_TOKEN")
# print(api_key)

chat = GitHubModelsChat(api_key=api_key)


# ------------------------------------------------

# CASUAL GENERATION OF RESPONSE

prompt = "You are professional at writing cipher queries for Neo4j Graph database. Now we have parties and towers then you need to write a cipher query to retrieve common parties of 2 towers t1 and t2"

response = chat.invoke(prompt)
print(response.content)

# ------------------------------------------------




# ------------------------------------------------

# STREAM GENERATION OF RESPONSE


# prompt = "Summarize the benefits of streaming responses."
# parts = []
# for chunk in chat.stream(prompt):
#     print(chunk.content,end=' ')
#     parts.append(chunk.content or "")
# final_text = "".join(parts)
# print(final_text)


# ------------------------------------------------
