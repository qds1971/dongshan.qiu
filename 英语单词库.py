import sys
import subprocess
import os

#说明
def ensure_nltk():
	try:
		import nltk  # noqa: F401
	except ImportError:
		print('nltk 未安装，正在安装...')
		subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'nltk'])
	try:
		from nltk.corpus import words  # noqa: F401
	except LookupError:
		import nltk
		print("正在下载 NLTK 语料 'words'（可能需要联网）...")
		nltk.download('words')


def get_english_words():
	import nltk
	from nltk.corpus import words

	try:
		word_list = words.words()
	except LookupError:
		print("缺少 'words' 语料，正在下载...")
		nltk.download('words')
		word_list = words.words()

	# 只保留纯字母单词，转换为小写并去重
	filtered = {w.lower() for w in word_list if w.isalpha()}
	result = sorted(filtered)
	return result


def save_words(path='english_words.txt'):
	words = get_english_words()
	with open(path, 'w', encoding='utf-8') as f:
		for w in words:
			f.write(w + '\n')
	print(f'已保存 {len(words)} 个单词到: {os.path.abspath(path)}')


if __name__ == '__main__':
	ensure_nltk()
	out_file = 'english_words.txt'
	save_words(out_file)
#测试修改
#第二次修改