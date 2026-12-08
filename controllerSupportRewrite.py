import os
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"
import pygame, pygame._sdl2, pygame._sdl2.controller

pygame.init()
pygame.joystick.quit()
pygame._sdl2.controller.init()
screen = pygame.display.set_mode((480, 360))
clock = pygame.time.Clock()
running = True

controllers = {}

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.CONTROLLERDEVICEADDED:
            controllers[event.device_index] = pygame._sdl2.controller.Controller(event.device_index)

        if event.type == pygame.TEXTINPUT:
            match event.text:
                case "/":
                    print(controllers)
                case ";":
                    print(controllers[0].get_button(pygame.CONTROLLER_BUTTON_A))
                case "'":
                    print(f'{controllers[0].get_axis(pygame.CONTROLLER_AXIS_LEFTX)}, {controllers[0].get_axis(pygame.CONTROLLER_AXIS_LEFTY)}')
        
        if event.type == pygame.CONTROLLERAXISMOTION:
            print(f'Left Stick: {controllers[0].get_axis(pygame.CONTROLLER_AXIS_LEFTX)}, {controllers[0].get_axis(pygame.CONTROLLER_AXIS_LEFTY)}')
            print(f'Right Stick: {controllers[0].get_axis(pygame.CONTROLLER_AXIS_RIGHTX)}, {controllers[0].get_axis(pygame.CONTROLLER_AXIS_RIGHTY)}')
        
        #print(event)
pygame.quit()