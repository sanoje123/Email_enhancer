from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # This loads variables from .env into os.environ

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

#Define the grounding tool
grounding_tool = types.Tool(
    google_search=types.GoogleSearch()
)
# Configure generation settings
config = types.GenerateContentConfig(
    tools=[grounding_tool]
)

# Make the request
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="List me all the onstoitutes that use Omics in their name.",
    config=config,
)

# Print the grounded response
print(response.text)