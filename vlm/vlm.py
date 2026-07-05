import base64
import json
import logging
import time
from pathlib import Path
from vlm.registry import VLM_REGISTRY

from config import (
    client,
    DEFAULT_VLM,
    TEMPERATURE,
    MAX_TOKENS,
)

logger = logging.getLogger(__name__)


class VisionLLM:

    def __init__(
        self,
        model: str = DEFAULT_VLM,
        retries: int = 2,
    ):
        self.model = model
        self.retries = retries

    def _encode_image(
        self,
        image_path: str,
    ):

        with open(image_path, "rb") as image:

            return base64.b64encode(
                image.read()
            ).decode("utf-8")
        
    def _validate(self, config, result): 
        schema = config["schema"] 
        validator = config["validator"] 
        validated = schema.model_validate(result) 
        validated = validated.model_dump() 
        return validator(validated)

    def ask(
        self,
        image_path: str,
        task: str,
    ):
        config = VLM_REGISTRY[task]

        user_prompt = "Analyze this image."

        system_prompt = config["prompt"].read_text(
            encoding="utf-8"
        )

        image = self._encode_image(
            image_path
        )

        last_error = None

        for attempt in range(
            self.retries + 1
        ):

            start = time.time()

            try:

                response = client.chat.completions.create(

                    model=self.model,

                    temperature=TEMPERATURE,

                    max_tokens=MAX_TOKENS,

                    messages=[

                        {
                            "role": "system",
                            "content": system_prompt,
                        },

                        {
                            "role": "user",
                            "content": [

                                {
                                    "type": "text",
                                    "text": user_prompt,
                                },

                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:image/jpeg;base64,{image}"
                                    },
                                },
                            ],
                        },
                    ],
                )

                raw = response.choices[
                    0
                ].message.content

                result = json.loads(raw)

                validated = self._validate(config, result)

                elapsed = round(
                    time.time() - start,
                    2,
                )

                logger.info(
                    f"VLM | {self.model} | {elapsed}s"
                )

                return {

                    "success": True,

                    "result": validated,

                    "image_path": image_path,

                    "raw_response": raw,

                    "model": self.model,

                    "attempts": attempt + 1,

                    "time_taken": elapsed,
                }

            except Exception as e:

                logger.error(str(e))

                last_error = e

        return {

            "success": False,

            "result": None,

            "raw_response": None,

            "model": self.model,

            "attempts": self.retries + 1,

            "time_taken": None,

            "error": str(last_error),
        }