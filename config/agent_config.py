def get_agent_config():
    return {
        "device": {
            "platform": "android",
            "adb_path": "adb",  # or full path if needed
        },
        "llm": {
            "provider": "google",
            "model": "gemini-1.5-pro",
            "temperature": 0.2,
        },
        "memory": {
            "enabled": True
        }
    }
