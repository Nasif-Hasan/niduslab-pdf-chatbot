from src.knowledge import build_index
if __name__ == "__main__":
    items=build_index()
    print(f"Indexed {len(items)} records.")
