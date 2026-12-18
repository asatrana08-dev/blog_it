"""Локальная SQLite. Запуск из backend: python seed30.py [логин]"""
from pathlib import Path
import sqlite3
import sys
import datetime
from contextlib import closing

root = Path(__file__).resolve().parent
db = root / 'db.sqlite3'
if not db.is_file():
    sys.exit('Не найден backend/db.sqlite3. Проверьте проект и миграции.')
sql = (root / 'DevSpace_30.sql').read_text(encoding='utf-8-sig')
if len(sys.argv) > 2:
    sys.exit('python seed30.py [логин]')
stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
backup = root / f'db-before-seed-{stamp}.sqlite3'
with closing(sqlite3.connect(db.as_uri() + '?mode=rw', uri=True)) as conn:
    if len(sys.argv) == 2:
        name = conn.execute('SELECT quote(?)', (sys.argv[1],)).fetchone()[0]
        sql = sql.replace('ds_owner VALUES (NULL)', f'ds_owner VALUES ({name})', 1)
    count = 'SELECT COUNT(*) FROM posts_post'
    before = conn.execute(count).fetchone()[0]
    with closing(sqlite3.connect(backup)) as copy:
        conn.backup(copy)
    print('Резервная копия:', backup)
    try:
        conn.executescript(sql)
    except sqlite3.Error as exc:
        conn.rollback()
        sys.exit(f'Импорт отменён. {exc}. Если администраторов несколько, выполните python seed30.py ваш_логин')
    after = conn.execute(count).fetchone()[0]
    print('Добавлено:', after - before, 'Всего статей:', after)
