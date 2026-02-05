import pandas as pd
from typing import List
from .schema import ReportData

def export_to_excel(data_list: List[ReportData], output_file: str):
    """
    Converts a list of ReportData objects to a DataFrame and saves as Excel.
    """
    if not data_list:
        print("No data to export.")
        return

    # Convert dataclasses to list of dicts
    dict_list = [d.to_dict() for d in data_list]
    
    df = pd.DataFrame(dict_list)
    
    # Reorder columns just to be safe (though dict insertion order is usually preserved)
    columns = [
        "代码", "证券简称", "机构名称", "贷款总额", "对公贷款余额", "资产规模",
        "农林牧渔", "采矿业", "制造业", "电热燃水供", "建筑业",
        "交通运输", "批发零售", "住宿餐饮", "批发零售和住宿餐饮"
    ]
    
    # Ensure all columns exist (adds them if missing/empty)
    for col in columns:
        if col not in df.columns:
            df[col] = None
            
    # Select and order
    df = df[columns]
    
    try:
        df.to_excel(output_file, index=False)
        print(f"Successfully exported to {output_file}")
    except Exception as e:
        print(f"Error saving Excel file: {e}")
