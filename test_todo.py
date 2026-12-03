import unittest
import tempfile
from pathlib import Path
from todo import TodoManager


class TodoManagerTest(unittest.TestCase):

    # ---------------------------------------------------------
    # ISSUE #1: Testar listagem de tarefas (list_tasks)
    # ---------------------------------------------------------
    def test_deve_listar_tarefas_corretamente(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = TodoManager(str(Path(tmp) / "test.json"))
            manager.add_task("Estudar Git")
            manager.add_task("Fazer exercícios", urgent=True)

            manager.list_tasks()

            self.assertEqual(2, len(manager.tasks), "A lista devia conter exatamente 2 tarefas")
            self.assertEqual("Estudar Git", manager.tasks[0]["description"], "A primeira tarefa devia ser 'Estudar Git'")


    def test_deve_adicionar_tarefa_normal_e_urgente(self):
        with tempfile.TemporaryDirectory() as tmp:
            manager = TodoManager(str(Path(tmp) / "test.json"))
            manager.add_task("Comprar pão", urgent=False)
            manager.add_task("Entregar trabalho", urgent=True)

            self.assertEqual(2, len(manager.tasks), "Deviam ter sido adicionadas 2 tarefas")
            self.assertFalse(manager.tasks[0]["urgent"], "A primeira tarefa não devia ser urgente")
            self.assertFalse(manager.tasks[0]["done"], "Uma tarefa nova não deve começar concluída")
            self.assertTrue(manager.tasks[1]["urgent"], "A segunda tarefa devia estar marcada como urgente")

    if __name__ == "__main__":
        unittest.main()