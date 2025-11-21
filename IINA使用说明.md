# IINA 字幕显示问题排查

## 1. 确认字幕已加载

在 IINA 中：
1. 右键点击播放器
2. **字幕** → 查看是否有 **test.ass** 选项
3. 确保该字幕已被勾选

## 2. 检查字幕轨道

有时字幕会被加载但未激活：
1. 点击右侧工具栏的 **字幕图标**（CC）
2. 选择 **test.ass** 轨道
3. 或使用快捷键 **Command + U** 切换字幕轨道

## 3. 调整字幕样式设置

如果字幕颜色和背景色太接近：
1. 打开 **IINA 偏好设置** → **字幕**
2. 调整以下选项：
   - **字体大小**: 调大一些
   - **描边宽度**: 增加描边
   - **背景不透明度**: 增加以便看清
   - **文字颜色**: 确保可见

## 4. 确认视频分辨率匹配

字幕文件使用的分辨率是 **1920x1080**。如果视频分辨率不同：
```bash
# 重新生成匹配视频分辨率的字幕
python3 bilibili_danmu_to_ass.py --bvid BV1xx411c7mD --width 1280 --height 720 -o test_720p.ass

# 然后压缩
python3 compress_danmaku_v2.py test_720p.ass test_720p.ass 10 2.5
```

## 5. 测试字幕文件

使用任意视频测试字幕：
```bash
# 在终端中用IINA打开视频并加载字幕
open -a IINA your_video.mp4 --args --sub-file=test.ass
```

## 6. 检查字幕延迟

如果字幕时间不对：
1. 在 IINA 中按 **Z** 键 - 字幕提前
2. 按 **X** 键 - 字幕延后
3. 或右键 → **字幕** → **字幕延迟**

## 7. 查看字幕内容

确认字幕文件格式正确：
```bash
# 查看前几行
head -30 test.ass

# 统计弹幕数量
grep -c "^Dialogue:" test.ass
```

## 8. 强制重新加载

1. 在 IINA 中完全移除字幕
2. 退出 IINA
3. 重新打开视频
4. 重新加载字幕文件

## 9. 检查文件编码

确保文件是 UTF-8 编码：
```bash
file test.ass
```

应该显示：`test.ass: UTF-8 Unicode (with BOM) text`

## 10. 尝试其他播放器

如果 IINA 还是不行，试试：
- **VLC**: 打开 → 字幕 → 添加字幕文件
- **mpv**: `mpv your_video.mp4 --sub-file=test.ass`

## 当前字幕文件信息

- **文件**: test.ass
- **弹幕数量**: 3600条
- **时间范围**: 0-10秒开始，持续4-8秒
- **分辨率**: 1920x1080
- **编码**: UTF-8 with BOM

