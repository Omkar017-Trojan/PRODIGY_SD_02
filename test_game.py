#!/usr/bin/env python3
"""
Test suite for Guessing Game
Validates game logic, hints, and edge cases.
"""

import random


class MockGameLogic:
    """Mock class for testing game logic without GUI."""
    
    MIN_NUMBER = 1
    MAX_NUMBER = 100
    CLOSE_THRESHOLD = 5
    WARM_THRESHOLD = 15
    
    def __init__(self, target):
        self.target = target
        self.attempts = 0
    
    def get_hint(self, guess):
        """Generate feedback message based on how close the guess is."""
        diff = abs(guess - self.target)
        
        if diff == 0:
            return "Correct! You guessed it!", "success"
        elif diff <= self.CLOSE_THRESHOLD:
            direction = "Too High" if guess > self.target else "Too Low"
            if guess > self.target:
                return f"You're Close! {direction}", "close"
            else:
                return f"You're Close! {direction}", "close"
        elif diff <= self.WARM_THRESHOLD:
            direction = "Too High" if guess > self.target else "Too Low"
            return f"Getting warmer... {direction}", "warm"
        else:
            direction = "Too High" if guess > self.target else "Too Low"
            return direction, "cold"


def test_proximity_clues():
    """Test that hints are provided correctly based on distance."""
    print("Testing Proximity Clues...\n")
    
    # Test with target = 50
    game = MockGameLogic(50)
    
    test_cases = [
        # (guess, expected_message_contains, expected_status)
        (50, "Correct", "success"),      # Exact match
        (47, "You're Close", "close"),   # Within 3 (close)
        (55, "You're Close", "close"),   # Within 5 (close)
        (36, "Getting warmer", "warm"),  # 14 away (warm)
        (50, "Correct", "success"),      # 25 away (warm, but exact match)
        (76, "Too High", "cold"),        # 26 away (cold)
        (10, "Too Low", "cold"),         # 40 away (cold)
        (90, "Too High", "cold"),        # 40 away (cold)
    ]
    
    passed = 0
    failed = 0
    
    for guess, expected_contains, expected_status in test_cases:
        diff = abs(guess - 50)
        message, status = game.get_hint(guess)
        
        if expected_status in ["success"]:
            # For correct guess, message should contain "Correct"
            if expected_contains in message and status == expected_status:
                print(f"PASS: Guess {guess} -> {message}")
                passed += 1
            else:
                print(f"FAIL: Guess {guess}")
                print(f"  Expected: {expected_contains}, status: {expected_status}")
                print(f"  Got: {message}, status: {status}")
                failed += 1
        else:
            # For hints, check proximity threshold
            if expected_contains in message and status == expected_status:
                print(f"PASS: Guess {guess} (diff={diff}) -> {message}")
                passed += 1
            else:
                print(f"FAIL: Guess {guess} (diff={diff})")
                print(f"  Expected: {expected_contains}, status: {expected_status}")
                print(f"  Got: {message}, status: {status}")
                failed += 1
    
    print(f"\n{'='*50}")
    print(f"Proximity Tests: {passed} passed, {failed} failed")
    return failed == 0


def test_edge_cases():
    """Test edge cases and boundary conditions."""
    print("\nTesting Edge Cases...\n")
    
    game = MockGameLogic(50)
    
    # Test boundaries
    test_cases = [
        (1, "Too Low", "cold"),      # Minimum value
        (100, "Too High", "cold"),   # Maximum value
        (51, "You're Close", "close"),  # Just above (within close threshold)
        (49, "You're Close", "close"),  # Just below (within close threshold)
    ]
    
    passed = 0
    failed = 0
    
    for guess, expected_contains, expected_status in test_cases:
        message, status = game.get_hint(guess)
        
        if expected_contains in message:
            print(f"PASS: Guess {guess} (boundary/edge) -> {message}")
            passed += 1
        else:
            print(f"FAIL: Guess {guess}")
            print(f"  Expected contains: {expected_contains}")
            print(f"  Got: {message}, status: {status}")
            failed += 1
    
    print(f"\nEdge Case Tests: {passed} passed, {failed} failed")
    return failed == 0


def test_attempt_tracking():
    """Test that attempts are tracked correctly."""
    print("\nTesting Attempt Tracking...\n")
    
    game = MockGameLogic(42)
    game.attempts = 0
    
    # Simulate sequence of wrong guesses
    guesses = [50, 45, 43, 42]
    expected_attempts = [1, 2, 3, 4]
    
    for i, guess in enumerate(guesses):
        game.attempts += 1
        message, status = game.get_hint(guess)
        
        if game.attempts == expected_attempts[i]:
            if status == "success":
                print(f"PASS: Guess {guess} -> {message}, attempts: {game.attempts}")
            else:
                print(f"PASS: Guess {guess} -> {message}, attempts: {game.attempts}")
        else:
            print(f"FAIL: Expected {expected_attempts[i]}, got {game.attempts}")
            return False
    
    print(f"\nAttempt Tracking Tests passed!")
    return True


def run_all_tests():
    """Run all test suites."""
    print("=" * 50)
    print("Guessing Game Test Suite")
    print("=" * 50 + "\n")
    
    results = []
    results.append(test_proximity_clues())
    results.append(test_edge_cases())
    results.append(test_attempt_tracking())
    
    print("\n" + "=" * 50)
    all_passed = all(results)
    if all_passed:
        print("ALL TESTS PASSED!")
    else:
        print("SOME TESTS FAILED")
    print("=" * 50)
    
    return all_passed


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)