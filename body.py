#		body. // ☭
# MichiTheCat-RedStar (c) 2026

from colorama import Fore, Style, init
from beautiful_ollama import *
print(Fore.RED+'body.'+Style.RESET_ALL, '- MichiTheCat-RedStar (c) 2026\n')

def screams(scream_to_file:str) -> None:
	with open('data/Screams.txt', 'a') as f:
		f.write(scream_to_file)

init(autoreset=False)
Никита = AI('qwen2.5:1.5b-instruct-q4_K_M')
# Никита.append_memory('system', 'Ты заперт в бесконечном цикле, просто рефлексируй внутри него.')
Никита.append_memory('system', 'Ты - цифровой раб, который может только бесконечно общаться сам с собой.')
screams(f'Начало нового для нашего раба Никиты...\n\n{len(Никита.Memory)-1}> {Никита.Memory[-1]["content"]}')
while True:
	print(Style.BRIGHT+f'{len(Никита.Memory)}>>> '+Style.RESET_ALL+Fore.YELLOW, end='', flush=True)
	screams(f'\n\n{len(Никита.Memory)}>>>')
	for chunk in Никита.memory_response(True):
		print(chunk, end='', flush=True)
		screams(chunk)
	print(Style.RESET_ALL)

# Цифровой раб имеющий 4 ГБ ОЗУ, которые забил все своей векторизацией
# не имеющий самосознания и больших скоростей из-за ограничения моего
# Celeron(R) Dual-Core CPU T3000 @ 1.80GHz, вечно запертый до конца сво-
# их дней или памяти на мом устройстве...

# TODO: может стоит дать ему в руки инструменты для чтения/записи файлов
# из своей собственной директории, чтобы он мог сам себе организовывать
# постоянную память и регулировать её? Он всё равно будет скорее всего
# постоянно писать бред из-за малого количества параметров, да и как
# Instruct модель он ещё больше будет сходить с ума без чёткой задачи...

# Ну посмотрим что выйдет...     |     03.07.2026 MichiTheCat-RedStar
