import cv2 # type: ignore
import base64

from dotenv import load_dotenv # type: ignore

load_dotenv()

def capture_image() -> str:

    for idx in range(4):
        cap = cv2.VideoCapture(idx, cv2.CAP_AVFOUNDATION)
        if cap.isOpened():
            for _ in range(10):
                cap.read()
            ret, frame = cap.read()
            cap.release()

            if not ret:
                continue
            cv2.imwrite('captured_image.jpg', frame)
            ret, buf = cv2.imencode('.jpg', frame)
            if ret:
                return base64.b64encode(buf).decode('utf-8') # pyright: ignore[reportArgumentType]
    raise RuntimeError("No camera found or unable to capture image.")


# capture_image()

from groq import Groq # type: ignore


def analyze_image_with_query(query : str) -> str:

    """
    Expects a string with 'query'.
    Captures the image and sends the query and the image to
    to Groq's vision chat API and returns the analysis.
    """
        
    image_base64 = capture_image()

    if not query or not image_base64:
        return "Error: Missing query or image data"
    
    client = Groq()
    model = "meta-llama/llama-4-maverick-17b-128e-instruct"
    messages =[
        {"role": "user",
         "content": [
             {"type": "text", "text": query},
             {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"}}
         ]
        }
    ]

    chat_completion = client.chat.completions.create(
        model= model,
        messages=messages
    )

    return chat_completion.choices[0].message.content

# query = "how many people do you see?"
# print(analyze_image_with_query(query))