from droidrun import (
    DroidrunConfig,
    TracingConfig,
    LoggingConfig,
    AgentConfig,
)


def get_agent_config():
    return DroidrunConfig(
        agent=AgentConfig(
            reasoning=True,
            max_steps=120,
        ),
        tracing=TracingConfig(enabled=False),
        logging=LoggingConfig(
            debug=True,
            save_trajectory="action",
        ),
    )
