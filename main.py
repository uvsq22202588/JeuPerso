import pygame

# --- Constantes ---
LARGEUR = 640
HAUTEUR = 480
BLANC = (255, 255, 255)
ROUGE = (255, 0, 0)
NOIR = (0, 0, 0)

GRAVITE = 0.5
SAUT_FORCE = -10
PERTE_REBOND = 0.8
BALL_RAYON = 20

RECT_TAILLE = 50
RECT_NOMBRE = 5
RECT_ESPACEMENT_X = 130
RECT_ESPACEMENT_Y = 100
RECT_VITESSE = 10  # vitesse de chute visuelle

# --- Initialisation ---
pygame.init()
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Balle rebondissante avec gravité")

clock = pygame.time.Clock()
running = True

# --- Objet Balle ---
x = LARGEUR / 2
y = HAUTEUR / 2
vx = 3
vy = 0
saut_possible = True

# ------------------- Boucle principale -------------------
while running:
    # --- Événements ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    # --- Physique de la balle ---
    vy += GRAVITE
    x += vx
    y += vy

    # Rebonds sur les bords horizontaux
    if x - BALL_RAYON <= 0 or x + BALL_RAYON >= LARGEUR:
        vx = -vx

    # Rebonds sur le sol
    if y + BALL_RAYON >= HAUTEUR:
        y = HAUTEUR - BALL_RAYON
        vy = -vy * PERTE_REBOND

    # Empêcher la balle de sortir par le haut
    if y - BALL_RAYON <= 0:
        y = BALL_RAYON
        vy = 0

    # Saut (sans montée continue)
    if keys[pygame.K_SPACE] and saut_possible:
        vy = SAUT_FORCE
        # faire en sorte que le saut ne soit possible qu'une fois par pression
        saut_possible = False
    if not keys[pygame.K_SPACE]:
        saut_possible = True

    # --- Caméra centrée sur la balle ---
    camera_x = x - LARGEUR / 2
    camera_y = y - HAUTEUR / 2

    # --- Dessin ---
    ecran.fill(BLANC)

    # --- Gestion des rectangles qui tombent, je ne veux pas que les rectangles bougent de gauche a droite ---
    for i in range(RECT_NOMBRE):
        rect_x = i * RECT_ESPACEMENT_X - camera_x
        rect_y = (i * RECT_ESPACEMENT_Y + (pygame.time.get_ticks() / RECT_VITESSE)) % HAUTEUR - camera_y

        # Affichage
        rect = pygame.Rect(rect_x, rect_y, RECT_TAILLE, RECT_TAILLE)
        pygame.draw.rect(ecran, NOIR, rect)

        # Collision balle / rectangle
        if rect.collidepoint(x, y):
            vy = -vy * PERTE_REBOND
            y = rect_y - BALL_RAYON  # reposition au-dessus

    # --- Dessin de la balle ---
    pygame.draw.circle(ecran, ROUGE, (int(x), int(y)), BALL_RAYON)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
