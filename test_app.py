import unittest
from database import (
    register_user,
    login_user,
    add_transaction,
    get_financial_summary,
    set_budget
)

class TestPersonalFinanceApp(unittest.TestCase):

    def test_user_registration(self):
        # Try registering a user
        register_user("testuser123", "testpass")
        self.assertTrue(login_user("testuser123", "testpass"))

    def test_user_login_invalid(self):
        # Invalid login should fail
        self.assertFalse(login_user("wronguser", "wrongpass"))

    def test_add_transaction(self):
        # Add expense transaction
        add_transaction("expense", "Food", 100, "Test food")
        income, expense, savings = get_financial_summary()
        self.assertGreaterEqual(expense, 100)

    def test_financial_summary(self):
        income, expense, savings = get_financial_summary()
        self.assertEqual(savings, income - expense)

    def test_budget_setting(self):
        set_budget("Food", 5000)
        self.assertTrue(True)  # If no error, test passed

if __name__ == "__main__":
    unittest.main()
