def calculate(

    quality,

    classifier,

    extraction,

    matching,

):

    return round(

        0.25 * quality
        + 0.25 * classifier
        + 0.25 * extraction
        + 0.25 * matching,

        2,

    )