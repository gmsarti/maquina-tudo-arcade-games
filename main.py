import pygame
import sys
from core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, COLOR_BACKGROUND, APP_NAME
from core.scene_manager import SceneManager
from core.save_manager import SaveManager
from scenes.loading_scene import LoadingScene

def main():
    # Inicialização básica do Pygame-CE
    pygame.init()
    
    # Configuração da Janela (Resolução Interna)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(APP_NAME)
    
    # Relógio para controle de FPS
    clock = pygame.time.Clock()
    
    # Carrega dados do sistema
    SaveManager.load()
    
    # Inicializa o Gerenciador de Cenas com a cena de carregamento
    manager = SceneManager(LoadingScene())
    
    running = True
    while running:
        # 1. Coleta de Eventos
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    
        # 2. Processa Entrada (FSM)
        manager.process_input(events)
        
        # 3. Atualiza Lógica (FSM)
        manager.update()
        
        # 4. Renderiza (FSM)
        screen.fill(COLOR_BACKGROUND)
        manager.draw(screen)
        pygame.display.flip()
        
        # 5. Controle de Taxa de Quadros
        clock.tick(FPS)

    # Encerramento gracioso
    SaveManager.save()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
