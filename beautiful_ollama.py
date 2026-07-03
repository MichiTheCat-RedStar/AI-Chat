#		beautiful_ollama // ☭
# MichiTheCat-RedStar (c) 2026

from ollama import chat

class AI:
	def __init__(self, model:str):
		'''Класс для удобного взаимодействия с ollama, но не предоставляющий все возможности
		model - модель ИИ'''
		self.model = model
		self.Memory = []
	
	def simple_response(self, text:str, memory=False, full=False) -> str:
		'''Обработка и возвращение ответа на запрос
		text - запрос
		memory - ответ в рамках истории
		full - вывести вместе с системной информацией'''
		if memory:
			self.Memory.append({'role':'user', 'content':text})
		response = chat(
			model=self.model,
			messages=self.Memory if memory else [{'role':'user', 'content':text}])
		if memory:
			self.Memory.append({'role':'assistant', 'content':response.message.content})
		if full:
			return response
		else:
			return response.message.content
	
	def clear_memory(self) -> None:
		'''Удаляет историю общения'''
		self.Memory = []
	
	def append_memory(self, role:str, content:str) -> None: # NoDRY // <- возможно после релиза займусь оптимизацией и тогда буду использовать эту функцию в других функциях
		'''Добавляет в историю общения сообщение
		role - роль из assistant|system|user|tool
		conetnt - текст сообщения'''
		self.Memory.append({'role':role, 'content':content})
	
	def simple_stream(self, text:str, memory=False) -> str:
		'''Обработка и генерация ответа на запрос по чанкам
		text - запрос
		memory - ответ в рамках истории'''
		if memory:
			self.Memory.append({'role':'user', 'content':text})
		response = chat(
			model=self.model,
			messages=self.Memory if memory else [{'role':'user', 'content':text}],
			stream=True)
		if memory:
			local_memory = {'role':'assistant', 'content':''}
		for chunk in response:
			if chunk.message.content:
				if memory:
					local_memory['content'] += chunk.message.content
				yield chunk.message.content
			elif chunk.done and memory:
				self.Memory.append(local_memory)
	
	def thinking_response(self, text:str, memory=False, full=False, think=True) -> str:
		'''Обработка и возвращение ответа на запрос, но подумав
		text - запрос
		memory - интеграция истории чата
		full - вывести вместе с системной информацией
		think - булевые (true|false) или уровни (low, medium, high, max)'''
		if memory:
			self.Memory.append({'role':'user', 'content':text})
		response = chat(
			model=self.model,
			messages=self.Memory if memory else [{'role':'user', 'content':text}],
			think=think)
		if memory:
			self.Memory.append({'role':'assistant', 'content':response.message.content})
		if full:
			return response
		else:
			return response.message.content
	
	def thinking_stream(self):
		... #TODO: нужно thinking в виде stream сделать, но нет мощностей
			#      ПК на модели с мышлением :(
	
	def response(self):
		... #TODO: сделать более универсальную функцию
			#      Пользователю нужно будет указать больше аргументов
			#      в замен на возможность большего управления
	
	def memory_response(self, stream=False) -> str:
		'''Обработка и возвращения ответа опираясь только на память
		stream - выводить по чанкам?'''
		response = chat(
			model=self.model,
			messages=self.Memory,
			stream=stream)
		if stream:
			local_memory = {'role':'assistant', 'content':''}
			for chunk in response:
				if chunk.message.content:
					local_memory['content'] += chunk.message.content
					yield chunk.message.content
				elif chunk.done:
					self.Memory.append(local_memory)
		else:
			self.Memory.append({'role':'assistant', 'content':response.message.content})
			return response.message.content
	
	#TODO: может был смысл использовать функции самого класса внутри
	#      класса, условно делая append_memory вместо ручного добавления
	#      раз уж он уже существует?
	
	def __str__(self):
		return f'AI class | model: {self.model} | Memory: {self.Memory}'


if __name__ == '__main__':
	print('beautiful_ollama - MichiTheCat-RedStar (c) 2026\n')
	
	print('- __init__ и __str__ Test -')
	_TEST = AI('smollm2:135m-instruct-q2_K')
	print(_TEST)
	
	print('\n- simple_response Test -\nНаписал "Hi", а ИИ отвечает...')
	print(_TEST.simple_response('Hi', True))
	
	print('\n- append_memory Test -')
	_TEST.append_memory('system', 'Ты - полезный ИИ.')
	print('Теперь в памяти:', _TEST.Memory[-1])
	
	print('\n- clear_memory Test -')
	_TEST.clear_memory()
	print('Вывод того, что теперь в памяти:', _TEST.Memory)
	
	print('\n- simple_stream Test -\nНапишу тот же "Hi"...')
	for chunk in _TEST.simple_stream('Hi', True):
		print(chunk, end='', flush=True)
	print('\nПроверяем работает ли память:', _TEST.Memory)
	_TEST.clear_memory()
	print('Вновь удаляю:', _TEST.Memory)
	
	print('\n- thinking_response Test -')
	#print(_TEST.thinking_response('Hi', full=True)) // Сначала надо найти модель с поддержкой thinking, которая не убьёт мой ПК
	print(None) #<- читай линию выше
	
	#TODO: memory_response
