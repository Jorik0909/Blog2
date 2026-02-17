import sqlite3


DB_NAME = "blog.db"
# conn = sqlite3.connect(DB_NAME)
# conn.row_factory = sqlite3.Row
#
# conn.executemany("""
#             INSERT INTO sections (name, slug)
#             VALUES (?, ?)""",
#                  [
#                      ("Мої гоббі", "my-hobbies"),
#                      ("Керамічні вироби", "ceramics"),
#                      ("Аніме", "anime"),
#                      ("", "")
#                  ],
#                  )
# conn.commit()
# conn.close()

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def update_post(post_id, text, image, section_id):
    with get_db() as db:
        db.execute("""
            UPDATE posts
            SET text = ?, image = ?, section_id = ?
            WHERE id = ?
        """, (text, image, section_id, post_id))


def delete_post(post_id):
    with get_db() as db:
        db.execute("""
            DELETE FROM posts
            WHERE id = ?
        """, (post_id,))

delete_post(12)

