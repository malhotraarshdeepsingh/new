import math

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
)


class Metrics:

    @staticmethod
    def binary(
        y_true,
        y_pred,
    ):

        return {

            "accuracy": round(
                accuracy_score(
                    y_true,
                    y_pred,
                ) * 100,
                2,
            ),

            "precision": round(
                precision_score(
                    y_true,
                    y_pred,
                    zero_division=0,
                ) * 100,
                2,
            ),

            "recall": round(
                recall_score(
                    y_true,
                    y_pred,
                    zero_division=0,
                ) * 100,
                2,
            ),

            "f1": round(
                f1_score(
                    y_true,
                    y_pred,
                    zero_division=0,
                ) * 100,
                2,
            ),
        }

    @staticmethod
    def multiclass(
        y_true,
        y_pred,
    ):

        return {

            "accuracy": round(
                accuracy_score(
                    y_true,
                    y_pred,
                ) * 100,
                2,
            ),

            "precision": round(
                precision_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0,
                ) * 100,
                2,
            ),

            "recall": round(
                recall_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0,
                ) * 100,
                2,
            ),

            "f1": round(
                f1_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0,
                ) * 100,
                2,
            ),
        }

    @staticmethod
    def score(
        y_true,
        y_pred,
    ):

        mae = mean_absolute_error(
            y_true,
            y_pred,
        )

        rmse = math.sqrt(
            mean_squared_error(
                y_true,
                y_pred,
            )
        )

        return {

            "mae": round(
                mae,
                2,
            ),

            "rmse": round(
                rmse,
                2,
            ),
        }

    @staticmethod
    def latency(
        times,
    ):

        if len(times) == 0:

            return {

                "average": 0,

                "minimum": 0,

                "maximum": 0,

            }

        return {

            "average": round(
                float(times.mean()),
                2,
            ),

            "minimum": round(
                float(times.min()),
                2,
            ),

            "maximum": round(
                float(times.max()),
                2,
            ),

        }