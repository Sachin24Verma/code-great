import unittest
from server import optimize

class PlannerTests(unittest.TestCase):
    def plan(self, budget, pairs):
        return optimize({'budget':budget,'items':[{'cost':c,'impact':p} for c,p in pairs]})
    def test_optimal(self):
        self.assertEqual(self.plan(50,[(10,60),(20,100),(30,100)]), {'impact':200,'spent':50,'remaining':0,'selected':[1,2]})
    def test_tie_lowest_spend(self):
        self.assertEqual(self.plan(10,[(8,10),(4,10)])['selected'],[1])
    def test_no_fit(self):
        self.assertEqual(self.plan(2,[(3,8)])['selected'],[])
    def test_invalid(self):
        with self.assertRaises(ValueError): self.plan(0,[(1,1)])
    def test_single_use(self):
        self.assertEqual(self.plan(10,[(2,5)])['impact'],5)

if __name__=='__main__': unittest.main()
