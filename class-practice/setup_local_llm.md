# Setup Instructions (Using Locally Hosted LLAMA)

1. Create a directory for this activity
      * `mkdir ~/Desktop/local-llm-practice`
5. To host a LLAMA model locally, download the quantized model from Hugging Face.
6. Install Hugging Face Hub:

   ```bash
   cd ~/Desktop/local-llm-practice
   python3 -m venv venv-local-llm
   source venv-local-llm/bin/activate
   # you should now be in a virtual env
   pip3 install huggingface-hub "huggingface-hub[cli]" uvicorn fastapi
   ```

7. Download the model:

   ```bash
   huggingface-cli download TheBloke/Mistral-7B-Instruct-v0.1-GGUF mistral-7b-instruct-v0.1.Q4_K_M.gguf --local-dir . --local-dir-use-symlinks False
   ```

8. Install LLAMA-CPP in one of two ways:
   * First option:

     ```bash
     git clone https://github.com/ggerganov/llama.cpp
     cd llama.cpp
     make
     ```

   * Second option (probably what you want):

     ```bash
     pip install sse-starlette starlette_context pydantic-settings
     pip install llama-cpp-python
     ```

9. Host the model:

   ```bash
   python3 -m llama_cpp.server --model ./mistral-7b-instruct-v0.1.Q4_K_M.gguf --host 0.0.0.0 --port 8000 --n_gpu_layers 0
   ```

10. Start a simple chatbot:
    * Open a new terminal
    * Follow the chatbot [README](local-chatbot/README.md)
    * visit your browser at `localhost:8501`
