"""Локальная предварительная проверка ZIP Яндекс Игр. Python 3.10+.
Проверяется только структура, без распаковки на диск и отправки.
"""
import re,sys,zipfile
from pathlib import PurePosixPath

def verify(file):
    issues=[]
    with zipfile.ZipFile(file) as archive:
        all_files=archive.infolist()
        if sum(not a.is_dir() and a.filename=='index.html' for a in all_files)!=1:
            issues.append(('YG-002','в корне нужен один index.html'))
        size=sum(a.file_size for a in all_files)
        # Строгий внутренний порог в десятичных байтах.
        if size>100_000_000:
            issues.append(('YG-001',f'распаковано {size} байт, перепроверьте лимит 100 МБ'))
        seen=set()
        for info in all_files:
            name=info.filename
            if re.search(r'[\s\u0400-\u04ff]',name):
                issues.append(('YG-003',f'пробел или кириллица в пути {name!r}'))
            p=PurePosixPath(name)
            if p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name or name.casefold() in seen:
                issues.append(('TEAM',f'проверить путь или дубликат {name!r}'))
            seen.add(name.casefold())
        if not issues and archive.testzip() is not None:
            issues.append(('TEAM','ошибка целостности ZIP'))
    return issues
if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('python verify_yg.py game.zip')
    try:
        result=verify(sys.argv[1])
    except (OSError,zipfile.BadZipFile,RuntimeError) as e:
        raise SystemExit('ZIP недоступен или повреждён. '+str(e))
    for code,reason in result:print(code,reason)
    if result:raise SystemExit(1)
    print('Структура принята. Отдельно проверьте SDK, запуск и интерфейс в черновике.')
