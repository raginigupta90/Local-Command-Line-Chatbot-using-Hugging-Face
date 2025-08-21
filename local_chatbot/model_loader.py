from transformers import pipeline

class ModelLoader:
    def __init__(self, model_name="google/flan-t5-small"):
        """
        Load a small model for Q&A
        """
        print("Loading model...")
        self.qa_pipeline = pipeline("text2text-generation", model=model_name)
        print("Model loaded successfully!")

    def generate_response(self, prompt, max_new_tokens=50):
        """
        Generate response using a Q&A style model
        """
        response = self.qa_pipeline(
            prompt,
            max_new_tokens=max_new_tokens,
        )
        return response[0]['generated_text']



