import google.generativeai as genai

genai.configure(api_key="AIzaSyCo3mmuA7VrG53cf5ydsjG6ExND9rCaie8")

for m in genai.list_models():
    print(m.name)