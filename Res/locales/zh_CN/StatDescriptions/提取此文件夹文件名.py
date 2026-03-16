import os

# 获取当前文件夹路径
folder_path = '.'

# 设置输出文件名
output_file = '名字提取.txt'

# 获取当前文件夹中的所有txt文件（排除输出文件本身）
txt_files = [f for f in os.listdir(folder_path) 
             if f.endswith('.txt') and f != output_file]

# 将文件名写入输出文件
with open(output_file, 'w', encoding='utf-8') as f:
    for file_name in txt_files:
        f.write(f'"{file_name}",\n')

print(f'已成功提取 {len(txt_files)} 个文件名到 {output_file}')