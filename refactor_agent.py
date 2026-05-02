#!/usr/bin/env python3
"""
AI-Driven Smart Code Refactor Agent
智能代码重构助手 - 基于 DeepSeek API
"""

import os
import re
import json
import sys
from pathlib import Path
from typing import List, Dict, Any

# 尝试导入依赖（没有的话会提示安装）
try:
    import requests
except ImportError:
    print("请先安装依赖: pip install requests")
    sys.exit(1)


class CodeRefactorAgent:
    """智能代码重构 Agent"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.environ.get("DEEPSEEK_API_KEY")
        self.api_url = "https://api.deepseek.com/v1/chat/completions"
        self.issues_found = []
        
    def scan_code(self, file_path: str) -> List[Dict]:
        """扫描代码，识别潜在问题"""
        issues = []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            lines = content.split('\n')
        
        # 检测1: 过长方法（超过50行）
        in_function = False
        func_start = 0
        func_lines = 0
        
        for i, line in enumerate(lines):
            if re.match(r'^\s*def\s+\w+\(', line) or re.match(r'^\s*function\s+\w+\(', line):
                in_function = True
                func_start = i + 1
                func_lines = 0
            elif in_function and line.strip() and not line.strip().startswith('#'):
                func_lines += 1
                if in_function and (line.strip() == '' or i == len(lines)-1):
                    if func_lines > 50:
                        issues.append({
                            'type': 'long_method',
                            'line': func_start,
                            'message': f'方法过长 ({func_lines} 行)',
                            'code': '\n'.join(lines[func_start-1:func_start+func_lines])
                        })
                    in_function = False
        
        # 检测2: 未使用的变量（简单模式）
        for i, line in enumerate(lines):
            # 检测 X = ... 但后续未使用的变量
            match = re.match(r'^\s*(\w+)\s*=\s*(.+?)$', line)
            if match:
                var_name = match.group(1)
                # 简单检查：如果变量名后续没有再出现
                if var_name not in content[content.find(line)+len(line):]:
                    issues.append({
                        'type': 'unused_variable',
                        'line': i+1,
                        'message': f'未使用的变量: {var_name}',
                        'code': line.strip()
                    })
        
        # 检测3: 复杂的条件嵌套
        nesting_level = 0
        for i, line in enumerate(lines):
            if re.match(r'^\s*if\s+.*:$', line) or re.match(r'^\s*for\s+.*:$', line):
                nesting_level += 1
                if nesting_level > 3:
                    issues.append({
                        'type': 'deep_nesting',
                        'line': i+1,
                        'message': f'嵌套层级过深 ({nesting_level} 层)',
                        'code': line.strip()
                    })
            elif line.strip() == '':
                nesting_level = 0
        
        return issues
    
    def generate_refactor(self, issue: Dict, language: str = 'python') -> str:
        """调用 AI 生成重构建议"""
        if not self.api_key:
            return "【需要配置 DEEPSEEK_API_KEY 才能生成重构建议】"
        
        prompt = f"""
你是一个代码重构专家。以下是需要重构的代码片段：

问题类型：{issue['type']}
问题描述：{issue['message']}

原始代码：
```{language}
{issue['code']}
请给出优化后的代码，并简要说明修改理由。
"""

try:
response = requests.post(
self.api_url,
headers={
"Authorization": f"Bearer {self.api_key}",
"Content-Type": "application/json"
},
json={
"model": "deepseek-chat",
"messages": [{"role": "user", "content": prompt}],
"temperature": 0.3,
"max_tokens": 1000
},
timeout=30
)

if response.status_code == 200:
result = response.json()
return result['choices'][0]['message']['content']
else:
return f"API 调用失败: {response.status_code}"
except Exception as e:
return f"生成失败: {str(e)}"

def run(self, target_path: str):
"""运行完整的重构流程"""
print(f"🔍 正在扫描: {target_path}")

path = Path(target_path)

if path.is_file():
files = [path]
else:
files = list(path.rglob(".py")) + list(path.rglob(".js"))

all_issues = []
for file in files:
issues = self.scan_code(str(file))
for issue in issues:
issue['file'] = str(file)
all_issues.extend(issues)

print(f"\n📊 扫描完成，发现 {len(all_issues)} 个潜在问题")

for i, issue in enumerate(all_issues[:5]): # 最多展示5个
print(f"\n--- 问题 {i+1} ---")
print(f"文件: {issue['file']}")
print(f"类型: {issue['type']}")
print(f"位置: 第 {issue['line']} 行")
print(f"代码: {issue['code'][:100]}...")

生成重构建议
lang = 'python' if issue['file'].endswith('.py') else 'javascript'
print("\n🤖 AI 重构建议:")
suggestion = self.generate_refactor(issue, lang)
print(suggestion)
print("-" * 50)

return all_issues

def main():
print("=" * 60)
print("🤖 AI-Driven Smart Code Refactor Agent")
print("智能代码重构助手 v1.0")
print("=" * 60)

检查 API Key
api_key = os.environ.get("DEEPSEEK_API_KEY")
if not api_key:
print("\n⚠️ 未检测到 DEEPSEEK_API_KEY 环境变量")
print("请设置: export DEEPSEEK_API_KEY='your-key'")
print("或直接输入 API Key（按回车跳过 AI 生成功能）:")
api_key = input().strip() or None

获取目标路径
print("\n请输入要扫描的代码文件或目录路径 (默认: 当前目录):")
target = input().strip() or "."

if not os.path.exists(target):
print(f"❌ 路径不存在: {target}")
sys.exit(1)

运行 Agent
agent = CodeRefactorAgent(api_key)
agent.run(target)

print("\n✅ 重构分析完成！")

if name == "main":
main()

text

### 2. `requirements.txt`

```txt
requests>=2.28.0