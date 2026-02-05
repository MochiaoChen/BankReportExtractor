from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class ReportData:
    code: Optional[str] = None          # 代码
    short_name: Optional[str] = None    # 证券简称
    org_name: Optional[str] = None      # 机构名称
    total_loans: Optional[str] = None   # 贷款总额
    corp_loans: Optional[str] = None    # 对公贷款余额
    assets: Optional[str] = None        # 资产规模
    
    # Industries
    farming: Optional[str] = None       # 农林牧渔
    mining: Optional[str] = None        # 采矿业
    manufacturing: Optional[str] = None # 制造业
    utilities: Optional[str] = None     # 电热燃水供
    construction: Optional[str] = None  # 建筑业
    transport: Optional[str] = None     # 交通运输
    retail: Optional[str] = None        # 批发零售
    catering: Optional[str] = None      # 住宿餐饮
    retail_catering: Optional[str] = None # 批发零售和住宿餐饮

    def to_dict(self):
        return {
            "代码": self.code,
            "证券简称": self.short_name,
            "机构名称": self.org_name,
            "贷款总额": self.total_loans,
            "对公贷款余额": self.corp_loans,
            "资产规模": self.assets,
            "农林牧渔": self.farming,
            "采矿业": self.mining,
            "制造业": self.manufacturing,
            "电热燃水供": self.utilities,
            "建筑业": self.construction,
            "交通运输": self.transport,
            "批发零售": self.retail,
            "住宿餐饮": self.catering,
            "批发零售和住宿餐饮": self.retail_catering
        }
