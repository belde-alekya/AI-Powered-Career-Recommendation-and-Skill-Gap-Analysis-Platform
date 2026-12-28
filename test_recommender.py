import unittest
from src.recommender import recommend

class RecommenderTests(unittest.TestCase):
    def test_recommendations_are_ranked(self):
        result = recommend(['Python', 'SQL', 'Excel', 'Pandas'], 'analysis, business')
        self.assertGreater(len(result), 0)
        scores = [r['score'] for r in result]
        self.assertEqual(scores, sorted(scores, reverse=True))
    def test_missing_skills_are_reported(self):
        result = recommend(['SQL', 'Excel'])
        self.assertTrue(any(r['missing'] for r in result))

if __name__ == '__main__':
    unittest.main()
