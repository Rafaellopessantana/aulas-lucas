import pygame

def loja(tamanho_janela,janela,saldo):
    fundo = pygame.image.load("sprites tempo/fundo loja.png")
    fundo = pygame.transform.scale(fundo,tamanho_janela)
    i_broto = pygame.image.load("sprites tempo/i_broto.png")
    i_broto = pygame.transform.scale(i_broto,(100,100))
    i_garrafa = pygame.image.load("sprites tempo/garrafa.png")
    i_garrafa = pygame.transform.scale(i_garrafa,(100,100))
    s_compra = pygame.mixer.Sound("sons tempo/compra.mp3")
    produtos = [i_broto,i_garrafa]
    lugares = {i_broto:(200,tamanho_janela[1] - 225),i_garrafa:(200,tamanho_janela[1] - 375)}
    preços = {i_broto:5,i_garrafa:5}
    inventario = []
    em_execuçao = True
    while em_execuçao:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                em_execuçao = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for produto in produtos:
                    if event.pos[0] >= lugares[produto][0] and event.pos[0] <= lugares[produto][0] + 100 and event.pos[1] >= lugares[produto][1] and event.pos[1] <= lugares[produto][1] + 100:
                        if saldo >= preços[produto]:
                            inventario.append(produto)
                            s_compra.play()
                        else:
                            comentario = "coloca a caixa de texto aqui"
        janela.blit(fundo)
        for produto in produtos:
            janela.blit(produto,lugares[produto])
        pygame.display.flip()
    return saldo,inventario
if __name__ == "__main__":
    pygame.init()
    janela = pygame.display.set_mode((0,0))
    tamanho_janela = janela.get_size()
    saldo = float("inf")
    loja(tamanho_janela,janela,saldo)