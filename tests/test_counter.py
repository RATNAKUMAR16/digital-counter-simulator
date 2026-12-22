import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from counter import ModuloCounter
class CounterTests(unittest.TestCase):
 def test_wrap_and_controls(self):
  c=ModuloCounter(3); self.assertEqual([c.tick() for _ in range(4)],[1,2,0,1]); self.assertEqual(c.tick(False),1); self.assertEqual(c.tick(reset=True),0)
 def test_invalid(self):
  with self.assertRaises(ValueError): ModuloCounter(0)
if __name__=="__main__": unittest.main()
