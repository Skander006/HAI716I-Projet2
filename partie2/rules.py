def keep(agent, rng, pay):
    return agent.color


def remember(agent, entry):
    agent.memory.append(entry)
    if agent.mem_len is not None:
        agent.memory = agent.memory[-agent.mem_len:] if agent.mem_len > 0 else []


def maybe_reset(agent, rng, p):
    if p > 0 and rng.random() < p:
        agent.memory = []


RULES = {"keep": keep}
