import pygame

from constants import Inputs


class Game:
    def __init__(self, env, agent=None):
        self.env = env
        self.agent = agent

    def run(self):
        pygame.init()
        screen = pygame.display.set_mode((1280, 720))
        clock = pygame.time.Clock()
        running = True

        state = self.env.reset()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            action = self.get_action(state)

            # Waits until current frame is 16ms to limit at 60fps
            clock.tick(60)

            next_state, reward, terminated = self.env.step(action)

            screen.fill("#55A74E")

            self.env.track.draw(screen)

            self.env.car.draw(screen)

            pygame.display.flip()

            state = next_state

            if terminated:
                state = self.env.reset()

        pygame.quit()

    def get_action(self, state):
        """
        Gets the WASD key inputs
        Return:
            action: 4-bit binary flag enum for each input direction
        """

        if self.agent == None:
            keys = pygame.key.get_pressed()

            action = Inputs.NONE

            if keys[pygame.K_w] or keys[pygame.K_UP]:
                action |= Inputs.FORWARD
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                action |= Inputs.BACKWARD
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                action |= Inputs.LEFT
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                action |= Inputs.RIGHT
        else:
            action = self.agent.choose_action(state)

        return action
