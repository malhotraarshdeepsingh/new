from vlm import VisionLLM

vlm = VisionLLM()

result = vlm.ask(

    image_path="samples/pan.jpg",

    task="classification",

)

print(result)