import pygame
import math
import os

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Рисовалка - Вариант 10")
clock = pygame.time.Clock()

# Основные цвета интерфейса
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK = (60, 60, 60)

# Цвета для рисования (ровно 5 цветов)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)

COLORS = [BLUE, RED, YELLOW, GREEN, PURPLE]
color_names = ["Синий", "Красный", "Желтый", "Зеленый", "Фиолетовый"]

# Текущие настройки
current_tool = "ellipse"  # ellipse или polygon
current_color = BLUE
thickness = 3
fill_mode = False
polygon_sides = 5

# Данные
shapes = []
drawing = False
start_pos = None

# Шрифт
font = pygame.font.Font(None, 24)
small_font = pygame.font.Font(None, 18)

# Области
CANVAS_HEIGHT = HEIGHT - 100
TOOLBAR_Y = CANVAS_HEIGHT


def draw_interface():
    """Простой и понятный интерфейс"""

    # Панель инструментов
    pygame.draw.rect(screen, DARK, (0, CANVAS_HEIGHT, WIDTH, 100))

    # Кнопки инструментов
    y = CANVAS_HEIGHT + 10

    # Эллипс
    color = (100, 150, 255) if current_tool == "ellipse" else (100, 100, 100)
    pygame.draw.rect(screen, color, (10, y, 80, 30))
    text = font.render("Эллипс", True, WHITE)
    screen.blit(text, (20, y + 5))

    # Многоугольник
    color = (150, 100, 255) if current_tool == "polygon" else (100, 100, 100)
    pygame.draw.rect(screen, color, (100, y, 120, 30))
    text = font.render("Многоугольник", True, WHITE)
    screen.blit(text, (110, y + 5))

    # Толщина
    pygame.draw.rect(screen, (80, 80, 80), (230, y, 100, 30))
    text = font.render(f"Толщ:{thickness}", True, WHITE)
    screen.blit(text, (240, y + 5))

    # Стороны
    pygame.draw.rect(screen, (80, 80, 80), (340, y, 100, 30))
    text = font.render(f"Стор:{polygon_sides}", True, WHITE)
    screen.blit(text, (350, y + 5))

    # Заливка
    fill_color = (0, 150, 0) if fill_mode else (150, 0, 0)
    pygame.draw.rect(screen, fill_color, (450, y, 100, 30))
    text = font.render("Заливка", True, WHITE)
    screen.blit(text, (460, y + 5))

    # ЦВЕТА - ровно 5 штук
    for i, color in enumerate(COLORS):
        x = 570 + i * 45
        pygame.draw.rect(screen, color, (x, y, 35, 30))
        if color == current_color:
            pygame.draw.rect(screen, WHITE, (x, y, 35, 30), 3)

    # Кнопки действий
    pygame.draw.rect(screen, (0, 100, 0), (WIDTH - 200, y, 90, 30))
    text = font.render("Сохранить", True, WHITE)
    screen.blit(text, (WIDTH - 190, y + 5))

    pygame.draw.rect(screen, (100, 0, 0), (WIDTH - 100, y, 80, 30))
    text = font.render("Очистить", True, WHITE)
    screen.blit(text, (WIDTH - 90, y + 5))

    # Статус
    status = f"Фигур: {len(shapes)} | Инструмент: {'Эллипс' if current_tool == 'ellipse' else 'Многоугольник'}"
    text = small_font.render(status, True, WHITE)
    screen.blit(text, (10, CANVAS_HEIGHT + 50))

    # Подсказки
    hints = "ЛКМ:рисовать ПКМ:удалить Колесо:+/- C:очистить S:сохранить"
    text = small_font.render(hints, True, (200, 200, 100))
    screen.blit(text, (WIDTH // 2 - 150, CANVAS_HEIGHT + 70))

    # Возвращаем области для кликов
    buttons = {
        'ellipse': pygame.Rect(10, y, 80, 30),
        'polygon': pygame.Rect(100, y, 120, 30),
        'thickness': pygame.Rect(230, y, 100, 30),
        'sides': pygame.Rect(340, y, 100, 30),
        'fill': pygame.Rect(450, y, 100, 30),
        'save': pygame.Rect(WIDTH - 200, y, 90, 30),
        'clear': pygame.Rect(WIDTH - 100, y, 80, 30)
    }

    # Цвета (ровно 5 штук)
    color_rects = []
    for i in range(len(COLORS)):
        color_rects.append(pygame.Rect(570 + i * 45, y, 35, 30))

    return buttons, color_rects


def save_png():
    """Сохраняет рисунок"""
    try:
        # Создаем поверхность
        surf = pygame.Surface((WIDTH, CANVAS_HEIGHT))
        surf.fill(WHITE)

        # Рисуем фигуры
        for shape in shapes:
            t, data, color, thick, fill = shape

            if t == "ellipse":
                rect = pygame.Rect(data[0], data[1], data[2], data[3])
                if fill:
                    pygame.draw.ellipse(surf, color, rect)
                else:
                    pygame.draw.ellipse(surf, color, rect, thick)
            else:
                center, radius, sides = data
                points = []
                for i in range(sides):
                    angle = 2 * math.pi * i / sides
                    x = center[0] + radius * math.cos(angle)
                    y = center[1] + radius * math.sin(angle)
                    points.append((x, y))

                if fill:
                    pygame.draw.polygon(surf, color, points)
                else:
                    pygame.draw.polygon(surf, color, points, thick)

        # Сохраняем
        n = 1
        while os.path.exists(f"pic{n}.png"):
            n += 1
        pygame.image.save(surf, f"pic{n}.png")
        print(f"Сохранено pic{n}.png")
    except:
        print("Ошибка сохранения")


def draw_shapes():
    """Рисует все фигуры"""
    for shape in shapes:
        t, data, color, thick, fill = shape

        if t == "ellipse":
            rect = pygame.Rect(data[0], data[1], data[2], data[3])
            if fill:
                pygame.draw.ellipse(screen, color, rect)
            else:
                pygame.draw.ellipse(screen, color, rect, thick)
        else:
            center, radius, sides = data
            points = []
            for i in range(sides):
                angle = 2 * math.pi * i / sides
                x = center[0] + radius * math.cos(angle)
                y = center[1] + radius * math.sin(angle)
                points.append((x, y))

            if fill:
                pygame.draw.polygon(screen, color, points)
            else:
                pygame.draw.polygon(screen, color, points, thick)


def draw_preview(start, end):
    """Предпросмотр фигуры"""
    if not start or not end:
        return

    if current_tool == "ellipse":
        rect = pygame.Rect(
            min(start[0], end[0]),
            min(start[1], end[1]),
            abs(end[0] - start[0]),
            abs(end[1] - start[1])
        )
        if fill_mode:
            s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.ellipse(s, (*current_color, 100), rect)
            screen.blit(s, (0, 0))
        else:
            pygame.draw.ellipse(screen, current_color, rect, thickness)
    else:
        cx = (start[0] + end[0]) // 2
        cy = (start[1] + end[1]) // 2
        r = math.sqrt((end[0] - start[0]) ** 2 + (end[1] - start[1]) ** 2) / 2

        points = []
        for i in range(polygon_sides):
            a = 2 * math.pi * i / polygon_sides
            points.append((cx + r * math.cos(a), cy + r * math.sin(a)))

        if fill_mode:
            s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.polygon(s, (*current_color, 100), points)
            screen.blit(s, (0, 0))
        else:
            pygame.draw.polygon(screen, current_color, points, thickness)


# Главный цикл
running = True
while running:
    mouse = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Получаем кнопки интерфейса
            btns, colors = draw_interface()

            # Проверяем клики по кнопкам
            if btns['ellipse'].collidepoint(mouse):
                current_tool = "ellipse"
            elif btns['polygon'].collidepoint(mouse):
                current_tool = "polygon"
            elif btns['thickness'].collidepoint(mouse):
                thickness = thickness + 1 if thickness < 10 else 1
            elif btns['sides'].collidepoint(mouse):
                polygon_sides = polygon_sides + 1 if polygon_sides < 10 else 3
            elif btns['fill'].collidepoint(mouse):
                fill_mode = not fill_mode
            elif btns['save'].collidepoint(mouse):
                save_png()
            elif btns['clear'].collidepoint(mouse):
                shapes = []

            # Проверяем цвета (ровно 5 штук)
            for i, rect in enumerate(colors):
                if rect.collidepoint(mouse):
                    current_color = COLORS[i]
                    print(f"Выбран цвет: {color_names[i]}")

            # Рисование на холсте
            if mouse[1] < CANVAS_HEIGHT:
                if event.button == 1:
                    drawing = True
                    start_pos = mouse
                elif event.button == 3 and shapes:
                    shapes.pop()

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and drawing and start_pos:
                end = mouse

                if current_tool == "ellipse":
                    rect = (
                        min(start_pos[0], end[0]),
                        min(start_pos[1], end[1]),
                        abs(end[0] - start_pos[0]),
                        abs(end[1] - start_pos[1])
                    )
                    if rect[2] > 5 and rect[3] > 5:
                        shapes.append(["ellipse", rect, current_color, thickness, fill_mode])
                else:
                    cx = (start_pos[0] + end[0]) // 2
                    cy = (start_pos[1] + end[1]) // 2
                    r = math.sqrt((end[0] - start_pos[0]) ** 2 + (end[1] - start_pos[1]) ** 2) / 2
                    if r > 10:
                        shapes.append(["polygon", [(cx, cy), r, polygon_sides],
                                       current_color, thickness, fill_mode])

                drawing = False
                start_pos = None

        elif event.type == pygame.MOUSEWHEEL:
            if current_tool == "polygon":
                polygon_sides = max(3, min(10, polygon_sides + event.y))
            else:
                thickness = max(1, min(10, thickness + event.y))

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                shapes = []
                print("Холст очищен")
            elif event.key == pygame.K_s:
                save_png()
            elif event.key == pygame.K_f:
                fill_mode = not fill_mode
            elif event.key == pygame.K_1:
                current_tool = "ellipse"
            elif event.key == pygame.K_2:
                current_tool = "polygon"
            elif event.key == pygame.K_ESCAPE:
                running = False

    # Отрисовка
    screen.fill(WHITE)

    # Легкая сетка
    for x in range(0, WIDTH, 50):
        pygame.draw.line(screen, (240, 240, 240), (x, 0), (x, CANVAS_HEIGHT), 1)
    for y in range(0, CANVAS_HEIGHT, 50):
        pygame.draw.line(screen, (240, 240, 240), (0, y), (WIDTH, y), 1)

    # Фигуры
    draw_shapes()

    # Предпросмотр
    if drawing and start_pos:
        draw_preview(start_pos, mouse)

    # Интерфейс
    draw_interface()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()