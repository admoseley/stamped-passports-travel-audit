"""Regression checks for cost integrity and scheduling failures using fictional data."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/travel-audit'
spec = importlib.util.spec_from_file_location('validator', SKILL / 'scripts/validate-itinerary.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / 'examples/valid-itinerary.json').read_text())

    def test_package_children_not_double_counted(self):
        result = validator.validate(self.data)
        self.assertEqual(result['issues'], [])
        self.assertEqual(result['known_mandatory_subtotals'], {'USD': '1000'})

    def test_overlap_and_missing_meal_are_reported(self):
        day = self.data['days'][0]
        del day['meals']['lunch']
        event = copy.deepcopy(day['events'][0])
        event['title'] = 'Conflicting fictional transfer'
        day['events'].append(event)
        self.assertEqual(len(validator.validate(self.data)['issues']), 2)

    def test_unknown_mandatory_cost_not_zero(self):
        self.data['costs'].append(dict(id='gap', amount=None, currency='USD', mandatory=True))
        self.assertIn('gap: unknown mandatory cost', validator.validate(self.data)['issues'])

    def test_currencies_remain_separate(self):
        self.data['costs'].append(dict(id='tax', amount=25, currency='EUR', mandatory=True))
        self.assertEqual(validator.validate(self.data)['known_mandatory_subtotals'], {'USD': '1000', 'EUR': '25'})

    def test_naive_timestamp_is_rejected(self):
        self.data['days'][0]['events'][0]['start'] = '2030-06-26T15:00:00'
        with self.assertRaises(ValueError):
            validator.validate(self.data)

if __name__ == '__main__':
    unittest.main()
