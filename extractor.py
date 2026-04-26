from openai import OpenAI
import json

API_KEY = "你的api key"

def extract_grammar_info_deepseek(raw_text: str, api_key: str) -> dict:
    # 1. 替换为 DeepSeek 的官方接口地址
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com" 
    )
    
    # 2. 在 System Prompt 中清晰定义期望的 JSON 结构
    system_prompt = """
    你是一个严谨的日语教研专家。请从用户输入的草稿中提取知识点，并严格按照 JSON 格式输出。
    你输出的 JSON 必须且只能包含以下四个键：
    - "title": 字符串，知识点标题
    - "meaning": 字符串，基本释义
    - "connection": 字符串，接续方法
    - "examples": 字符串数组，例句列表
    
    除了 JSON 之外，不要输出任何解释性的废话。

    """
    
    try:
        response = client.chat.completions.create(
            model="deepseek-chat", # 3. 指定 DeepSeek 模型
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": raw_text}
            ],
            response_format={"type": "json_object"}, # 强制模型输出合法的 JSON
            temperature=0.1 # 降低温度值，减少发散，保证格式极度稳定
        )
        
        # 提取并解析模型返回的 JSON 字符串
        result_str = response.choices[0].message.content
        return json.loads(result_str)
        
    except Exception as e:
        print(f"提取失败，错误信息: {e}")
        return {}

# 测试运行
if __name__ == "__main__":
    # 模拟你随手记录的草稿
    raw_draft = "*当て嵌まる（あてはまる）,符合 / 适用 / 属于某种情况 / 对得上、本质就是：把规则 / 条件 / 定义 / 情况套进去，看能不能成立。例句：1.この条件に当てはまる人は応募できます。符合这个条件的人可以报名。2.その説明は事実に当てはまらない。那个说明不符合事实。"
    
    # 请去 DeepSeek 开放平台 (platform.deepseek.com) 注册并生成你的 API KEY
    DEEPSEEK_API_KEY = API_KEY 
    
    print("开始调用 DeepSeek API...")
    result = extract_grammar_info_deepseek(raw_draft, DEEPSEEK_API_KEY)
    
    # 打印最终提取出的结构化数据
    print("\n✅ 提取成功，格式化结果如下：")
    print(json.dumps(result, ensure_ascii=False, indent=2))