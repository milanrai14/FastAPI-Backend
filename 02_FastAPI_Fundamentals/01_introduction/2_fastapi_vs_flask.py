
# FastAPI vs Flask

# FastAPI:
# - Modern Python web framework
# - Supports asynchronous programming
# - Automatic API documentation
# - Built-in request validation
# - Uses Python type hints

# Flask:
# - Lightweight Python web framework
# - Supports extensions for additional features
# - Does not provide automatic API documentation by default
# - Request validation generally requires additional libraries
# - Suitable for small and flexible web applications


frameworks = {
    "FastAPI": {
        "performance": "High",
        "documentation": "Automatic",
        "validation": "Pydantic",
        "async_support": "Built-in"
    },

    "Flask": {
        "performance": "Depends on implementation",
        "documentation": "Requires extensions",
        "validation": "Requires additional libraries",
        "async_support": "Limited async support"
    }
}

for framework, features in frameworks.items():
    print(f"\n{framework}")

    for feature, value in features.items():
        print(f"{feature}: {value}")
