#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一元二次方程求解器
功能完整的一元二次方程 ax² + bx + c = 0 求解脚本
"""

import math


def get_valid_number(prompt):
    """
    获取有效的数字输入
    
    参数:
        prompt (str): 提示用户输入的信息
    
    返回:
        float: 用户输入的有效数字
    """
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("❌ 输入无效：请输入整数或浮点数！")
            continue
        try:
            # 尝试转换为浮点数，支持科学计数法
            number = float(user_input)
            return number
        except ValueError:
            print("❌ 输入无效：请输入整数或浮点数！")


def get_coefficients():
    """
    交互式获取一元二次方程的三个系数 a, b, c
    
    返回:
        tuple: (a, b, c) 三个系数的浮点数值
    """
    print("=" * 50)
    print("📐 一元二次方程求解器 ax² + bx + c = 0")
    print("=" * 50)
    
    a = get_valid_number("请输入二次项系数a：")
    b = get_valid_number("请输入一次项系数b：")
    c = get_valid_number("请输入常数项c：")
    
    return a, b, c


def format_equation(a, b, c):
    """
    格式化显示用户输入的方程
    
    参数:
        a (float): 二次项系数
        b (float): 一次项系数
        c (float): 常数项
    
    返回:
        str: 格式化后的方程字符串
    """
    # 格式化每个系数，保留两位小数
    a_str = f"{a:.2f}"
    b_str = f"({b:.2f})" if b < 0 else f"{b:.2f}"
    c_str = f"({c:.2f})" if c < 0 else f"{c:.2f}"
    
    equation = f"{a_str}x² + {b_str}x + {c_str} = 0"
    return equation


def solve_quadratic_equation(a, b, c):
    """
    求解一元二次方程 ax² + bx + c = 0
    
    参数:
        a (float): 二次项系数
        b (float): 一次项系数
        c (float): 常数项
    
    返回:
        dict: 包含求解结果的字典，键包括：
            - 'type': 方程类型标识
            - 'message': 结果信息
            - 'roots': 根的列表（如果有解）
    """
    EPS = 1e-9  # 浮点精度阈值
    
    # 场景1：二次项系数a≈0，退化为一次方程或其他情况
    if abs(a) < EPS:
        if abs(b) < EPS:
            if abs(c) < EPS:
                # b≈0且c≈0，无穷多解
                return {
                    'type': 'infinite',
                    'message': '方程有无穷多解',
                    'roots': None
                }
            else:
                # b≈0但c≠0，无解
                return {
                    'type': 'no_solution',
                    'message': '方程无解',
                    'roots': None
                }
        else:
            # b≠0，退化为一元一次方程 bx + c = 0
            x = -c / b
            return {
                'type': 'linear',
                'message': '退化为一元一次方程',
                'roots': [x]
            }
    
    # 场景2：标准一元二次方程（a≠0）
    # 计算判别式 Δ = b² - 4ac
    discriminant = b ** 2 - 4 * a * c
    
    if discriminant > EPS:
        # Δ > 0：两个不同的实数根
        sqrt_d = math.sqrt(discriminant)
        x1 = (-b + sqrt_d) / (2 * a)
        x2 = (-b - sqrt_d) / (2 * a)
        return {
            'type': 'two_real',
            'message': '方程有两个不同的实数根',
            'roots': [x1, x2]
        }
    elif abs(discriminant) <= EPS:
        # Δ ≈ 0：一个实数根（重根）
        x = -b / (2 * a)
        return {
            'type': 'one_real',
            'message': '方程有一个实数根（重根）',
            'roots': [x]
        }
    else:
        # Δ < 0：两个共轭复数根
        real_part = -b / (2 * a)
        imaginary_part = math.sqrt(-discriminant) / (2 * a)
        return {
            'type': 'complex',
            'message': '方程有两个共轭复数根',
            'roots': [real_part, imaginary_part]
        }


def format_number(num):
    """
    格式化数字，保留两位小数，处理-0.00问题
    
    参数:
        num (float): 需要格式化的数字
    
    返回:
        str: 格式化后的数字字符串
    """
    # 处理-0.00的情况
    if abs(num) < 1e-9:
        num = 0.0
    return f"{num:.2f}"


def format_complex_number(real_part, imaginary_part):
    """
    格式化复数，分离实部和虚部
    
    参数:
        real_part (float): 复数的实部
        imaginary_part (float): 复数的虚部系数
    
    返回:
        tuple: (x1_str, x2_str) 两个共轭复数的字符串表示
    """
    real_str = format_number(real_part)
    imag_str = format_number(imaginary_part)
    
    if imaginary_part > 0:
        x1 = f"{real_str} + {imag_str}i"
        x2 = f"{real_str} - {imag_str}i"
    else:
        # 处理虚部为负的情况（虽然计算时应该是正的）
        x1 = f"{real_str} - {format_number(-imaginary_part)}i"
        x2 = f"{real_str} + {format_number(-imaginary_part)}i"
    
    return x1, x2


def print_result(result):
    """
    打印求解结果
    
    参数:
        result (dict): solve_quadratic_equation返回的结果字典
    """
    print("\n📝 求解结果：")
    print("-" * 30)
    
    if result['type'] == 'infinite':
        print("♾️  方程有无穷多解")
    elif result['type'] == 'no_solution':
        print("❌ 方程无解")
    elif result['type'] == 'linear':
        x = format_number(result['roots'][0])
        print(f"📐 退化为一元一次方程")
        print(f"解为：x = {x}")
    elif result['type'] == 'two_real':
        x1 = format_number(result['roots'][0])
        x2 = format_number(result['roots'][1])
        print(f"✅ 方程有两个不同的实数根：")
        print(f"x₁ = {x1}")
        print(f"x₂ = {x2}")
    elif result['type'] == 'one_real':
        x = format_number(result['roots'][0])
        print(f"🔄 方程有一个实数根（重根）：")
        print(f"x = {x}")
    elif result['type'] == 'complex':
        real_part, imaginary_part = result['roots']
        x1, x2 = format_complex_number(real_part, imaginary_part)
        print(f"🔢 方程有两个共轭复数根：")
        print(f"x₁ = {x1}")
        print(f"x₂ = {x2}")
    
    print("-" * 30)


def ask_continue():
    """
    询问用户是否继续求解新的方程
    
    返回:
        bool: True表示继续，False表示退出
    """
    while True:
        choice = input("\n是否继续求解新的方程？(y/n) ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            print("\n感谢使用，脚本结束！")
            return False
        else:
            print("❌ 输入无效，请输入y/n！")


def main():
    """
    主函数，控制整个求解流程
    """
    while True:
        # 获取系数
        a, b, c = get_coefficients()
        
        # 显示用户输入的方程
        equation = format_equation(a, b, c)
        print(f"\n你输入的一元二次方程为：{equation}")
        
        # 求解方程
        result = solve_quadratic_equation(a, b, c)
        
        # 打印结果
        print_result(result)
        
        # 询问是否继续
        if not ask_continue():
            break


def run_tests():
    """
    运行测试案例，验证求解器功能
    包含三个测试案例：Δ>0、Δ=0、Δ<0
    """
    print("=" * 60)
    print("🧪 开始运行测试案例")
    print("=" * 60)
    
    # 测试案例1：Δ > 0，两个不同的实数根
    # 方程：x² - 5x + 6 = 0，根为 x=2 和 x=3
    print("\n📌 测试案例1：Δ > 0，两个不同的实数根")
    print("方程：x² - 5x + 6 = 0")
    print("预期输出：x₁ = 3.00，x₂ = 2.00")
    result1 = solve_quadratic_equation(1, -5, 6)
    print(f"实际输出：{result1['message']}")
    if result1['roots']:
        x1 = format_number(result1['roots'][0])
        x2 = format_number(result1['roots'][1])
        print(f"x₁ = {x1}，x₂ = {x2}")
    
    # 测试案例2：Δ = 0，一个实数根（重根）
    # 方程：x² - 4x + 4 = 0，根为 x=2（重根）
    print("\n📌 测试案例2：Δ = 0，一个实数根（重根）")
    print("方程：x² - 4x + 4 = 0")
    print("预期输出：x = 2.00")
    result2 = solve_quadratic_equation(1, -4, 4)
    print(f"实际输出：{result2['message']}")
    if result2['roots']:
        x = format_number(result2['roots'][0])
        print(f"x = {x}")
    
    # 测试案例3：Δ < 0，两个共轭复数根
    # 方程：x² + 2x + 5 = 0，根为 x = -1 ± 2i
    print("\n📌 测试案例3：Δ < 0，两个共轭复数根")
    print("方程：x² + 2x + 5 = 0")
    print("预期输出：x₁ = -1.00 + 2.00i，x₂ = -1.00 - 2.00i")
    result3 = solve_quadratic_equation(1, 2, 5)
    print(f"实际输出：{result3['message']}")
    if result3['roots']:
        real_part, imaginary_part = result3['roots']
        x1, x2 = format_complex_number(real_part, imaginary_part)
        print(f"x₁ = {x1}，x₂ = {x2}")
    
    print("\n" + "=" * 60)
    print("✅ 所有测试案例运行完成")
    print("=" * 60)


if __name__ == "__main__":
    import sys
    # 检查是否有命令行参数指定运行测试
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        run_tests()
    else:
        main()
