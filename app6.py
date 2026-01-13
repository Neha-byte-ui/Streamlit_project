import google.generativeai as genai
 
genai.configure(api_key="AIzaSyC8iDgpxGANAPoiSquGcULEzIw1tNwxYHY")
for m in genai.list_models():
    print(m.name)