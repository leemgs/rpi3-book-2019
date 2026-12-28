import sys
def display_url(url):
    print(url)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 run-module.py.py URL')
    display_url(sys.argv[1])
