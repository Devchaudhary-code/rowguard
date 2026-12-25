from collections import Counter
from dataclasses import dataclass, field


@dataclass
class Result:
    limit: int = 50
    rows: int = 0
    columns: int = 0
    bad_rows: int = 0
    counts: Counter = field(default_factory=Counter)
    samples: list = field(default_factory=list)

    def add(self, code, record=0, column=0, *, contract_column=None):
        self.counts[code] += 1
        if len(self.samples) < self.limit:
            sample = dict(code=code, record=record, column=column)
            if contract_column is not None:
                sample["contract_column"] = contract_column
            self.samples.append(sample)

    def export(self):
        return dict(version=1, status="review" if self.counts else "pass",
                    rows=self.rows, columns=self.columns, bad_rows=self.bad_rows,
                    counts=dict(sorted(self.counts.items())), samples=self.samples,
                    omitted=sum(self.counts.values()) - len(self.samples))
