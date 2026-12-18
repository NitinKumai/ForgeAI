from src.tools.calculator import calculate
from src.tools.csv_lookup import lookup_csv, search_csv
from src.tools.current_date import get_current_date
from src.tools.weather import get_weather
TOOL_REGISTRY = {
    "calculator": {
        "name": "calculator",
        "description": (
            "Performs safe mathematical calculations."
        ),
        "function": calculate,
    },
    "csv_lookup": {
        "name": "csv_lookup",
        "description": (
            "Searches structured CSV catalogue data."
        ),
        "function": lookup_csv,
    },
    "csv_search": {
        "name": "csv_search",
        "description": (
            "Searches all fields in a CSV file."
        ),
        "function": search_csv,
    },
    "current_date": {
        "name": "current_date",
        "description": (
            "Returns the current calendar date."
        ),
        "function": get_current_date,
    },
    "public_weather": {
        "name": "public_weather",
        "description": (
            "Retrieves current weather from Open-Meteo."
        ),
        "function": get_weather,
    },
}
def get_available_tools() -> list[dict]:
    return [
        {
            "name": tool["name"],
            "description": tool["description"],
        }
        for tool in TOOL_REGISTRY.values()
    ]
def get_tool(tool_name: str) -> dict:
    if tool_name not in TOOL_REGISTRY:
        raise KeyError(
            f"Unknown tool: {tool_name}"
        )
    return TOOL_REGISTRY[tool_name]
def select_tools(tool_names: list[str]) -> dict:
    return {
        name: get_tool(name)
        for name in tool_names
        if name in TOOL_REGISTRY
    }
