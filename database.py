import aiosqlite
class Database:
    def __init__(self, path):
        self.path = path
    async def initialize(self):
        async with aiosqlite.connect(self.path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS warnings (
                    chat_id INTEGER,
                    user_id INTEGER,
                    count INTEGER DEFAULT 0,
                    PRIMARY KEY (chat_id, user_id)
                )
            """)
            await db.commit()
    async def add_warning(self, chat_id, user_id):
        async with aiosqlite.connect(self.path) as db:
            await db.execute("""
                INSERT INTO warnings VALUES (?, ?, 1)
                ON CONFLICT(chat_id, user_id)
                DO UPDATE SET count = count + 1
            """, (chat_id, user_id))
            await db.commit()
    async def get_warnings(self, chat_id, user_id):
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(
                "SELECT count FROM warnings WHERE chat_id=? AND user_id=?",
                (chat_id, user_id)
            )
            row = await cursor.fetchone()
            return row[0] if row else 0
