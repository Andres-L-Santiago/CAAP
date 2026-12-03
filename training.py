def train(env, episodes, steps, agent, epsilon_decay=0.995, min_epsilon=0.01):
    initial_epsilon = agent.epsilon

    for episode in range(episodes):
        state = env.reset()

        print(f"Episode {episode + 1}/{episodes}", flush=True)

        for _ in range(steps):
            action = agent.choose_action(state)

            agent.add(state, action)

            next_state, reward, terminated = env.step(action)

            agent.update(state, action, reward, next_state, terminated)

            state = next_state

            if terminated:
                break

        agent.epsilon = max(
            min_epsilon,
            initial_epsilon * (epsilon_decay ** (episode + 1)),
        )
