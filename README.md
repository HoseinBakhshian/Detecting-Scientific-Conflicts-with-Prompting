# Detecting-Scientific-Conflicts-with-Prompting

How to use?

1. download and install Ollama from here
   https://ollama.com/download
2. check the installation with this command
   ollama --version
3. Download a model (in my case the following model)
   ollama pull llama3.2:3b
4. check the available models with this command
   ollama list
5. run the model with this command
   ollama run llama3.2:3b
6. in normal situation it should work but I was getting error in this step
   my only solution was running the model on CPU instead of GPU with the following commands.
   1. Quit Ollama completely from the system tray (near the Windows clock).
   2. Open PowerShell.
   3. Run:
      1. $env:OLLAMA_LLM_LIBRARY="cpu_avx2"
      2. ollama serve
    4. do not close the PowerShell
8. try to run the model again
   ollama run llama3.2:3b
9. Open your VSCode terminal and run this code
    pip install ollama
10. run the python file with this command
    python ollama_execution.py 
