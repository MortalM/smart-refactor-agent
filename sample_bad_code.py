
### 4. 测试用的示例代码 `sample_bad_code.py`

```python
# 这是一个包含各种坏味道的示例代码，用于测试

def bad_long_function_with_many_lines():
    """这是一个过长的函数，充斥各种重复逻辑和深层嵌套"""
    x = 10
    y = 20
    z = 30
    
    # 深层嵌套开始
    if x > 5:
        if y > 10:
            if z > 20:
                if x + y > 15:
                    if z - x < 25:
                        print("深层嵌套5层！")
    
    # 重复计算逻辑
    a = x + y
    b = x + y
    c = x + y
    d = x + y
    
    # 未使用的变量
    unused_var_1 = 100
    unused_var_2 = "这个变量定义了但从未使用"
    
    # 更多无用代码
    for i in range(100):
        for j in range(100):
            for k in range(100):
                temp = i + j + k
                if temp > 100:
                    print("太深了")
    
    return x + y