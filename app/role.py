from dataclasses import dataclass
from typing import List
import pandas as pd

@dataclass
class Admin:
    username: str
    grades: List[str]
    class_sections: List[str]
    regions: List[str]

    def can_access_row(self, row: pd.Series) -> bool:
        grade_ok = str(row["grade"]) in self.grades if self.grades else True
        class_ok = str(row["class_section"]) in self.class_sections if self.class_sections else True
        region_ok = str(row["region"]) in self.regions if self.regions else True
        return grade_ok and class_ok and region_ok

def apply_scope(df: pd.DataFrame, admin: Admin) -> pd.DataFrame:
    mask = df.apply(admin.can_access_row, axis=1)
    return df[mask].copy()
