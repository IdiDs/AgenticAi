from dotenv import load_dotenv #load these variables
import os # import environment variables


def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OLLAMA_HOST"))

if __name__ == "__main__":
    main()
