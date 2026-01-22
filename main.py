import pygame
from sys import exit

pygame.init()
BUTTON_SIZE = 125

screen = pygame.display.set_mode((4 * BUTTON_SIZE, 5 * BUTTON_SIZE))

test_font = pygame.font.Font(None, 100)

operations = []


def stringify(lst):
    result = ''
    for i in lst:
        result += str(i)
    return result


class Button():
    def __init__(self, image, x_pos, y_pos, no):
        self.image = image
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.no = no
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))

    def check_mouse_pos(self, pos, no):
        if self.rect.left < pos[0] < self.rect.right and \
                self.rect.top < pos[1] < self.rect.bottom:
            if self.no == 0:
                print('0', end=' ')
                operations.append(0)
            elif self.no == 1:
                print('1', end=' ')
                operations.append(1)
            elif self.no == 2:
                print('2', end=' ')
                operations.append(2)
            elif self.no == 3:
                print('+', end=' ')
                operations.append('+')
            elif self.no == 4:
                print('3', end=' ')
                operations.append(3)
            elif self.no == 5:
                print('4', end=' ')
                operations.append(4)
            elif self.no == 6:
                print('5', end=' ')
                operations.append(5)
            elif self.no == 7:
                print('-', end=' ')
                operations.append('-')
            elif self.no == 8:
                print('6', end=' ')
                operations.append(6)
            elif self.no == 9:
                print('7', end=' ')
                operations.append(7)
            elif self.no == 10:
                print('8', end=' ')
                operations.append(8)
            elif self.no == 11:
                print('x', end=' ')
                operations.append('x')
            elif self.no == 12:
                print('9', end=' ')
                operations.append(9)
            elif self.no == 13:
                print('%', end=' ')
                operations.append('%')
            elif self.no == 14:
                print('/', end=' ')
                operations.append('/')
            elif self.no == 15:
                print('=')
                i = 0
                while i < len(operations) - 1:
                    if type(operations[i]) == int and type(operations[i+1]) == int:
                        result = 10*operations[i] + operations[i+1]
                        operations[i:i+2] = [result]
                        i = 0
                    i += 1
                i = 0
                while i < len(operations) - 1:
                    if operations[i] == '/':
                        result = round(operations[i - 1] / operations[i + 1], 3)
                        operations[i - 1:i + 2] = [result]
                        i = 0
                    i += 1
                i = 0
                while i < len(operations) - 1:
                    if operations[i] == 'x':
                        result = (operations[i - 1] * operations[i + 1])
                        operations[i - 1:i + 2] = [result]
                        i = 0
                    i += 1
                i = 0
                while i < len(operations) - 1:
                    if operations[i] == '+':
                        result = operations[i - 1] + operations[i + 1]
                        operations[i - 1:i + 2] = [result]
                        i = 0
                    i += 1
                i = 0
                while i < len(operations) - 1:
                    if operations[i] == '-':
                        result = operations[i - 1] - operations[i + 1]
                        operations[i - 1:i + 2] = [result]
                        i = 0
                    i += 1
                i = 0
                while i < len(operations) - 1:
                    if operations[i] == '%':
                        result = operations[i - 1] % operations[i + 1]
                        operations[i - 1:i + 2] = [result]
                        i = 0
                    i += 1
                print(*operations)

    def update(self):
        screen.blit(self.image, self.rect)


buttons = []
for i in range(16):
    button_image = pygame.image.load('button' + str(i) + '.jpg')
    button_image = pygame.transform.scale(button_image, (125, 125))
    button = Button(button_image, BUTTON_SIZE * (i % 4) + BUTTON_SIZE // 2, 1.5 * BUTTON_SIZE + BUTTON_SIZE * (i // 4),
                    i)
    buttons.append(button)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in buttons:
                button.check_mouse_pos(pygame.mouse.get_pos(), buttons.index(button))

    screen.fill('white')
    text_surface = test_font.render(stringify(operations), False, 'black')
    text_rect = text_surface.get_rect(center=(250, 60))
    screen.blit(text_surface, text_rect)
    for button in buttons:
        button.update()
    pygame.display.update()
