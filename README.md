# B站弹幕转ASS字幕工具

将B站（bilibili.com）视频、番剧、电影的弹幕转换为ASS字幕文件，可在本地播放器（IINA、Infuse、VLC等）中加载实现弹幕效果。

支持：普通视频（BV/AV号）、番剧（EP/SS号）、电影等所有B站内容的弹幕导出。

## 特性

- ✨ 支持滚动弹幕（从右向左）
- 🎨 保留弹幕原始颜色
- 📍 支持顶部和底部固定弹幕
- 🚫 智能轨道分配，避免弹幕重叠
- 🎬 自定义视频分辨率
- 💾 支持从本地XML文件转换
- 📺 支持番剧/电影弹幕（EP/SS号）⭐ 新增

## 安装

**无需安装任何依赖！** 本工具使用Python 3标准库，开箱即用。

```bash
# 直接使用，无需安装
python3 bilibili_danmu_to_ass.py --help
```

## 使用方法

### 1. 使用BV号获取弹幕（普通视频）

```bash
python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD
```

### 2. 使用AV号获取弹幕（老式视频）

```bash
python bilibili_danmu_to_ass.py --aid 170001
```

### 3. 使用EP号获取弹幕（番剧/电影）⭐ 新增

```bash
# 从 https://www.bilibili.com/bangumi/play/ep1482617 获取弹幕
python bilibili_danmu_to_ass.py --epid 1482617
# 或者带 ep 前缀
python bilibili_danmu_to_ass.py --epid ep1482617

# 实例：获取《唐探1900》的弹幕
python bilibili_danmu_to_ass.py --epid 1482617 -o 唐探1900.ass
```

### 4. 使用SS号获取弹幕（番剧整季，获取第一集）⭐ 新增

```bash
python bilibili_danmu_to_ass.py --ssid 12345
# 或者带 ss 前缀
python bilibili_danmu_to_ass.py --ssid ss12345
```

### 5. 指定输出文件名

```bash
python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD -o my_danmaku.ass
```

### 6. 自定义视频分辨率（适配不同分辨率的视频）

```bash
# 4K视频
python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD --width 3840 --height 2160

# 720P视频
python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD --width 1280 --height 720
```

### 7. 从本地XML文件转换

如果你已经有弹幕XML文件：

```bash
python bilibili_danmu_to_ass.py --xml danmaku.xml
```

## 如何获取视频ID？

### 普通视频

- **BV号**: 打开B站视频页面，地址栏中的 `BV1xx411c7mD` 就是BV号
  - 例如: `https://www.bilibili.com/video/BV1xx411c7mD/` → BV号是 `BV1xx411c7mD`

- **AV号**: 老式B站视频地址中的数字
  - 例如: `https://www.bilibili.com/video/av170001/` → AV号是 `170001`

### 番剧/电影 ⭐ 新增

- **EP号**: 番剧或电影单集的ID（推荐）
  - 例如: `https://www.bilibili.com/bangumi/play/ep1482617` → EP号是 `1482617`
  - 使用: `python bilibili_danmu_to_ass.py --epid 1482617`
  - 💡 **提取技巧**: URL中 `/ep` 后面的数字就是EP号

- **SS号**: 番剧或电影整季的ID（会获取第一集）
  - 例如: `https://www.bilibili.com/bangumi/play/ss12345` → SS号是 `12345`
  - 使用: `python bilibili_danmu_to_ass.py --ssid 12345`
  - 💡 **提取技巧**: URL中 `/ss` 后面的数字就是SS号

### 📌 快速提取ID技巧

1. 打开B站视频/番剧页面
2. 查看浏览器地址栏：
   - 普通视频: `/video/BV...` → 复制BV号
   - 番剧/电影: `/bangumi/play/ep...` → 复制ep后面的数字
3. 运行对应命令即可

## 在播放器中使用字幕

### IINA (macOS)

1. 打开视频文件
2. 右键点击播放器 → 字幕 → 加载字幕文件
3. 选择生成的 `.ass` 文件

或者将 `.ass` 文件和视频文件放在同一目录下，使用相同的文件名（扩展名除外），IINA会自动加载。

### Infuse (macOS/iOS/tvOS)

1. 将 `.ass` 字幕文件和视频文件放在同一目录
2. 确保文件名相同（扩展名除外）
   - 例如: `movie.mp4` 和 `movie.ass`
3. Infuse 会自动识别并加载字幕

### VLC (跨平台)

1. 打开视频文件
2. 菜单栏 → 字幕 → 添加字幕文件
3. 选择生成的 `.ass` 文件

### PotPlayer (Windows)

1. 右键点击播放器
2. 字幕 → 打开字幕
3. 选择生成的 `.ass` 文件

## 参数说明

```
--bvid        B站视频BV号（普通视频）
--aid         B站视频AV号（老式视频）
--epid        番剧/电影EP号（单集）⭐ 新增
--ssid        番剧/电影SS号（整季）⭐ 新增
--cid         视频分P的cid（可选）
-o, --output  输出文件名（默认：danmaku.ass）
--width       视频宽度（默认：1920）
--height      视频高度（默认：1080）
--xml         从本地XML文件读取弹幕
```

## 工作原理

1. **获取弹幕**: 通过B站API获取视频/番剧/电影的弹幕XML数据（自动识别BV/AV/EP/SS号）
2. **解析弹幕**: 解析XML，提取弹幕内容、时间、颜色、类型等信息
3. **轨道分配**: 智能分配弹幕显示轨道，避免重叠
4. **生成ASS**: 将弹幕转换为ASS字幕格式，使用 `\move` 特效实现滚动效果
5. **保存文件**: 输出为UTF-8编码的 `.ass` 文件

## 弹幕类型支持

- ✅ 滚动弹幕（类型1-3）- 从右向左滚动
- ✅ 顶部固定弹幕（类型5）- 显示在顶部
- ✅ 底部固定弹幕（类型4）- 显示在底部
- ⚠️  逆向弹幕（类型6）- 当作普通滚动处理
- ❌ 高级弹幕（类型7-8）- 暂不支持

## 注意事项

1. **分辨率匹配**: 建议根据实际视频分辨率调整 `--width` 和 `--height` 参数，以获得最佳显示效果
2. **弹幕数量**: 弹幕过多可能影响播放性能，建议在性能较好的设备上使用
3. **字幕编码**: 输出文件使用UTF-8 with BOM编码，确保中文正常显示
4. **API限制**: B站可能对API访问有频率限制，建议合理使用

## 故障排除

### 获取弹幕失败

- 检查网络连接
- 确认BV号/AV号/EP号/SS号正确
- 某些视频可能没有弹幕或弹幕被关闭
- 番剧/电影可能有地区限制或需要会员权限

### 字幕乱码

- 确保播放器支持UTF-8编码
- 尝试使用不同的播放器

### 弹幕位置不对

- 调整 `--width` 和 `--height` 参数与视频分辨率匹配
- 不同播放器可能有细微差异

## 开源协议

MIT License

## 贡献

欢迎提交Issue和Pull Request！

