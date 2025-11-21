#!/bin/bash
# B站弹幕转字幕示例脚本

echo "=== B站弹幕转ASS字幕示例 ==="
echo ""
echo "请输入视频BV号（例如：BV1xx411c7mD）："
read bvid

if [ -z "$bvid" ]; then
    echo "错误：BV号不能为空"
    exit 1
fi

echo ""
echo "请输入视频分辨率（留空使用默认1920x1080）："
echo "常用选项："
echo "  1) 1920x1080 (1080P，默认)"
echo "  2) 1280x720  (720P)"
echo "  3) 3840x2160 (4K)"
echo "  4) 自定义"
echo ""
read -p "请选择 [1-4]: " resolution_choice

case $resolution_choice in
    2)
        width=1280
        height=720
        ;;
    3)
        width=3840
        height=2160
        ;;
    4)
        read -p "请输入宽度: " width
        read -p "请输入高度: " height
        ;;
    *)
        width=1920
        height=1080
        ;;
esac

echo ""
echo "开始转换..."
python3 bilibili_danmu_to_ass.py --bvid "$bvid" --width $width --height $height

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ 转换成功！"
    echo ""
    echo "使用方法："
    echo "1. 在IINA中：右键 → 字幕 → 加载字幕文件 → 选择 ${bvid}.ass"
    echo "2. 在Infuse中：将字幕文件和视频文件放在同一目录，使用相同文件名"
    echo "3. 在VLC中：菜单栏 → 字幕 → 添加字幕文件 → 选择 ${bvid}.ass"
else
    echo ""
    echo "✗ 转换失败，请检查错误信息"
fi

