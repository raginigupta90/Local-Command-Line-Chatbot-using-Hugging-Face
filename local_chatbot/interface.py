from model_loader import ModelLoader
from chat_memory import ChatMemory

def main():
    # Initialize model and memory
    model = ModelLoader(model_name="gpt2")  # small model
    memory = ChatMemory(window_size=5)

    print("Welcome to the CLI Chatbot! Type '/exit' to quit.")
    
    while True:
        user_input = input("User: ")
        if user_input.strip().lower() == "/exit":
            print("Exiting chatbot. Goodbye!")
            break
        
        # Create prompt from recent memory + current input
        context = memory.get_context()
        prompt = context + f"\nUser: {user_input}\nBot:"
        
        # Generate response
        bot_response = model.generate_response(prompt, max_new_tokens=50)

        
        # Clean up response (remove prompt repetition)
        bot_reply = bot_response[len(prompt):].strip().split("\n")[0]

        print(f"Bot: {bot_reply}")
        
        # Update memory
        memory.add_interaction(user_input, bot_reply)

if __name__ == "__main__":
    main()
