
class Extractor:
    def __init__(self, value: str, rows: list) -> None:
        self.value = value.strip().lower()
        self.rows = rows

    def extract(self):
            bw_col = None
            print(f"looking for {self.value}")

            for row in self.rows:
                for col_index, cell in enumerate(row):
                    if self.value.lower() in cell.lower():
                        bw_col = col_index
                        break
                if bw_col is not None:
                    break

            if bw_col is None:
                print("Column not found")
                return []

            data = []
            for row in self.rows:
                    try:
                        number = float(row[bw_col].replace(',', '').strip())
                        if number != 0.0:
                            data.append(number)
                    except ValueError:
                        pass
            print(f"sample: {data[-5:-2]}")
            return data
