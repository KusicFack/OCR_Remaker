# 利用 PaddleOCR 生成可编辑文本 PDF

## 1. 安装步骤
参考[官方安装指南](https://www.paddlepaddle.org.cn/install/quick?docurl=/documentation/docs/zh/develop/install/pip/windows-pip.html)先完成 PaddlePaddle 安装。下面是 Windows 平台常见两种配置的安装命令：

- Windows 有 NVIDIA GPU（测试样本为最新驱动 30 系显卡，选用 CUDA 12.9） 

    `python -m pip install paddlepaddle-gpu -i https://www.paddlepaddle.org.cn/packages/stable/cu129/`

- Windows 无 NVIDA GPU

    `python -m pip install paddlepaddle -i https://www.paddlepaddle.org.cn/packages/stable/cpu/`

接下来安装 PaddleOCR（此版本仅包含基础文字识别功能，返回文字位置坐标和文本内容）：

`python -m pip install paddleocr`

PaddleOCR 全量版本安装见[官方指南](https://github.com/PaddlePaddle/PaddleOCR/blob/main/readme/README_cn.md)。

## 2. 使用方法
TODO，打算后面开发一个小的 GUI 界面，先鸽着🕊️

可自行尝试使用 PDF_OCR.py 脚本

## 3. 效果展示
|原图片 PDF|识别重建后 PDF|
|:--:|:--:|
|![](src/origin_fig.jpeg)<br>图片质量不高，Acrobat 等软件识别文字错误率极高|![](src/OCR_fig.jpg)<br>PDF 上文字可直接复制或编辑，利好文字摘录|
|查看[原 PDF 样本](src/origin.pdf)|查看[OCR 重建 PDF 样本](src/OCR.pdf)|


## 警告/报错解决方法
### 1. 运行出现  `UserWarning: No ccache found. Please be aware that recompiling all source files may be required. You can download and install ccache from: https://github.com/ccache/ccache/blob/master/doc/INSTALL.md`
这是因为缺少了 Ccache 工具，用于建立编译器缓存以加速重编译过程。下载 [ccache-x.xx-windows-x86_64.zip](https://github.com/ccache/ccache/releases) 解压后将 ccache.exe 路径添加到环境变量 PATH 中即可。
