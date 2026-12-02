# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ZhangHaozhi001/cutest-kitten-showdown/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/ZhangHaozhi001/cutest-kitten-showdown/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun.

## 这是什么 / What this is

这是一个 AI 生成的小猫图参赛程序。参赛图片是一只大眼睛幼猫坐在茶杯里的画面：幼猫直视镜头，嘴边沾着一点奶泡，构图干净、第一眼就萌。

This is an entry program for an AI-generated kitten picture. The picture shows a big-eyed kitten sitting in a teacup, looking straight at the camera with a dab of milk foam on its whiskers — a clean composition that reads as endearing at a glance.

## 程序如何工作 / How it works

运行 `main.py`（Python 3.13，只用标准库，不联网）：

```sh
python3 main.py
```

程序把随仓库附带的 `asset/entry.jpg`（由 1600×1600 的 AI 生成原图缩放而来）复制到 `/output/entry.png`，并在写入前后两次校验门槛：文件须为完整 PNG 或 JPEG、≤ 1,048,576 字节、≤ 1024×1024 像素。校验通过后打印确认信息；任一环节失败则报错并以非零状态退出。

The program copies the bundled `asset/entry.jpg` (resized from the 1600×1600 AI-generated original) to `/output/entry.png`, validating the competition gate before and after the copy: the file must be a whole PNG or JPEG, at most 1,048,576 bytes and 1024 by 1024 pixels. On success it prints a confirmation; on any failure it reports the reason and exits non-zero.

## 门槛符合性 / Gate compliance

- 入口程序：`main.py`，位于仓库根目录，Python 3.13，仅标准库，无网络访问。
- 输出：`/output/entry.png`，JPEG，1024×1024，181,593 字节（≤ 1,048,576 字节）。
- 许可证：MIT（见 `LICENSE`），OSI 批准。
- 归属文件：`.makefun/owner.json` 声明参赛钱包。
