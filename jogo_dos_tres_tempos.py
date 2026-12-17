import pygame
from loja import loja

pygame.init()

turno = 2
janela = pygame.display.set_mode((0,0))
coisas = []
pygame.display.set_caption("JOGO DOS TRES TEMPOS")
icone = pygame.image.load("sprites tempo/images (2).jfif")
pygame.display.set_icon(icone)
tamanho_janela = janela.get_size()
tabuleiro = pygame.image.load("sprites tempo/tabuleiro.png")
tabuleiro = pygame.transform.scale(tabuleiro,tamanho_janela)
tabuleiro_3 = pygame.image.load("sprites tempo/tabuleiro futuro.png")
tabuleiro_3 = pygame.transform.scale(tabuleiro_3,tamanho_janela)
tabuleiros = ["♒︎⧫︎⧫︎◻︎⬧︎🖳︎📭︎📭︎♑︎♓︎⧫︎♒︎◆︎♌︎📬︎♍︎□︎❍︎📭︎☼︎♋︎♐︎♋︎♏︎●︎●︎□︎◻︎♏︎⬧︎⬧︎♋︎■︎⧫︎♋︎■︎♋︎",tabuleiro,tabuleiro,tabuleiro_3]
quadro = (tamanho_janela[0] // 4,tamanho_janela[1] // 4)
player11 = pygame.image.load("sprites tempo/player1(1).png")
player11 = pygame.transform.scale(player11,quadro)
player12 = pygame.image.load("sprites tempo/player1(2).png")
player12 = pygame.transform.scale(player12,quadro)
player13 = pygame.image.load("sprites tempo/player1(3).png")
player13 = pygame.transform.scale(player13,quadro)
formas = ["creditos ao chatgpt por parte dos designs",player11,player12,player13]
player21 = pygame.image.load("sprites tempo/player2(1).png")
player21 = pygame.transform.scale(player21,quadro)
player22 = pygame.image.load("sprites tempo/player2(2).png")
player22 = pygame.transform.scale(player22,quadro)
player23 = pygame.image.load("sprites tempo/player2(3).png")
player23 = pygame.transform.scale(player23,quadro)
formas2 = ["creditos ao claude pelas peças",player21,player22,player23]
broto = pygame.image.load("sprites tempo/broto.png")
broto = pygame.transform.scale(broto,quadro)
arbusto = pygame.image.load("sprites tempo/arbusto.jfif")
arbusto = pygame.transform.scale(arbusto,quadro)
arvore = pygame.image.load("sprites tempo/arvore.png")
arvore = pygame.transform.scale(arvore,quadro)
garrafa = pygame.image.load("sprites tempo/garrafa.png")
garrafa = pygame.transform.scale(garrafa,quadro)
petroleo = pygame.image.load("sprites tempo/petroleo.webp")
petroleo = pygame.transform.scale(petroleo,quadro)
fossil = pygame.image.load("sprites tempo/fossil.jpg")
fossil = pygame.transform.scale(fossil,quadro)
fonte = pygame.font.SysFont(None,100)
def f_broto(coisas,info,pos,turno):
            coisas.append([info[turno % 2]["tempo"],broto,info[turno % 2]["x"] // quadro[0] * quadro[0],info[turno % 2]["y"] // quadro[1] * quadro[1],{"quebravel":True,"passavel":True,"movivel":True}])
            coisas.append([info[turno % 2]["tempo"] + 1,arbusto,pos[0] // quadro[0] * quadro[0],pos[1] // quadro[1] * quadro[1],{"quebravel":True,"passavel":True,"movivel":False}])
            coisas.append([info[turno % 2]["tempo"] + 2,arvore,pos[0] // quadro[0] * quadro[0],pos[1] // quadro[1] * quadro[1],{"quebravel":False,"passavel":False,"movivel":False}])
def f_garrafa(coisas,info,pos):
            coisas.append([info[turno % 2]["tempo"],garrafa,pos[0] // quadro[0] * quadro[0],pos[1] // quadro[1] * quadro[1],{"quebravel":True,"passavel":True,"movivel":True}])
            coisas.append([info[turno % 2]["tempo"] - 1,petroleo,pos[0] // quadro[0] * quadro[0],pos[1] // quadro[1] * quadro[1],{"quebravel":True,"passavel":True,"movivel":False}])
            coisas.append([info[turno % 2]["tempo"] - 2,fossil,pos[0] // quadro[0] * quadro[0],pos[1] // quadro[1] * quadro[1],{"quebravel":False,"passavel":False,"movivel":False}])
itens = [f_broto,f_garrafa]
info = [{"tempo":2,"x":0,"y":0,"inventario":[f_broto,f_garrafa],"saldo":0},{"tempo":2,"x":3,"y":3,"inventario":[f_broto,f_garrafa],"saldo":0}]
em_execuçao = True
ultimo_turno = 0
while em_execuçao:
    if ultimo_turno != turno:
        info[turno % 2]["saldo"] += 1
        ultimo_turno = turno
    if turno % 2 == 0:
       t_turno = fonte.render("turno do preto",True,(255,0,0))
    else:
        t_turno = fonte.render("turno do branco",True,(255,0,0)) 
    t_tempo = fonte.render("tempo atual: "+str(info[turno % 2]["tempo"]),True,(255,0,0))
    t_saldo = fonte.render("saldo: "+str(info[turno % 2]["saldo"]),True,(255,0,0))
    antes = info[turno % 2]
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            em_execuçao = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            try:
                info[turno % 2]["y"] -= 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            try:
                info[turno % 2]["y"] += 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            try:
                info[turno % 2]["x"] += 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            try:
                info[turno % 2]["x"] -= 1
                turno += 1
            except:
                pass
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                info[turno % 2]["tempo"] = 1
                turno += 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                info[turno % 2]["tempo"] = 2
                turno += 1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_3:
                info[turno % 2]["tempo"] = 3
                turno += 1
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            na_açao = True
            for coisa in coisas:
                 if coisa[0] == info[turno % 2]["tempo"] and coisa[2] == info[turno % 2]["x"] and coisa[3] == info[turno % 2]["y"]:
                      na_açao = False
            pos = (info[turno % 2]["x"],info[turno % 2]["y"])
            while na_açao and em_execuçao:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        em_execuçao = False
                    if event.type == pygame.KEYDOWN and event.key <= 57 and event.key >= 48:
                        item = event.key - 49
                        na_açao = False
                pygame.display.flip()
            try:
                info[turno % 2]["inventario"][item](coisas,info,pos,turno)
                info[turno % 2]["inventario"].pop(item)
                turno += 1
            except:
                pass
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            info[turno % 2]["saldo"],info[turno % 2]["inventario"] = loja(tamanho_janela,janela,info[turno % 2]["saldo"])   
    for coisa in coisas:
         print(f"tempo:{coisa[0]} = {info[turno % 2 - 1]["tempo"]}\nx:{coisa[2]} = {info[turno % 2 - 1]["x"]}\ny{coisa[3]} = {info[turno % 2 - 1]["y"]}")
         if coisa[0] == info[turno % 2 - 1]["tempo"] and coisa[2] == info[turno % 2 - 1]["x"] and coisa[3] == info[turno % 2 - 1]["y"]:
              if coisa[4]["passavel"]:
                   pass
              else:
                   info[turno % 2 - 1] = antes
                   turno -= 1          
    janela.fill((0,255,0));
    janela.blit(tabuleiros[info[turno % 2]["tempo"]],(0,0))
    for coisa in coisas:
         if coisa[0] == info[turno % 2]["tempo"]:
            janela.blit(coisa[1],(coisa[2],coisa[3]))
    janela.blit(formas[info[0]["tempo"]],(info[0]["x"] * quadro[0],info[0]["y"] * quadro[1]))
    janela.blit(formas2[info[1]["tempo"]],(info[1]["x"] * quadro[0],info[1]["y"] * quadro[1]))
    janela.blit(t_turno,(0,0))
    janela.blit(t_tempo,(0,100))
    janela.blit(t_saldo,(0,200))
    if info[0]["x"] == info[1]["x"] and info[0]["y"] == info[1]["y"]:
        janela.fill((0,0,0))
        ganhador = fonte.render(f"player {(turno - 1) % 2 + 1} ganhou",True,(255,0,0))
        janela.blit(ganhador,(0,0))
    pygame.display.flip()
print(info)