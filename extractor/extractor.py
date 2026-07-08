import json
import logging
import time
from pathlib import Path
from extractor.registry import DOCUMENT_REGISTRY

from config import (
    client,
    DEFAULT_MODEL,
    PROMPT_DIR,
    TEMPERATURE,
    MAX_TOKENS,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


class DocumentExtractor:

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        retries: int = 2,
    ):
        self.model = model
        self.retries = retries

    def _load_prompt(self, document_type: str):

        prompt_path = Path(PROMPT_DIR) / f"{document_type}.txt"

        if not prompt_path.exists():
            raise FileNotFoundError(
                f"Prompt not found: {prompt_path}"
            )

        return prompt_path.read_text(
            encoding="utf-8"
        )
    
    def _validate(self, config, result):

        schema = config["schema"]
        validator = config["validator"]

        validated = schema.model_validate(result)
        validated = validated.model_dump()

        return validator(validated)

    def extract(
        self,
        document_type: str,
        ocr_text: str,
    ):

        config = DOCUMENT_REGISTRY[document_type]

        prompt = config["prompt"].read_text(
            encoding="utf-8"
        )

        print(f"RAW TEXT: {ocr_text}")

        user_prompt = f"""
        OCR TEXT

        {ocr_text}
        """

        last_error = None

        for attempt in range(self.retries + 1):

            start = time.time()

            try:

                response = client.chat.completions.create(

                    model=self.model,

                    temperature=TEMPERATURE,

                    max_tokens=MAX_TOKENS,

                    messages=[
                        {
                            "role": "system",
                            "content": prompt,
                        },
                        {
                            "role": "user",
                            "content": user_prompt,
                        },
                    ],
                )

                print(f"Raw model response: {response}")
                message = response.choices[0].message
                print(f"Model response: {message.content}")
                raw_response = message.content

                if raw_response is None:
                    raise ValueError("Model returned empty response.")

                result = json.loads(raw_response)

                validated = self._validate(config, result)

                elapsed = round(
                    time.time() - start,
                    2,
                )

                logger.info(
                    f"{document_type} extracted in {elapsed}s"
                )

                return {
                    "success": True,
                    "document_type": document_type,
                    "model": self.model,
                    "result": validated,
                    "raw_response": raw_response,
                    "time_taken": elapsed,
                }

            except json.JSONDecodeError as e:

                logger.warning(
                    f"Invalid JSON (Attempt {attempt+1})"
                )

                last_error = e

            except Exception as e:

                logger.error(str(e))

                last_error = e

        return {
            "success": False,
            "document_type": document_type,
            "result": None,
            "raw_response": None,
            "time_taken": None,
            "error": str(last_error),
        }