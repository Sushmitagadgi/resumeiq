import unittest
import database

class TestDatabase(unittest.TestCase):
    def setUp(self):
        database.init_db()
        
    def test_save_and_get_candidate(self):
        candidate_data = {
            "name": "Test User",
            "email": "test@example.com",
            "phone": "1234567890",
            "location": "Test City",
            "skills": ["Python", "SQL"],
            "education": [{"degree": "B.Sc", "institution": "Test Uni", "year": "2024"}],
            "experience": [{"company": "Test Corp", "role": "Developer", "duration": "1 Year"}],
            "projects": ["Test Project"],
            "certifications": ["Test Cert"]
        }
        # Save
        candidate_id = database.save_candidate(candidate_data, "Raw resume text")
        self.assertIsNotNone(candidate_id)
        
        # Get
        fetched = database.get_candidate(candidate_id)
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched["name"], "Test User")
        self.assertEqual(fetched["email"], "test@example.com")
        self.assertEqual(fetched["skills"], ["Python", "SQL"])
        self.assertEqual(len(fetched["education"]), 1)
        self.assertEqual(fetched["education"][0]["degree"], "B.Sc")
        
        # Clean up
        database.delete_candidate(candidate_id)
        deleted = database.get_candidate(candidate_id)
        self.assertIsNone(deleted)

if __name__ == "__main__":
    unittest.main()
