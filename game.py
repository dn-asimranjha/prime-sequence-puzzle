def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def get_prime_index(p):
    if not is_prime(p):
        return -1
    count = 0
    for i in range(2, p + 1):
        if is_prime(i):
            count += 1
    return count - 1

class PrimeGame:
    def __init__(self):
        self.success_streak = 0
        self.attempts_remaining = 3
        self.last_prime = 2

    def is_active(self):
        return self.attempts_remaining > 0 and self.success_streak < 5

    def play(self, number):
        if not self.is_active():
            return

        if not is_prime(number):
            self.attempts_remaining -= 1
            self.success_streak = 0
            return
        
        last_idx = get_prime_index(self.last_prime)
        current_idx = get_prime_index(number)
        
        if current_idx <= last_idx:
            self.attempts_remaining -= 1
            self.success_streak = 0
            return

        skip_count = current_idx - last_idx - 1
        
        if skip_count > 2:
            self.attempts_remaining -= 1
            self.success_streak = 0
        else:
            self.success_streak += 1
            self.last_prime = number
