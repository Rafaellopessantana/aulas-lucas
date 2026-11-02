import pygame,random

pygame.init()

coisas = []
turno = 2
janela = pygame.display.set_mode((0,0))
pygame.display.set_caption("nome da janela")
tamanho_janela = janela.get_size()
tabuleiro = pygame.image.load("sprites tempo/tabuleiro.png")
tabuleiro = pygame.transform.scale(tabuleiro,tamanho_janela)
quadro = (tamanho_janela[0] // 4,tamanho_janela[1] // 4)
player = pygame.image.load("sprites tempo/player.png")
player = pygame.transform.scale(player,quadro)
player2 = pygame.image.load("sprites tempo/player2.png")
player2 = pygame.transform.scale(player2,quadro)
broto = pygame.image.load("sprites tempo/broto.png")
broto = pygame.transform.scale(broto,quadro)
arbusto = pygame.image.load("sprites tempo/arbusto.jfif")
arbusto = pygame.transform.scale(arbusto,quadro)
arvore = pygame.image.load("sprites tempo/arvore.png")
arvore = pygame.transform.scale(arvore,quadro)
item = pygame.image.load("sprites tempo/lucky block.png")
item = pygame.transform.scale(item,quadro)
local_item = (0,120000)
fonte = pygame.font.SysFont(None,100)
previsao = pygame.Surface(quadro,pygame.SRCALPHA)
def f_broto(coisas,info,event):
            coisas.append([info[turno % 2][0],broto,event.pos[0] // quadro[0] * quadro[0],event.pos[1] // quadro[1] * quadro[1]])
            coisas.append([info[turno % 2][0] + 1,arbusto,event.pos[0] // quadro[0] * quadro[0],event.pos[1] // quadro[1] * quadro[1]])
            coisas.append([info[turno % 2][0] + 2,arvore,event.pos[0] // quadro[0] * quadro[0],event.pos[1] // quadro[1] * quadro[1]])
info = [[2,0,0,[f_broto]],[2,3,3,[f_broto]]]
em_execuçao = True
while em_execuçao:
    if turno % 2 == 0:
       texto = fonte.render("turno do preto",True,(255,0,0))
    else:
        texto = fonte.render("turno do branco",True,(255,0,0)) 
    texto2 = fonte.render("tempo atual: "+str(info[turno % 2][0]),True,(255,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            em_execuçao = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            try:
                info[turno % 2][2] -= 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            try:
                info[turno % 2][2] += 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            try:
                info[turno % 2][1] += 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            try:
                info[turno % 2][1] -= 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                info[turno % 2][0] = 1
                turno += 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                info[turno % 2][0] = 2
                turno += 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_3:
                info[turno % 2][0] = 3
                turno += 1
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            try:
                info[turno % 2][3][0](coisas,info,event)
                info[turno % 2][3].pop(0)
                turno += 1
            except:
                pass
    janela.fill((0,255,0));
    janela.blit(tabuleiro,(0,0))
    if info[0][0] == info[turno % 2][0]:
        janela.blit(player,(info[0][1] * quadro[0],info[0][2] * quadro[1]))
    if info[1][0] == info[turno % 2][0]:
        janela.blit(player2,(info[1][1] * quadro[0],info[1][2] * quadro[1]))
    for coisa in coisas:
         if coisa[0] == info[turno % 2][0]:
            janela.blit(coisa[1],(coisa[2],coisa[3]))
    janela.blit(texto,(0,0))
    janela.blit(texto2,(0,100))
    if info[0][1] == info[1][1] and info[0][2] == info[1][2]:
        janela.fill((0,0,0))
        ganhador = fonte.render(f"player {(turno - 1) % 2 + 1} ganhou",True,(255,0,0))
        janela.blit(ganhador,(0,0))
    janela.blit(item,local_item)
    pygame.display.flip()
    if turno % 5 == 0:
         x = random.randint(0,3) * quadro[0]
         y = random.randint(0,3) * quadro[1]
         local_item = (x,y)
print(info)