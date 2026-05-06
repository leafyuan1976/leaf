#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日期播报程序
每天运行时会播报当前日期
"""

from datetime import datetime
import calendar

def get_date_info():
    """获取当前日期信息"""
    now = datetime.now()
    
    # 获取中文星期
    weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    weekday = weekdays[now.weekday()]
    
    # 获取月份
    month = now.month
    day = now.day
    year = now.year
    
    return {
        'year': year,
        'month': month,
        'day': day,
        'weekday': weekday,
        'date_str': f"{year}年{month}月{day}日"
    }

def speak_date():
    """播报日期"""
    info = get_date_info()
    
    print("=" * 50)
    print("📅 日期播报")
    print("=" * 50)
    print(f"\n今天是：{info['date_str']}")
    print(f"星期：{info['weekday']}")
    print(f"\n详细格式：{info['year']}-{info['month']:02d}-{info['day']:02d}")
    
    # 尝试使用系统语音播报（如果可用）
    try:
        import platform
        system = platform.system()
        
        if system == "Darwin":  # macOS
            import subprocess
            message = f"今天是{info['year']}年{info['month']}月{info['day']}日，{info['weekday']}"
            subprocess.run(['say', '-v', 'Ting-Ting', message], check=True)
            print("\n✓ 已使用语音播报")
            
        elif system == "Windows":
            import subprocess
            message = f"今天是{info['year']}年{info['month']}月{info['day']}日，{info['weekday']}"
            # 使用 PowerShell 的语音功能
            subprocess.run([
                'powershell', 
                '-Command',
                f'Add-Type -AssemblyName System.Speech; '
                f'$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
                f'$speak.Speak("{message}")'
            ], check=True)
            print("\n✓ 已使用语音播报")
            
        else:  # Linux 或其他
            print("\n提示：如需语音播报，请安装 espeak 或 festival")
            print("例如：sudo apt-get install espeak")
            
    except Exception as e:
        print(f"\n语音播报不可用：{e}")
        print("将仅显示日期信息")

def main():
    """主函数"""
    speak_date()

if __name__ == "__main__":
    main()
