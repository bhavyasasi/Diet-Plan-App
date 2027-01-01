#install - pip install google-genai
#prmpt enginnering :
# role,context,task,constraints,response

from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
def scan_image(image):
    if not image:
        return {"msg":"image not avilable"}
    # image covert to bytes for give gemini
    image_bytes=image.read()
    mime_type=image.content_type # image/jpg image/png

    #connect project to gemini:

    client =genai.Client(api_key=GEMINI_API_KEY)
    print(client)

    prompt="""
     "You are a clinical nutritionist. Identify the food in the image, estimate the "
     "average calories, and determine the meal_type (breakfast, lunch, snack, or dinner) "
     "based on standard consumption patterns."
    Nutrition values must be estimates.
    If the image is not identifiable as food,
    do not invent nutrition information.
    """

    # fun to genereate response by gemini:
    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            prompt,
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=mime_type

            )
            
        ],
        config=types.GenerateContentConfig(
            system_instruction="You are a clinical nutritionist.return only JSON type",
            response_mime_type="application/json",
            response_schema={
                "type":"OBJECT",
                "properties":{
                    "food_name":{"type":"STRING"},
                    "meal_type":{"type":"STRING"},
                    "calorie":{"type":"NUMBER"}
                }
            }
        )

    )
    print(response.parsed)
    #covert to python object by using parsed
    return response.parsed


def generate_diet_plan(age,gender,weight,goal,target_weight,duration):
    client =genai.Client(api_key=GEMINI_API_KEY)
    print(client)
    # fun to genereate response by gemini:
    prompt =f"""You are a clinical nutritionist.Generate a kerala style diet plan.
    user :{gender},{age}yrs,{weight}, kg.
    target :{goal}to{target_weight}in{duration} month.
    """


    # fun to genereate response by gemini:
    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt],
        config=types.GenerateContentConfig(
            system_instruction="You are a clinical nutritionist.return only JSON type",
            response_mime_type="application/json",
            response_schema={
                "type":"OBJECT",
                "properties":{
                    "Daily_calorie":{"type":"Number"},
                    "Diet_plan":{"type":"Array",
                        "items":{"type":"OBJECT",
                                "properties":{
                                    "week_day":{"type":"STRING"},
                                    "meal":{"type":"Array",
                                            "items":{"type":"STRING"}}
                             }}}

                        
                    
                }
            }
        )
    )
    print(response.parsed)
#covert to python object by using parsed
    return response.parsed
            
    
        