# 字幕格式转换器 (Subtitle Converter)

[![CI](https://github.com/solcat1007/subtitle-converter/actions/workflows/ci.yml/badge.svg)](https://github.com/solcat1007/subtitle-converter/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-success)
![License](https://img.shields.io/badge/license-MIT-green)

SRT / VTT / ASS(SSA) 三种字幕格式互相转换。

## 功能

- 拖拽或浏览选择文件，支持批量转换
- 转换前可预览原始内容与结果对比
- 编码自动检测：UTF-8 / UTF-8-BOM / GBK / GB18030 / BIG5 / UTF-16
- 内置中英文双语切换
- **v2.0**：命令行模式、时间轴偏移、目录批量扫描、字幕分析、进度提示

## 运行

图形界面（默认）：

```bash
python subtitle_converter.py
```

零外部依赖，仅需 Python 标准库 + tkinter。

## v2.0 更新说明

### 1. 全新命令行模式
无需图形环境即可转换，适合脚本与 CI 集成：

```bash
# 单文件转换
python subtitle_converter.py -i input.srt -o output.vtt --to vtt

# 时间轴偏移（支持 1.5 / -2 / 500ms / 2m30s / 00:00:01,500）
python subtitle_converter.py -i input.srt --to srt --offset -1.5

# 批量扫描目录（--recursive 递归子目录），进度条实时显示
python subtitle_converter.py -i ./subs --to srt --batch --recursive -o ./out

# 仅分析字幕信息，不写出文件
python subtitle_converter.py -i input.ass --info
```

新增参数：`--offset`、`--encoding`、`--batch`、`--recursive`、`--overwrite`、`--info`、`--no-progress`、`--gui`、`--easter`。

### 2. 时间轴偏移
GUI 与 CLI 均支持整体前进/后退，偏移后自动裁掉负时间并按开始时间重排条目。

### 3. 批量扫描与进度提示
CLI 支持传入目录或通配符，自动去重并输出进度条；批量失败会逐条汇总，不中断其他文件。

### 4. 编码检测增强
新增 GB18030、BIG5 检测，CLI 可通过 `--encoding` 手动指定源编码。

### 5. 字幕分析 `--info`
输出格式、编码、条数、总时长、字数与重叠条目数，便于快速排查问题字幕。

## 彩蛋秘籍

| 入口 | 触发方式 | 效果 |
| --- | --- | --- |
| `--easter` | 命令行运行 `python subtitle_converter.py --easter` | 输出 SOLCAT ASCII 署名与隐藏提示 |
| 彩蛋偏移 | 任意字幕 `--offset 42` | 试试看，答案就藏在偏移里 ;) |

通用秘籍（GUI/其他 SOLCAT 项目）：↑↑↓↓←→←→BA、连点标题 5 次、输入 `solcat`、Ctrl+Shift+T。

## 测试数据

`tests/` 目录下有 `test_ass.ass`、`test_srt.srt`、`test_vtt.vtt` 三个样例文件，
可直接用于验证转换效果。

## 注意事项

- ASS 字幕的样式、特效、定位信息在转换为 SRT/VTT 时会丢失（后两者不支持）
- ASS → SRT 时会剥离所有 `{}` 特效标签
- 在非 Windows 平台上拖拽功能不可用，但浏览选择与命令行转换完全正常
