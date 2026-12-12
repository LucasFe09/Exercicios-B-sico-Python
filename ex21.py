import pygame

pygame.mixer.init()
pygame.mixer.music.load('musica_teste.mp3')
pygame.mixer.music.play()
input('Pressione Enter para sair...')
