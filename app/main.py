from app.role import Admin
from app.semantic_query import semantic_search_and_parse

def main():
    admin = Admin("cli_admin", ["8"], ["A"], ["North"])

    while True:
        q = input("Ask: ")
        if q == "exit":
            break

        res = semantic_search_and_parse(q, admin)
        print(res["message"])
        print(res["data"])

if __name__ == "__main__":
    main()
