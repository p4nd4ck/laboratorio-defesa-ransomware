import os
import tempfile
import unittest
from pathlib import Path

from src import simulador


class SimuladorTest(unittest.TestCase):
    def test_fluxo_completo_preserva_originais(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            base = Path(temporario)
            simulador.preparar(base)
            simulador.simular(base)
            simulador.recuperar(base)

            for nome in simulador.ARQUIVOS_FICTICIOS:
                original = (base / "samples" / nome).read_bytes()
                recuperado = (base / "recovered" / nome).read_bytes()
                self.assertEqual(original, recuperado)
                self.assertTrue((base / "encrypted" / f"{nome}.simulado").is_file())

    def test_simular_exige_preparacao(self) -> None:
        with tempfile.TemporaryDirectory() as temporario:
            with self.assertRaises(RuntimeError):
                simulador.simular(Path(temporario))


if __name__ == "__main__":
    unittest.main()
