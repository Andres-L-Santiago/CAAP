def train(env, episodes, steps, agent):

    for _ in range(episodes):
        state = env.reset()

        for _ in range(steps):

            action = agent.choose_action(state)

            agent.add(state, action)

            next_state, reward, terminated = env.step(action)

            agent.update(state, action, reward, next_state, terminated)

            state = next_state

            if terminated:
                break