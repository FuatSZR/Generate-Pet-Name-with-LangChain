from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


from dotenv import load_dotenv
load_dotenv() # Used for load OPENAI_API_KEY from .env file


def generate_pet_name(animal_type, pet_color):
    llm = OpenAI(temperature=0.7)
    
    prompt = PromptTemplate(
        input_variables=['animal_type', 'pet_color'],
        template="I have a pet that is a {animal_type} with {pet_color} color. Suggest 5 cute names for my pet."
    )
    
    name_chain = prompt | llm | StrOutputParser()
    response = name_chain.invoke({"animal_type":animal_type, "pet_color":pet_color})

    return response.strip()

if __name__ == "__main__":
    print(generate_pet_name("dog", "brown"))