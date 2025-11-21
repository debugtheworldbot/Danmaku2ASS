# 快速开始指南

## 安装步骤

### ✨ 无需安装！

本工具使用Python 3标准库（urllib、xml.etree、json等），不需要安装任何第三方依赖包。

只要你的系统安装了 Python 3.7 或更高版本，就可以直接使用：

```bash
# 检查Python版本
python3 --version

# 直接使用
python3 bilibili_danmu_to_ass.py --help
```

## 使用示例

### 方法1：使用交互式脚本（推荐新手）

```bash
./example.sh
```

然后按照提示输入BV号和分辨率即可。

### 方法2：直接使用命令行

#### 示例1：获取普通视频的弹幕

假设你想下载这个视频的弹幕：`https://www.bilibili.com/video/BV1uv411q7Mv/`

BV号是 `BV1uv411q7Mv`，执行：

```bash
python3 bilibili_danmu_to_ass.py --bvid BV1uv411q7Mv
```

这会生成 `BV1uv411q7Mv.ass` 文件。

#### 示例2：获取番剧/电影的弹幕 ⭐ 新增

假设你想下载《唐探1900》的弹幕：`https://www.bilibili.com/bangumi/play/ep1482617`

EP号是 `1482617`，执行：

```bash
python3 bilibili_danmu_to_ass.py --epid 1482617
```

这会生成 `ep1482617.ass` 文件。

#### 示例3：指定输出文件名

```bash
python3 bilibili_danmu_to_ass.py --bvid BV1uv411q7Mv -o my_video_danmaku.ass
python3 bilibili_danmu_to_ass.py --epid 1482617 -o 唐探1900.ass
```

#### 示例4：4K视频（3840x2160）

```bash
python3 bilibili_danmu_to_ass.py --bvid BV1uv411q7Mv --width 3840 --height 2160
```

#### 示例5：720P视频（1280x720）

```bash
python3 bilibili_danmu_to_ass.py --bvid BV1uv411q7Mv --width 1280 --height 720
```

## 在播放器中加载字幕

### IINA (macOS) - 推荐

**方法1：自动加载**
1. 将生成的 `.ass` 文件和视频文件放在同一目录
2. 确保文件名相同（除了扩展名）
   ```
   my_video.mp4
   my_video.ass
   ```
3. 用IINA打开视频，字幕会自动加载

**方法2：手动加载**
1. 用IINA打开视频
2. 右键点击播放器画面
3. 字幕 → 加载外挂字幕文件...
4. 选择生成的 `.ass` 文件

### Infuse (iOS/tvOS/macOS)

1. 将 `.ass` 文件和视频文件放在同一位置
2. 文件名必须相同（扩展名除外）
3. Infuse会自动识别并加载字幕
4. 播放时点击字幕按钮选择显示

### VLC (Windows/macOS/Linux)

1. 打开视频文件
2. 菜单栏：字幕 → 添加字幕文件...
3. 选择生成的 `.ass` 文件

### MPlayer/mpv (命令行)

```bash
mpv video.mp4 --sub-file=BV1uv411q7Mv.ass
```

## 常见问题

### Q1: 如何找到视频/番剧的ID？

打开B站页面，查看浏览器地址栏：

**普通视频:**
- `https://www.bilibili.com/video/BV1xx411c7mD/` → BV号是 `BV1xx411c7mD`
- 复制BV号时不要包含前面的斜杠

**番剧/电影:** ⭐ 新增
- `https://www.bilibili.com/bangumi/play/ep1482617` → EP号是 `1482617`
- `https://www.bilibili.com/bangumi/play/ss12345` → SS号是 `12345`
- 只需复制数字部分即可

### Q2: 弹幕显示位置不对怎么办？

弹幕位置取决于视频分辨率设置。请使用 `--width` 和 `--height` 参数匹配你的视频实际分辨率。

查看视频分辨率：
- IINA：右键 → 视频 → 查看视频信息
- VLC：工具 → 媒体信息 → 编解码器
- macOS：选中视频文件 → Command+I

### Q3: 字幕乱码怎么办？

确保播放器支持UTF-8编码。主流播放器（IINA、VLC、Infuse）都支持。

### Q4: 弹幕太多，影响观看怎么办？

可以在播放器中调整字幕的透明度：
- IINA：偏好设置 → 字幕 → 不透明度
- VLC：工具 → 效果和滤镜 → 字幕/OSD → 不透明度

### Q5: 可以只保留部分弹幕吗？

目前工具会导出所有弹幕。你可以：
1. 用文本编辑器打开 `.ass` 文件
2. 手动删除不需要的弹幕行（以 `Dialogue:` 开头的行）

### Q6: 支持哪些类型的弹幕？

- ✅ 滚动弹幕（最常见）
- ✅ 顶部固定弹幕
- ✅ 底部固定弹幕
- ❌ 高级弹幕（代码弹幕）暂不支持

### Q7: 获取弹幕时报错 "获取视频信息失败"

可能原因：
1. BV号输入错误
2. 视频已被删除或设为私密
3. 网络连接问题
4. B站API暂时不可用

## 高级用法

### 批量转换多个视频

创建一个文本文件 `bv_list.txt`，每行一个BV号：

```
BV1uv411q7Mv
BV1xx411c7mD
BV1yy411c7mE
```

然后使用脚本批量处理：

```bash
while read bvid; do
    python3 bilibili_danmu_to_ass.py --bvid "$bvid"
done < bv_list.txt
```

### 批量转换番剧多集 ⭐ 新增

创建一个文本文件 `ep_list.txt`，每行一个EP号：

```
1482617
1482618
1482619
```

然后批量处理：

```bash
while read epid; do
    python3 bilibili_danmu_to_ass.py --epid "$epid"
done < ep_list.txt
```

### 保存弹幕XML以便离线转换

```bash
# 先下载XML
curl "https://comment.bilibili.com/123456.xml" -o danmaku.xml

# 离线转换
python3 bilibili_danmu_to_ass.py --xml danmaku.xml -o output.ass
```

### 自定义弹幕参数

如果你懂Python，可以修改 `bilibili_danmu_to_ass.py` 中的参数：

- `self.danmaku_height`: 弹幕高度（默认50像素）
- `self.scroll_time`: 滚动时间（默认8秒）
- 字体大小在ASS_HEADER中的 `Fontsize` 参数（默认45）

## 技术细节

### ASS字幕格式

ASS (Advanced SubStation Alpha) 是一种高级字幕格式，支持：
- 精确的位置控制
- 动画效果（移动、淡入淡出）
- 多种字体样式和颜色
- 特效渲染

### 弹幕轨道算法

工具使用智能轨道分配算法避免弹幕重叠：
1. 根据屏幕高度计算可用轨道数
2. 为每条弹幕分配空闲轨道
3. 记录轨道占用时间
4. 如果所有轨道都被占用，允许重叠（保证弹幕不丢失）

### 弹幕移动效果

使用ASS的 `\move` 标签实现滚动：
```
\move(1920, y, -500, y)
```
表示从屏幕右侧(x=1920)移动到屏幕左侧外(x=-500)

## 贡献和反馈

如有问题或建议，欢迎提Issue！

