import json
from pathlib import Path

from classifier_model.inference import process_id


class HFExtractor:

    def __init__(
        self,
        save_json=False,
        verbose=False,
    ):
        self.save_json = save_json
        self.verbose = verbose

    def extract(
        self,
        image_path,
        output_json=None,
    ):

        result = process_id(

            image_path=image_path,

            save_json=self.save_json,

            output_json=output_json,

            verbose=self.verbose,

        )

        return result