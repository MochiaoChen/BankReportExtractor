# Bank Report Extractor (银行年报数据提取工具)

[English](#english) | [中文](#chinese)

---

<a name="english"></a>
## English

### Introduction
**Bank Report Extractor** is a Python-based tool designed to batch process bank annual reports (PDF format). It automatically extracts key financial indicators and industry loan data using Large Language Models (LLM).

The tool is designed to work with **DeepSeek** (or any OpenAI-compatible API) to accurately parse unstructured text from complex PDF reports into structured Excel data.

### Features
- **Batch Processing**: Automatically iterates through all PDF files in a specified folder.
- **LLM-Powered Extraction**: Uses advanced prompting to extract specific financial fields (e.g., Total Loans, Asset Size, Sector-specific Loans).
- **15 Key Metrics**: Targeted extraction of 15 defined fields including code, name, and various industry loan balances.
- **Excel Export**: Aggregates all results into a clean `.xlsx` file.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YourUsername/BankReportExtractor.git
   cd BankReportExtractor
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Configuration
1. Open `bank_extractor/extractor.py`.
2. Locate the `call_llm_stub` function.
3. Replace the placeholder code with your actual API client (e.g., DeepSeek / OpenAI).

   ```python
   # Example for DeepSeek
   client = OpenAI(api_key="YOUR_API_KEY", base_url="https://api.deepseek.com")
   response = client.chat.completions.create(
       model="deepseek-chat",
       messages=[...],
       ...
   )
   ```

### Usage
Run the main script by providing the folder path containing your PDF reports:

```bash
python bank_extractor/main.py /path/to/your/pdf_folder
```

The results will be saved to `bank_reports_summary.xlsx` in the current directory.

---

<a name="chinese"></a>
## Chinese (中文)

### 简介
**Bank Report Extractor** 是一个基于 Python 的工具，旨在批量处理银行年报（PDF格式）。它利用大语言模型（LLM）自动提取关键财务指标和行业贷款数据。

本工具专为配合 **DeepSeek**（或任何兼容 OpenAI 格式的 API）使用而设计，能够准确地从复杂的 PDF 文本中解析非结构化数据，并生成结构化的 Excel 报表。

### 功能特点
- **批量处理**：自动遍历指定文件夹中的所有 PDF 文件。
- **LLM 智能提取**：利用提示工程（Prompt Engineering）精准提取特定财务字段（如贷款总额、资产规模、分行业贷款余额等）。
- **15项关键指标**：针对性提取包括代码、简称、以及各行业（如制造业、房地产、批发零售等）的贷款余额。
- **Excel 导出**：将所有提取结果汇总导出为整洁的 `.xlsx` 文件。

### 安装说明

1. **克隆仓库**：
   ```bash
   git clone https://github.com/YourUsername/BankReportExtractor.git
   cd BankReportExtractor
   ```

2. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

### 配置方法
1. 打开 `bank_extractor/extractor.py` 文件。
2. 找到 `call_llm_stub` 函数。
3. 将占位代码替换为您实际的 API 调用代码（例如 DeepSeek / OpenAI）。

   ```python
   # DeepSeek 调用示例
   client = OpenAI(api_key="YOUR_API_KEY", base_url="https://api.deepseek.com")
   response = client.chat.completions.create(
       model="deepseek-chat",
       messages=[...],
       ...
   )
   ```

### 使用指南
运行主脚本并指定包含 PDF 年报的文件夹路径：

```bash
python bank_extractor/main.py /path/to/your/pdf_folder
```

运行完成后，结果将保存在当前目录下的 `bank_reports_summary.xlsx` 文件中。
