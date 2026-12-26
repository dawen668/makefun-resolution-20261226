import os

LINE = "My resolution was to check my phone less, so now I only check it to see if I've checked it less."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
