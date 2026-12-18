# #
# #
# #
# # ai_response = {
# #     "status": "success",
# #     "usage": {
# #         "prompt_tokens": 45,
# #         "completion_tokens": 120
# #     },
# #     "choices": [
# #         {
# #             "index": 0,
# #             "message": {
# #                 "role": "assistant",
# #                 "content": "Django is a high-level Python web framework."
# #             }
# #         }
# #     ]
# # }
# #
# # result = ai_response.get("choices", [])
# #
# # if len(result) > 0:
# #     content = result[0]["message"]["content"]
# #     print(content)
# # else:
# #     # Notice the indentation here!
# #     print("Warning: No choices returned by AI")
# #
# #
# #
# #
#
# # chat_history = [
# #     {"role": "user", "message": "Hi, how do I use Django?"},
# #     {"role": "assistant", "message": "Django is a Python web framework."},
# #     {"role": "user", "message": "Can you give me an example?"},
# #     {"role": "assistant", "message": "Sure, here is a view..."}
# # ]
# #
# # result = []
# #
# # for message in chat_history:
# #     if message["role"] == "user":
# #         result.append(message["message"])
# #
# #         print(result)
#
#
# # messy_data = [
# #     {"role": "user", "message": "Hello!"},
# #     {"role": "user"}, # Oops! "message" key is completely missing here
# #     {"role": "user", "message": "Are you there?"}
# # ]
# #
# #
# # result = []
# #
# # for data in messy_data:
# #     if data.get("role") == "user":
# #         if data.get("message") is not None and data.get("message") != "":
# #             result.append(data.get("message"))
# # print(result)
#
#
#
# # session_data = {
# #     "session_id": "sess_9921",
# #     "user_info": {
# #         "name": "Ankit",
# #         "is_active": True
# #     },
# #     "conversation": [
# #         {"sender": "user", "text": "Can you write a Django query?"},
# #         {"sender": "assistant", "tools_used": ["django_orm"], "text": "Sure, here is your query."},
# #         {"sender": "user", "text": "Thanks!"},
# #         {"sender": "assistant", "tools_used": [], "text": "You're welcome! Let me know if you need anything else."},
# #         {"sender": "system_alert"} # Oops! Yahan na 'sender' assistant hai, na 'text' key hai.
# #     ]
# # }
# # Aapka Mission:
# # Ek aisi Python script likhni hai jo:
# #
# # session_data ke andar "conversation" list tak safely pahuche.
# #
# # Har ek message ko loop kare.
# #
# # Sirf un messages ka "text" extract kare jahan sender "assistant" ho, aur sath hi ye bhi check kare ki assistant ne koi tool use kiya ho (matlab "tools_used" list khali nahi honi chahiye, len(tools_used) > 0).
# #
# # Saare matched text ko ek nayi result list mein append karke print kare.
#
#
# # result = []
# #
# # conversational_data = session_data.get("conversation", [])
# #
# # for message in conversational_data:
# #     if message.get("sender") == "assistant" and message.get("tools_used"):
# #         result.append(message.get("text"))
# #
# #     else:
# #        print("No tool used")
# # print(result)
#
#
# # session_data = {
# #     "session_id": "sess_9921",
# #     "conversation": [
# #         {"sender": "user", "text": "Can you write a Django query?"},
# #         {"sender": "assistant", "tools_used": ["django_orm"], "text": "Sure, here is your query."},
# #         {"sender": "assistant", "tools_used": [], "text": "No tool used here."}
# #     ]
# # }
# #
# #
# # # 1. Function Define kiya
# # def extract_assistant_tools(session_dict):
# #     tools_result = []
# #
# #     # Safely conversation list nikaali (.get use karke)
# #     conversations = session_dict.get("conversation", [])
# #
# #     for message in conversations:
# #         if message.get("sender") == "assistant" and message.get("tools_used"):
# #             tools_result.append(message.get("tools_used"))
# #
# #     # 2. Result ko baahar bhejne ke liye 'return' zaroori hai!
# #     return tools_result
# #
# #
# # # Function ko call karke result variable mein store kiya
# # final_output = extract_assistant_tools(session_data)
# # print(final_output)
#
#
# # chat_history = [
# #     {"sender": "user", "text": "Hi, how do I set up Django?"},
# #     {"sender": "assistant", "text": "First, install it."},
# #     {"sender": "user", "text": "Got it!"}
# # ]
# #
# #
# # def filter_chat(chat_data, target_sender):
# #     result = []
# #
# #     for chat in chat_data:
# #         if chat.get("sender") == target_sender:
# #             result.append(chat.get("text"))
# #         else:
# #             print("targer sender not matched")
# #
# #
# #     return result
# #
# #
# #
# # text = filter_chat(chat_history, "assistant")
# # print(text)
#
#
# def factorial_num(n):
#     if n < 0:
#         raise ValueError("n must be non-negative")
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#
#     print(result)
#
#
#
#
#
#
# # Example usage
# n = int(input("Enter a number: "))
# answer = factorial_num(n)     # 4 goes into 'n' inside function -> returns 24 -> saved in 'answer'
# print(answer)