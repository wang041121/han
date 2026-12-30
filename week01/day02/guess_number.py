"""第 2 天练习：猜数字游戏（1-100，最多猜 7 次，可再来一局）。"""
import random

LOW, HIGH = 1, 100      # 答案范围
MAX_TRIES = 7           # 每局最多猜几次


def read_guess():
    """读一个 1-100 的整数并返回；输入不合法就返回 None，调用方不扣次数。"""
    text = input("请输入 1-100 的整数：").strip()
    try:
        n = int(text)           # "abc"、"3.5" 都会在这里抛出 ValueError
    except ValueError:
        print("  输入的不是整数，请重新输入（不扣次数）。")
        return None
    if n < LOW or n > HIGH:     # 0、101、-3 走到这里
        print(f"  超出范围，请输入 {LOW}-{HIGH} 之间的整数（不扣次数）。")
        return None
    return n


def play():
    """玩一局。"""
    answer = random.randint(LOW, HIGH)
    tries = 0
    while tries < MAX_TRIES:
        guess = read_guess()
        if guess is None:       # 输入不合法，不扣次数，直接问下一次
            continue
        tries += 1
        if guess > answer:
            print(f"  太大了（第 {tries} 次）")
        elif guess < answer:
            print(f"  太小了（第 {tries} 次）")
        else:
            print(f"  猜对了，用了 {tries} 次！")
            return
    print(f"  {MAX_TRIES} 次机会用完了，答案是 {answer}。")


def main():
    while True:
        play()
        again = input("再来一局吗？(y/n)：").strip().lower()
        if again != "y":
            print("结束，再见。")
            break


if __name__ == "__main__":
    main()

