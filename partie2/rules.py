def keep(agent, rng, pay):
    return agent.color


def remember(agent, entry):
    agent.memory.append(entry)
    if agent.mem_len is not None:
        agent.memory = agent.memory[-agent.mem_len:] if agent.mem_len > 0 else []


def maybe_reset(agent, rng, p):
    if p > 0 and rng.random() < p:
        agent.memory = []

def simple_majority(agent, rng, pay):
    agent_memory = agent.memory
    red_found = 0
    blue_found = 0
    for item in agent_memory:
        if item[1] == "R":
            red_found += 1
        elif item[1] == "B":
            blue_found += 1
        else:
            raise ValueError("La couleur doit être soit R soit B")
    if red_found > blue_found:
        return "R"
    elif red_found < blue_found:
        return "B"
    else:
        return agent.color




RULES = {
    "keep": keep,
    "simple_majority" : simple_majority,
         }
