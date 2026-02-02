from crewai.tools import BaseTool


class ExcelSearchTool(BaseTool):
    name: str = "Excel Data Search"
    description: str = "Searches extracted Excel data for relevant information."

    def _run(self, data: dict, query: str):
        results = {}

        q = query.lower()

        for sheet, rows in data.items():
            matches = []

            for row in rows:
                text = " ".join(str(v).lower() for v in row.values())

                if q in text:
                    matches.append(row)

            if matches:
                results[sheet] = matches

        return results
