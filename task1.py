def caching_fibonacci():

    cache = [0,1] # We don't need dictionary, the list is optimal for Fibonacci sequence

    def fibonacci(n):
        if n <= 0:    # We don't need check for 1 because it's already in cache
            return 0
        if n < len(cache):
            return cache[n]
        cache.append(fibonacci(n-1) + fibonacci(n-2))
        return cache[n]

    return fibonacci


def main():

    fibonacci = caching_fibonacci()
    print(fibonacci(10))
    print(fibonacci(15))




if __name__ == "__main__":
    main()
