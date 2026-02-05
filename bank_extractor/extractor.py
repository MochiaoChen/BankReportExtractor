import json
import re
from .schema import ReportData

# DeepSeek / OpenAI compatible API Stub
# You can replace this with 'openai' or 'anthropic' client later
def call_llm_stub(prompt: str, system_prompt: str) -> str:
    """
    PLACEHOLDER: This function simulates calling the LLM.
    Replace the body of this function with your actual API call.
    
    Example with OpenAI/DeepSeek client:
    
    client = OpenAI(api_key="...", base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    return response.choices[0].message.content
    """
    print("  [STUB] Calling LLM (DeepSeek)...")
    
    # Dummy response for testing without an API key
    dummy_json = {
        "代码": "000001",
        "证券简称": "平安银行",
        "机构名称": "平安银行股份有限公司",
        "贷款总额": "30000.50亿元",
        "对公贷款余额": "15000.20亿元",
        "资产规模": "50000.00亿元",
        "农林牧渔": "100.50亿元",
        "采矿业": "200.00亿元",
        "制造业": "5000.00亿元",
        "电热燃水供": "300.00亿元",
        "建筑业": "800.00亿元",
        "交通运输": "600.00亿元",
        "批发零售": "1200.00亿元",
        "住宿餐饮": "150.00亿元",
        "批发零售和住宿餐饮": "1350.00亿元"
    }
    return json.dumps(dummy_json, ensure_ascii=False)

SYSTEM_PROMPT = """你是一个专业的金融数据提取助手。你的任务是从银行年报（PDF文本）中提取关键的财务和行业贷款数据。

请提取以下字段，并以严格的 JSON 格式返回。如果某个字段在文中找不到，请返回 null 或 empty string。

需要提取的字段说明：
1. 代码 (Code): 股票代码
2. 证券简称 (Securities Abbreviation): 股票简称
3. 机构名称 (Institution Name): 银行全称
4. 贷款总额 (Total Loans): 客户贷款和垫款总额
5. 对公贷款余额 (Corporate Loan Balance): 公司贷款余额
6. 资产规模 (Asset Size): 资产总额
7. 农林牧渔 (Sector: Agriculture): 农、林、牧、渔业贷款余额
8. 采矿业 (Sector: Mining): 采矿业贷款余额
9. 制造业 (Sector: Manufacturing): 制造业贷款余额
10. 电热燃水供 (Sector: Utilities): 电力、热力、燃气及水生产和供应业贷款余额
11. 建筑业 (Sector: Construction): 建筑业贷款余额
12. 交通运输 (Sector: Transportation): 交通运输、仓储和邮政业贷款余额
13. 批发零售 (Sector: Wholesale/Retail): 批发和零售业贷款余额
14. 住宿餐饮 (Sector: Accommodation/Catering): 住宿和餐饮业贷款余额
15. 批发零售和住宿餐饮: 如果年报中合并列示了这两个行业，提取该值；否则由前两项相加或留空。

输出格式必须是纯 JSON，不需要 markdown 格式化。
KEY 必须严格匹配以上中文名称。
"""

def extract_info_from_text(pdf_text: str) -> ReportData:
    """
    Constructs the prompt and calls the LLM to extract data.
    """
    if not pdf_text:
        return ReportData()

    user_prompt = f"以下是银行年报的文本内容：\n\n{pdf_text}\n\n请根据上述内容提取财务数据。"

    try:
        json_str = call_llm_stub(user_prompt, SYSTEM_PROMPT)
        
        # Clean up potential markdown formatting ```json ... ```
        json_str = re.sub(r'```json\s*', '', json_str)
        json_str = re.sub(r'```', '', json_str)
        
        data = json.loads(json_str)
        
        return ReportData(
            code=data.get("代码"),
            short_name=data.get("证券简称"),
            org_name=data.get("机构名称"),
            total_loans=data.get("贷款总额"),
            corp_loans=data.get("对公贷款余额"),
            assets=data.get("资产规模"),
            farming=data.get("农林牧渔"),
            mining=data.get("采矿业"),
            manufacturing=data.get("制造业"),
            utilities=data.get("电热燃水供"),
            construction=data.get("建筑业"),
            transport=data.get("交通运输"),
            retail=data.get("批发零售"),
            catering=data.get("住宿餐饮"),
            retail_catering=data.get("批发零售和住宿餐饮")
        )
            
    except Exception as e:
        print(f"Error during extraction/parsing: {e}")
        return ReportData()
