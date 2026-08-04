# 组合技 - 文件管理神器 (Zuheji)

一个用 Python 编写的全中文文件管理工具，专为 Linux 终端设计。它可以根据文件类型自动分类、压缩解压、查看目录信息，甚至能对文件进行简易加密和编译运行。

[![Python](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ 主要功能

-   **📂 文件管理**：根据文件真实类型（如 `Python script`、`ELF executable`、`JPEG image`），自动将文件移动到对应的分类目录中。
-   **🗜️ 压缩/解压**：智能识别并解压常见的压缩包（`.zip`、`.tar.xz` 等），或使用极限 LZMA 算法压缩文件/目录。
-   **🔍 查文件**：递归查看目录结构和文件大小，可选择将文件列表导出到文本文件。
-   **⚙️ 编译运行**：自动识别源码类型（Python, C, C++, Go, Rust, Java 等），调用对应的编译器或解释器执行。
-   **🔒 简易加密**：使用 XOR 算法对文件进行简单的加密/解密。

## 📖 使用方法

```bash
# 基本语法
./组合技.py <路径> <模式> [选项]

# 示例：整理当前目录下的文件
./组合技.py . 文件管理

# 示例：将某个文件夹压缩为极限压缩包
./组合技.py ~/Documents 压缩 -y

# 示例：查看并分析一个目录
./组合技.py /home/user/Downloads 查文件

# 示例：编译并运行一个 C 文件
./组合技.py main.c 编译 -o my_program
```

🚀 快速开始

1. 确保系统已安装 Python 3.6 及以上版本，以及 file 命令。
2. 克隆本仓库或直接下载 组合技.py 文件。
3. 给予执行权限：chmod +x 组合技.py。
4. 运行 ./组合技.py -h 查看所有可用模式和选项。

🤝 如何贡献

欢迎提交 Issue 或 Pull Request 来改进这个工具。如果您有好的功能建议，也请随时提出。

📜 开源协议

本项目采用 MIT 协议。您可以自由使用、修改和分发。

---

用中文编写的代码，为中文开发者而生。

