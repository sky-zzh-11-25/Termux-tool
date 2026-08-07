#!/usr/bin/python3
# -*- coding: utf-8 -*-
# 组合技 - 文件管理神器（完整版）

import hashlib
import subprocess
import re
import os
import sys
import shutil
import time
import lzma
import tarfile
import zipfile
import argparse
import tempfile
from pathlib import Path

# --------------------- 颜色 --------------------
class 颜色:
    重置 = '\033[0m'
    红色 = '\033[91m'
    绿色 = '\033[92m'
    黄色 = '\033[93m'
    蓝色 = '\033[94m'
    紫色 = '\033[95m'
    青色 = '\033[96m'
    白色 = '\033[97m'
    粗体 = '\033[1m'

    @staticmethod
    def 上色(文本, 颜色码):
        return f"{颜色码}{文本}{颜色.重置}"


# --------------------- 统一规则表 --------------------
规则表 = [
    # 脚本语言
    (re.compile(r'Python script', re.I), 'Python 脚本', '类别_python语言类'),
    (re.compile(r'Ruby script', re.I), 'Ruby 脚本', '类别_其他脚本类'),
    (re.compile(r'Perl script', re.I), 'Perl 脚本', '类别_其他脚本类'),
    (re.compile(r'Lua script', re.I), 'Lua 脚本', '类别_其他脚本类'),
    (re.compile(r'PHP script', re.I), 'PHP 脚本', '类别_网页语言类'),
    (re.compile(r'JavaScript source', re.I), 'JavaScript 源码', '类别_网页语言类'),
    (re.compile(r'TypeScript source', re.I), 'TypeScript 源码', '类别_网页语言类'),
    (re.compile(r'CSS source', re.I), 'CSS 样式表', '类别_网页语言类'),
    (re.compile(r'HTML document', re.I), 'HTML 文档', '类别_HTML文件类'),
    (re.compile(r'JSON data', re.I), 'JSON 数据', '类别_数据文件类'),
    (re.compile(r'XML document', re.I), 'XML 文档', '类别_数据文件类'),
    (re.compile(r'YAML data', re.I), 'YAML 数据', '类别_数据文件类'),
    (re.compile(r'Markdown text', re.I), 'Markdown 文档', '类别_文本文件类'),

    # Shell 脚本
    (re.compile(r'Bourne-Again shell script', re.I), 'Bash Shell 脚本', '类别_命令文件类'),
    (re.compile(r'POSIX shell script', re.I), 'Shell 脚本', '类别_命令文件类'),

    # 编译语言
    (re.compile(r'C source', re.I), 'C 源码', '类别_C语言类'),
    (re.compile(r'C\+\+ source', re.I), 'C++ 源码', '类别_C语言类'),
    (re.compile(r'Rust source', re.I), 'Rust 源码', '类别_rust语言类'),
    (re.compile(r'Go source', re.I), 'Go 源码', '类别_GO语言类'),
    (re.compile(r'Java source', re.I), 'Java 源码', '类别_Java语言类'),

    # 可执行文件
    (re.compile(r'ELF 64-bit LSB .*executable, ARM aarch64.*dynamically linked.*stripped', re.I), '64位 ARM 可执行文件', '二进制可执行文件'),
    (re.compile(r'ELF 64-bit LSB .*executable, ARM aarch64.*dynamically linked.*not stripped', re.I), '64 位 ARM 可执行文件', '二进 制可执行文件'),
    (re.compile(r'ELF 64-bit LSB .*executable, ARM aarch64.*statically linked', re.I), '64位 ARM 可执行文 件', '二进制可执行文件'),
    (re.compile(r'ELF 64-bit LSB executable, x86-64', re.I), '64位 x86 可执行文件', '二 进制可执行文件'),
    (re.compile(r'ELF 32-bit LSB executable', re.I), '32位 ARM 可执行文件', '二进制可执 行文件'),
    (re.compile(r'ELF 64-bit LSB shared object', re.I), '64位 动态链接库', '类别_动态链 接库类'),
    (re.compile(r'PE32 executable', re.I), 'Windows 32位 可执行文件', '二进制可执行文件'),
    (re.compile(r'PE32\+ executable', re.I), 'Windows 64位 可执行文件', '二进制可执行文 件'),
    (re.compile(r'Mach-O 64-bit executable', re.I), 'macOS 64位 可执行文件', '二进制可执行文件'),

    # 图片
    (re.compile(r'JPEG image', re.I), 'JPEG 图片', '类别_图片类'),
    (re.compile(r'PNG image', re.I), 'PNG 图片', '类别_图片类'),
    (re.compile(r'GIF image', re.I), 'GIF 图片', '类别_图片类'),
    (re.compile(r'BMP image', re.I), 'BMP 图片', '类别_图片类'),
    (re.compile(r'Web/P image', re.I), 'WebP 图片', '类别_图片类'),
    (re.compile(r'SVG', re.I), 'SVG 矢量图', '类别_图片类'),

    # 音频
    (re.compile(r'MPEG ADTS', re.I), 'MP3 音频', '类别_音频类'),
    (re.compile(r'FLAC audio', re.I), 'FLAC 音频', '类别_音频类'),
    (re.compile(r'WAVE audio', re.I), 'WAV 音频', '类别_音频类'),
    (re.compile(r'Ogg data.*Vorbis', re.I), 'OGG 音频', '类别_音频类'),

    # 视频
    (re.compile(r'ISO Media, MP4', re.I), 'MP4 视频', '类别_视频类'),
    (re.compile(r'Matroska data', re.I), 'MKV 视频', '类别_视频类'),
    (re.compile(r'AVI', re.I), 'AVI 视频', '类别_视频类'),
    (re.compile(r'QuickTime MOV', re.I), 'MOV 视频', '类别_视频类'),

    # 压缩包
    (re.compile(r'Zip archive', re.I), 'ZIP 压缩包', '压缩包合集'),
    (re.compile(r'gzip compressed', re.I), 'GZIP 压缩包', '压缩包合集'),
    (re.compile(r'bzip2 compressed', re.I), 'BZIP2 压缩包', '压缩包合集'),
    (re.compile(r'XZ compressed', re.I), 'XZ 压缩包', '压缩包合集'),
    (re.compile(r'7-zip archive', re.I), '7Z 压缩包', '压缩包合集'),
    (re.compile(r'RAR archive', re.I), 'RAR 压缩包', '压缩包合集'),
    (re.compile(r'tar archive', re.I), 'TAR 归档包', '压缩包合集'),

    # 文档
    (re.compile(r'PDF document', re.I), 'PDF 文档', '类别_文档类'),
    (re.compile(r'Microsoft Word', re.I), 'Word 文档', '类别_文档类'),
    (re.compile(r'Microsoft Excel', re.I), 'Excel 表格', '类别_文档类'),
    (re.compile(r'Microsoft PowerPoint', re.I), 'PowerPoint 演示稿', '类别_文档类'),
    (re.compile(r'SQLite 3.x database', re.I), 'SQLite 数据库', '类别_数据文件类'),

    # 纯文本（兜底）
    (re.compile(r'^ASCII text', re.I), 'ASCII 文本文件', '类别_文本文件类'),
    (re.compile(r'^UTF-8 Unicode text', re.I), 'UTF-8 文本文件', '类别_文本文件类'),
    (re.compile(r'^empty$', re.I), '空文件', '类别_文本文件类'),
]


def 调查文件(filepath):
    """返回文件类型的中文描述"""
    try:
        result = subprocess.run(['file', '-b', filepath], capture_output=True, text=True, encoding='utf-8', timeout=2)
        if result.returncode != 0:
            return f"错误: {result.stderr}"
        output = result.stdout.strip()
        if 'symbolic link to' in output:
            m = re.search(r'symbolic link to (.*)', output)
            if m:
                return f"符号链接 → {m.group(1)}"
        for 正则, 中文, _ in 规则表:
            if 正则.search(output):
                return 中文
        return output
    except:
        return "错误"


def 获取原始类型(filepath):
    """获取 file -b 原始输出"""
    try:
        result = subprocess.run(['file', '-b', filepath], capture_output=True, text=True, encoding='utf-8', timeout=2)
        return result.stdout.strip() if result.returncode == 0 else ""
    except:
        return ""


# --------------------- 主类 --------------------
class 组合技():
    __本文件名 = os.path.basename(__file__)
    主文件名, _ = os.path.splitext(__本文件名)

    def __init__(self, 文件路径, 模式, **kwargs):
        self.第一 = 文件路径
        self.第二 = 模式
        self.确认 = kwargs.get('确认', True)
        self.输出路径 = kwargs.get('输出路径', None)
        self.静默 = kwargs.get('静默', False)
        self.密码 = kwargs.get('密码', None)
        self.加密方式 = kwargs.get('加密方式', 'xor')

    def 打印(self, 文本, 颜色码=颜色.白色, 换行=True):
        if self.静默 and 颜色码 == 颜色.白色:
            return
        if 换行:
            print(f"{颜色码}{文本}{颜色.重置}")
        else:
            print(f"{颜色码}{文本}{颜色.重置}", end='')

    # -------------------- 工具方法 --------------------
    @staticmethod
    def _疯狂压缩文件(源文件, 输出路径):
        tar_临时 = os.path.join(tempfile.gettempdir(), f".{os.path.basename(源文件)}_tmp.tar")
        with tarfile.open(tar_临时, "w") as tar:
            tar.add(源文件, arcname=os.path.basename(源文件))
        with open(tar_临时, "rb") as f_in:
            with lzma.open(输出路径, "w", preset=9 | lzma.PRESET_EXTREME, check=lzma.CHECK_SHA256) as f_out:
                shutil.copyfileobj(f_in, f_out)
        os.remove(tar_临时)

    @staticmethod
    def _疯狂压缩目录(源目录, 输出路径):
        tar_临时 = os.path.join(tempfile.gettempdir(), f".{os.path.basename(源目录)}_tmp.tar")
        with tarfile.open(tar_临时, "w") as tar:
            tar.add(源目录, arcname=os.path.basename(源目录))
        with open(tar_临时, "rb") as f_in:
            with lzma.open(输出路径, "w", preset=9 | lzma.PRESET_EXTREME, check=lzma.CHECK_SHA256) as f_out:
                shutil.copyfileobj(f_in, f_out)
        os.remove(tar_临时)

    @staticmethod
    def 算大小(path, _visited=None, 文件积累列表=None):
        if _visited is None:
            _visited = set()
        try:
            real = os.path.realpath(path)
        except OSError:
            return 0
        if real in _visited:
            return 0
        _visited.add(real)
        大小 = 0
        try:
            with os.scandir(path) as 迭代:
                for 属性 in 迭代:
                    try:
                        stat_info = 属性.stat(follow_symlinks=False)
                        if stat_info.st_mode & 0o170000 == 0o040000:
                            大小 += 组合技.算大小(属性.path, _visited, 文件积累列表)
                        else:
                            大小 += stat_info.st_size
                            if 文件积累列表 is not None:
                                文件积累列表.append(属性.path)
                    except OSError:
                        continue
        except PermissionError:
            pass
        return 大小

    # -------------------- 加密/解密核心 --------------------
    def _xor_加密(self, 数据: bytes, 密码: str) -> bytes:
        """XOR 加密/解密"""
        密钥 = hashlib.sha256(密码.encode()).digest()
        return bytes([数据[i] ^ 密钥[i % len(密钥)] for i in range(len(数据))])

    # -------------------- 主体功能 --------------------
    def 管理(self):
        """基于真实文件类型分类"""
        所有文件夹 = set()
        for _, _, 文件夹 in 规则表:
            if 文件夹:
                所有文件夹.add(文件夹)
        for 文件夹 in 所有文件夹:
            os.makedirs(os.path.join(self.第一, 文件夹), exist_ok=True)

        移动记录 = []
        类型缓存 = {}
        for 文件 in os.listdir(self.第一):
            文件路径 = os.path.join(self.第一, 文件)
            if not os.path.isfile(文件路径) or 文件[0] == ".":
                continue
            # 获取正在运行的脚本的绝对路径
            本脚本路径 = os.path.realpath(__file__)
            # 获取当前遍历文件的绝对路径
            当前文件路径 = os.path.realpath(os.path.join(self.第一, 文件))

            if 当前文件路径 == 本脚本路径:
                continue
            if 文件路径 in 类型缓存:
                原文 = 类型缓存[文件路径]
            else:
                原文 = 获取原始类型(文件路径)
                类型缓存[文件路径] = 原文

            目标文件夹 = None
            for 正则, _, 文件夹 in 规则表:
                if 文件夹 and 正则.search(原文):
                    目标文件夹 = 文件夹
                    break

            if 目标文件夹:
                目标路径 = os.path.join(self.第一, 目标文件夹, 文件)
                if os.path.exists(目标路径):
                    base, ext = os.path.splitext(文件)
                    cnt = 1
                    while os.path.exists(os.path.join(self.第一, 目标文件夹, f"{base}_{cnt}{ext}")):
                        cnt += 1
                    目标路径 = os.path.join(self.第一, 目标文件夹, f"{base}_{cnt}{ext}")
                shutil.move(文件路径, 目标路径)
                移动记录.append((文件, 目标文件夹))
                if not self.静默:
                    self.打印(f"   📦 {文件} → {目标文件夹}", 颜色.绿色)
            #file不能识别的类型
            不常见 = {".wy":"类别_国产语言类"}
            _, 后缀 = os.path.splitext(文件路径)
            if 后缀 in [".wy"]:
                移动记录.append((文件, 不常见[后缀]))
                shutil.move(文件路径, os.path.join(self.第一,不常见[后缀]))
                if not self.静默:
                    self.打印(f"   📦 {文件} → {不常见[后缀]}", 颜色.绿色)
        for 文件夹 in 所有文件夹:
            p = os.path.join(self.第一, 文件夹)
            if os.path.exists(p) and not os.listdir(p):
                os.rmdir(p)

        if 移动记录:
            self.打印(f'✅ 整理完成，共处理 {len(移动记录)} 个文件', 颜色.绿色)
        else:
            self.打印('✅ 没有需要整理的文件', 颜色.绿色)

    def 智能压解(self):
        """基于文件真实类型进行压缩/解压"""
        if not os.path.exists(self.第一):
            self.打印(f"❌ 错误：'{self.第一}' 不存在", 颜色.红色)
            return

        原文 = 获取原始类型(self.第一)
        是压缩包 = False
        for 正则, _, 文件夹 in 规则表:
            if 文件夹 == '压缩包合集' and 正则.search(原文):
                是压缩包 = True
                break

        if 是压缩包:
            if self.输出路径:
                解压目录 = self.输出路径
            elif self.静默:
                解压目录 = '.'
            else:
                解压目录 = input('要解压到(默认当前目录): ').strip()
                if not 解压目录:
                    解压目录 = '.'
            try:
                shutil.unpack_archive(self.第一, 解压目录)
                self.打印(f'📦 解压完成 → {解压目录}', 颜色.绿色)
            except Exception:
                try:
                    with tarfile.open(self.第一, 'r:*') as tar:
                        tar.extractall(path=解压目录)
                    self.打印(f'📦 解压完成（tar方式） → {解压目录}', 颜色.绿色)
                except Exception as e:
                    self.打印(f'❌ 解压失败: {e}', 颜色.红色)
            return

        # 压缩分支
        if self.输出路径:
            放置地 = self.输出路径
        elif self.静默:
            放置地 = '.'
        else:
            放置地 = input('要压缩到(默认当前目录): ').strip()
            if not 放置地:
                放置地 = '.'

        时间戳 = time.strftime("%Y%m%d_%H%M%S")
        base_name = os.path.basename(self.第一)
        输出目录 = 放置地 if 放置地 else '.'
        os.makedirs(输出目录, exist_ok=True)

        if not self.静默:
            压缩模式 = input("要最强压缩吗？(y=极限lzma / 其他键=普通zip): ").strip().lower()
        else:
            压缩模式 = 'n'

        if os.path.isdir(self.第一):
            压缩包名 = os.path.join(输出目录, f'{base_name}_{时间戳}')
            if 压缩模式 == 'y':
                try:
                    组合技._疯狂压缩目录(self.第一, 压缩包名 + '.tar.xz')
                    self.打印(f'🗜️ 已最强压缩到: {压缩包名}.tar.xz', 颜色.绿色)
                except Exception as e:
                    self.打印(f'❌ 最强压缩失败: {e}', 颜色.红色)
            else:
                try:
                    shutil.make_archive(压缩包名, 'zip', self.第一)
                    self.打印(f'🗜️ 已压缩到: {压缩包名}.zip', 颜色.绿色)
                except Exception as e:
                    self.打印(f'❌ 压缩失败: {e}', 颜色.红色)
        else:
            压缩包名 = os.path.join(输出目录, f'{base_name}_{时间戳}')
            if 压缩模式 == 'y':
                try:
                    组合技._疯狂压缩文件(self.第一, 压缩包名 + '.tar.xz')
                    self.打印(f'🗜️ 已最强压缩到: {压缩包名}.tar.xz', 颜色.绿色)
                except Exception as e:
                    self.打印(f'❌ 最强压缩失败: {e}', 颜色.红色)
            else:
                with zipfile.ZipFile(压缩包名 + '.zip', 'w', zipfile.ZIP_DEFLATED) as zf:
                    zf.write(self.第一, base_name)
                self.打印(f'🗜️ 已压缩到: {压缩包名}.zip', 颜色.绿色)

    def 查文件(self):
        """查文件功能"""
        写入文件 = None
        if os.path.isdir(self.第一):
            所有文件列表 = []
            size = self.算大小(self.第一, 文件积累列表=所有文件列表)
        elif os.path.isfile(self.第一):
            size = os.path.getsize(self.第一)
            所有文件列表 = [self.第一]
        else:
            self.打印(f"❌ 错误：'{self.第一}' 既不是文件也不是目录", 颜色.红色)
            return

        self.打印(f"📁 {self.第一}", 颜色.青色)
        self.打印(f"♥文件类型: {调查文件(self.第一)}", 颜色.蓝色)
        self.打印(f"📊 总大小: {size/1024/1024:.2f} MB", 颜色.黄色)
        self.打印(f"📄 共 {len(所有文件列表)} 个文件", 颜色.蓝色)

        if self.静默:
            是否显示 = 'y'
            是否写入 = 'n'
        else:
            是否显示 = input(f'一共有{len(所有文件列表)}个文件，请问要显示他们吗？(y或者n): ').strip().lower()
            是否写入 = input(f'请问要将他们写入文件吗？(y或者n): ').strip().lower()
            if 是否写入 == 'y':
                写入文件 = input('请输入要写入文件名或者路径: ').strip()

        if 是否显示 == 'y':
            self.打印("", 颜色.白色)
            for 所有文件 in 所有文件列表:
                print(f"   {所有文件}")
            self.打印("", 颜色.白色)
        elif not self.静默:
            print("OK")

        if 写入文件:
            try:
                with open(写入文件, 'a', encoding='utf-8') as f:
                    f.write(f'{self.第一}中的文件:\n')
                    f.write(f"总大小: {size/1024/1024:.2f}MB\n")
                    f.write(f"共 {len(所有文件列表)} 个文件\n")
                    f.write('-' * 50 + '\n')
                    f.write('\n'.join(所有文件列表))
                self.打印(f"✅ 已写入文件: {写入文件}", 颜色.绿色)
            except Exception as e:
                self.打印(f"❌ 写入失败: {e}", 颜色.红色)

    def 加密(self):
        """加密/解密文件"""
        if not self.密码:
            self.打印("❌ 错误：请使用 -z <密码> 指定密码", 颜色.红色)
            return

        是否解密 = self.第一.endswith('.enc')
        if self.输出路径:
            输出文件 = self.输出路径
        else:
            输出文件 = self.第一[:-4] if 是否解密 else self.第一 + '.enc'

        try:
            with open(self.第一, 'rb') as f:
                数据 = f.read()
            结果 = self._xor_加密(数据, self.密码)
            with open(输出文件, 'wb') as f:
                f.write(结果)
            self.打印(f"🔒 {'解' if 是否解密 else '加'}密完成: {输出文件}", 颜色.绿色)
        except Exception as e:
            self.打印(f"❌ 操作失败: {e}", 颜色.红色)

    def 编译(self):
        """根据文件类型自动查找对应的编译器/解释器并执行"""
        if not os.path.isfile(self.第一):
            self.打印('❌ 错误：文件不存在', 颜色.红色)
            return

        编译命令映射 = {
            "Python 脚本": ["python3", "python"],
            "Ruby 脚本": ["ruby"],
            "Perl 脚本": ["perl"],
            "Lua 脚本": ["lua"],
            "PHP 脚本": ["php"],
            "JavaScript 源码": ["node"],
            "TypeScript 源码": ["tsc"],
            "C 源码": ["gcc", "clang", "tcc"],
            "C++ 源码": ["g++", "clang++"],
            "Rust 源码": ["rustc"],
            "Go 源码": ["go"],
            "Java 源码": ["javac"],
            "Bash Shell 脚本": ["bash"],
            "Shell 脚本": ["sh"],
        }

        原文 = 获取原始类型(self.第一)
        文件类型 = None
        for 正则, 类型, _ in 规则表:
            if 正则.search(原文):
                文件类型 = 类型
                break


        if not 文件类型:
            # 垫底机制：靠后缀名识别
            _, 后缀 = os.path.splitext(self.第一)
            后缀映射 = {
                '.py': 'Python 脚本',
                '.sh': 'Shell 脚本',
                '.bash': 'Bash Shell 脚本',
                '.rb': 'Ruby 脚本',
                '.pl': 'Perl 脚本',
                '.lua': 'Lua 脚本',
                '.php': 'PHP 脚本',
                '.js': 'JavaScript 源码',
                '.ts': 'TypeScript 源码',
                '.css': 'CSS 样式表',
                '.html': 'HTML 文档',
                '.json': 'JSON 数据',
                '.xml': 'XML 文档',
                '.yaml': 'YAML 数据',
                '.md': 'Markdown 文档',
                '.c': 'C 源码',
                '.cpp': 'C++ 源码',
                '.rs': 'Rust 源码',
                '.go': 'Go 源码',
                '.java': 'Java 源码',
            }
            文件类型 = 后缀映射.get(后缀)
            if not 文件类型:
                self.打印(f'❌ 无法识别文件类型', 颜色.红色)
                return
        self.打印(f"📄 文件类型: {文件类型}", 颜色.青色)

        命令列表 = 编译命令映射.get(文件类型)
        if not 命令列表:
            self.打印(f"⚠️ 该类型不需要编译: {文件类型}", 颜色.黄色)
            return

        可用命令 = None
        for 命令 in 命令列表:
            if shutil.which(命令):
                可用命令 = 命令
                break

        if not 可用命令:
            self.打印(f"❌ 未找到编译器/解释器: {', '.join(命令列表)}", 颜色.红色)
            return

        self.打印(f"✅ 使用命令: {可用命令}", 颜色.绿色)

        文件名 = os.path.basename(self.第一)
        文件名无后缀 = os.path.splitext(文件名)[0]
        命令参数 = [可用命令]

        if 文件类型 in ["C 源码", "C++ 源码"]:
            命令参数.append(self.第一)
            if self.输出路径:
                命令参数.extend(["-o", self.输出路径])
            else:
                命令参数.extend(["-o", 文件名无后缀])
        elif 文件类型 in ["Go 源码"]:
            命令参数.append("build")
            if self.输出路径:
                命令参数.extend(["-o", self.输出路径])
            else:
                命令参数.extend(["-o", 文件名无后缀])
            命令参数.append(self.第一)
        else:
            命令参数.append(self.第一)

        try:
            self.打印(f"🔧 执行: {' '.join(命令参数)}\n", 颜色.青色)
            result = subprocess.run(命令参数, capture_output=True, text=True)
            if result.stdout:
                print(result.stdout)
            if result.stderr:
                self.打印(result.stderr, 颜色.黄色)
            if result.returncode == 0:
                self.打印("✅ 执行成功", 颜色.绿色)
            else:
                self.打印(f"❌ 执行失败，返回码: {result.returncode}", 颜色.红色)
        except Exception as e:
            self.打印(f"❌ 执行出错: {e}", 颜色.红色)

    def 备份(self):
        self.打印("⚠️ 备份功能已弃用", 颜色.黄色)

    def 执行(self):
        if self.第二 == "文件管理":
            self.管理()
        elif self.第二 == "压缩解压":
            self.智能压解()
        elif self.第二 == "查文件":
            self.查文件()
        elif self.第二 == "备份":
            self.备份()
        elif self.第二 == "编译":
            self.编译()
        elif self.第二 == "加密":
            self.加密()
        else:
            self.打印('❌ 错误，没有此功能', 颜色.红色)


# -------------------- 命令行入口 --------------------
if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"{颜色.黄色}用法: 组合技 <路径> <模式>{颜色.重置}")
        print(f"  模式: 文件管理 | 压缩解压 | 查文件 | 备份 | 编译 | 加密")
        print(f"  选项: -y 跳过确认  -o 输出目录  -q 静默模式  -z <密码>")
        sys.exit(1)

    路径 = sys.argv[1]
    模式输入 = sys.argv[2]

    模式映射 = {
        '文件管理': '文件管理', '文件管': '文件管理', '管理': '文件管理','文件整理': '文件管理','整理': '文件管理',
        '压缩解压': '压缩解压', '压缩': '压缩解压', '解压': '压缩解压',
        '查文件': '查文件', '查': '查文件', '大小': '查文件',
        '备份': '备份',
        '编译': '编译', '运行': '编译',
        '加密': '加密', '解密': '加密',
    }
    模式 = 模式映射.get(模式输入)
    if not 模式:
        print(f"{颜色.红色}❌ 错误: '{模式输入}' 不是有效模式{颜色.重置}")
        sys.exit(1)

    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("-y", "--yes", action="store_true", help="跳过确认")
    parser.add_argument("-o", "--output", dest="输出路径", help="输出目录或文件")
    parser.add_argument("-q", "--quiet", action="store_true", help="静默模式")
    parser.add_argument("-z", "--zzh", dest="密码", help="加密密码")

    try:
        args = parser.parse_args(sys.argv[3:])
    except SystemExit:
        sys.exit(1)

    if not args.yes and not args.quiet:
        try:
            确认 = input(f'确认要在 {路径} 执行 {模式} 吗？(y/n): ')
            if 确认.lower() != 'y':
                print("已取消")
                sys.exit(0)
        except KeyboardInterrupt:
            print("\n已取消")
            sys.exit(0)

    工具 = 组合技(
        路径, 模式,
        确认=args.yes,
        输出路径=args.输出路径 if hasattr(args, '输出路径') else None,
        静默=args.quiet,
        密码=args.密码,
        加密方式='xor'
    )

    try:
        工具.执行()
    except KeyboardInterrupt:
        print("\n用户中断")
        sys.exit(0)

# 老子的脚本爱咋咋地
