import json
import time

from test.test_ui import ModifyTest

class UndoTest(ModifyTest):
    def test_undo_modify_item(self):
        # Modify title
        self.run_command('modify', 'title=newTitle')
        item = self.lib.items().get()
        assert item.title == 'newTitle'
        # Undo
        self.run_command('undo')
        item = self.lib.items().get()
        assert item.title != 'newTitle'
        # Ensure journal entry removed
        rows = self.lib._db._connection().execute('SELECT COUNT(*) FROM undo_journal').fetchone()[0]
        assert rows == 0
