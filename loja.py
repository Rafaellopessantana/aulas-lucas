import pygame,time

def loja(tamanho_janela,janela,saldo):
    fundo = pygame.image.load("sprites tempo/fundo loja.png")
    fundo = pygame.transform.scale(fundo,tamanho_janela)
    i_broto = pygame.image.load("sprites tempo/i_broto.png")
    i_broto = pygame.transform.scale(i_broto,(100,100))
    i_garrafa = pygame.image.load("sprites tempo/garrafa.png")
    i_garrafa = pygame.transform.scale(i_garrafa,(100,100))
    mensagem = pygame.image.load("sprites tempo/dinheiro insuficiente.png")
    mensagem = pygame.transform.scale(mensagem,tamanho_janela)
    s_compra = pygame.mixer.Sound("sons tempo/compra.mp3")
    s_recusado = pygame.mixer.Sound("sons tempo/recusado.mp3")
    produtos = [i_broto,i_garrafa]
    lugares = {i_broto:(200,tamanho_janela[1] - 225),i_garrafa:(200,tamanho_janela[1] - 375)}
    preços = {i_broto:5,i_garrafa:5}
    inventario = []
    em_execuçao = True
    while em_execuçao:
        fim = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                em_execuçao = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.pos[0] >= 0 and event.pos[0] <= tamanho_janela[0] / 20 and event.pos[1] >= 0 and event.pos[1] <= tamanho_janela[1] / 9.5:
                fim = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for produto in produtos:
                    if event.pos[0] >= lugares[produto][0] and event.pos[0] <= lugares[produto][0] + 100 and event.pos[1] >= lugares[produto][1] and event.pos[1] <= lugares[produto][1] + 100:
                        if saldo >= preços[produto]:
                            inventario.append(produto)
                            s_compra.play()
                        else:
                            fim = False
                            s_recusado.play()
                            time.sleep(0.5)
                            while em_execuçao:
                                for event in pygame.event.get():
                                    if event.type == pygame.QUIT:
                                        em_execuçao = False
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    fim = True
                                janela.blit(mensagem,(0,0))
                                pygame.display.flip()
                                if fim:
                                    fim = False
                                    break
        if fim:
            break                              
        janela.blit(fundo)
        for produto in produtos:
            janela.blit(produto,lugares[produto])
        pygame.display.flip()
    return saldo,inventario
if __name__ == "__main__":
    pygame.init()
    janela = pygame.display.set_mode((0,0))
    tamanho_janela = janela.get_size()
    saldo = int(input("qual sera seu saldo de teste: "))
    loja(tamanho_janela,janela,saldo)