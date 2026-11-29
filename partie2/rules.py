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


def cumulative_reward(agent, rng, pay):
    red_gains = 0
    blue_gains = 0
    for item in agent.memory:
        if item[0] == "R":
            red_gains += item[2]
        elif item[0] == "B":
            blue_gains += item[2]
        else:
            raise ValueError("La couleur doit être soit R soit B")
    if red_gains > blue_gains:
        return "R"
    elif red_gains < blue_gains:
        return "B"
    else:
        return agent.color


#Maintenant on passe aux nouvelles règles

def probabilistic_imitation(agent, rng, pay):
    if agent.memory:
        if agent.memory[-1][2] < 0:
            if rng.random() < 0.5:
                return agent.memory[-1][1]
    return agent.color

def weighted_majority(agent, rng, pay):
    red_score = 0
    blue_score = 0

    for k, item in enumerate(reversed(agent.memory)):
        weight = 0.7 ** k

        if item[1] == "R":
            red_score += weight
        elif item[1] == "B":
            blue_score += weight
        else:
            raise ValueError("La couleur doit être soit R soit B")

    if red_score > blue_score:
        return "R"
    elif red_score < blue_score:
        return "B"
    else:
        return agent.color

def win_stay_lose_shift(agent, rng, pay):
    if agent.memory:
        if agent.memory[-1][2] < 0:
            return agent.memory[-1][1]
    return agent.color

RULES = {
    "keep": keep,
    "simple_majority" : simple_majority,
    "cumulative_reward" : cumulative_reward,
    "probabilistic_imitation" : probabilistic_imitation,
    "weighted_majority" : weighted_majority,
    "win_stay_lose_shift" : win_stay_lose_shift
         }
