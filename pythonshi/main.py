import curses
import time
from render import render
from lanes import lane

notelist1=[]
notelist2=[]
notelist3=[]
notelist4=[]

bpm = input('Введите bpm\n')

if not bpm.isdigit() or int(bpm) <= 0:
	print('Ошибка введения. Будет использоваться bpm по умолчанию')
	bpm = 120
else:
	bpm = int(bpm)
song=str(input('Введите песню\n'))
t=0
for i in song:
	if i not in '1234 ':
		print('Ошибка введения. Будет использоваться бит по умполчанию')
		song='1 1 1 1 43 4 42 4 43 4 42 4 34 24 43 42 2 2 2 1'
		break
totalnotes=len(song)
for i in song:
	if i=='1':
		notelist1.append(t)
	if i=='2':
	       	notelist2.append(t)
	if i=='3':
	       	notelist3.append(t)
	if i=='4':
	       	notelist4.append(t)
	if i==' ':
		t+=60/(bpm)
key1 = input('Введите клавишу №1 ')
key2 = input('Введите клавишу №2 ')
key3 = input('Введите клавишу №3 ')
key4 = input('Введите клавишу №4 ')

if (len(key1) != 1 or len(key2) != 1 or
    len(key3) != 1 or len(key4) != 1 or
    len(set([key1, key2, key3, key4])) != 4):
    print('Некорректные клавиши. Используются стандартные.')
    key1, key2, key3, key4 = '1', '2', '3', '4'

lane1 = lane(notelist1, key1)
lane2 = lane(notelist2, key2)
lane3 = lane(notelist3, key3)
lane4 = lane(notelist4, key4)



curses.wrapper(render,lane1,lane2,lane3,lane4,bpm,totalnotes)
