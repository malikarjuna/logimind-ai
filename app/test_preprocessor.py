from app.nodes.preprocessor import preprocessor
from app.state import LogisticsState


state: LogisticsState = {
    "user_input": "Why is AWB456 delayed?"
}

result = preprocessor(state)

print(result)