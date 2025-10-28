import random
import time

N = int(input("Сколько примеров? "))
correct = 0
total_time = 0

for i in range(N):
    print(f"\nВопрос {i + 1}/{N}")

    a = random.randint(2, 9)
    b = random.randint(2, 9)
    right_answer = a * b
    while True:
        try:
            start_time = time.time()
            user_answer = int(input(f"{a} × {b} = "))
            time_spend = time.time() - start_time
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    total_time += time_spend

    if user_answer == right_answer:
        print(f"Верно! ({time_spend:.1f} сек)")
        correct += 1
    else:
        print(f"Неверно! {right_answer} ({time_spend:.1f} сек)")

print("\n" + "=" * 30)
print("СТАТИСТИКА:")
print(f"Общее время: {total_time:.1f} сек")
print(f"Среднее время: {total_time / N:.1f} сек")
print(f"Правильных: {correct}/{N}")
print(f"Процент: {(correct / N) * 100:.1f}%")
