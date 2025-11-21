#!/usr/bin/env python3
"""
B站弹幕转ASS字幕工具
将B站视频弹幕导出为ASS字幕文件，可在本地播放器中加载
"""

import xml.etree.ElementTree as ET
import argparse
import re
from datetime import timedelta
from typing import List, Dict, Tuple
import urllib.request
import urllib.error
import json
import gzip
import zlib
import ssl


class DanmakuConverter:
    """弹幕转换器"""
    
    # ASS字幕文件头模板
    ASS_HEADER = """[Script Info]
Title: Bilibili Danmaku
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Danmaku,Arial,45,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    def __init__(self, video_width=1920, video_height=1080):
        self.video_width = video_width
        self.video_height = video_height
        self.danmaku_height = 50  # 每条弹幕的高度
        self.scroll_time = 8  # 滚动弹幕的持续时间（秒）
        
        # 创建SSL上下文，绕过证书验证
        self.ssl_context = ssl.create_default_context()
        self.ssl_context.check_hostname = False
        self.ssl_context.verify_mode = ssl.CERT_NONE
        
    def get_danmaku_xml(self, bvid: str = None, aid: str = None, cid: str = None, epid: str = None, ssid: str = None) -> str:
        """
        获取B站弹幕XML数据
        
        Args:
            bvid: B站视频BV号
            aid: B站视频AV号
            cid: 视频分P的cid（如果不提供会自动获取第一个分P）
            epid: 番剧/电影的 episode ID (ep开头)
            ssid: 番剧/电影的 season ID (ss开头)
        
        Returns:
            弹幕XML字符串
        """
        # 如果没有cid，需要先获取cid
        if not cid:
            if epid:
                cid = self._get_cid_from_epid(epid)
            elif ssid:
                cid = self._get_cid_from_ssid(ssid)
            elif bvid:
                cid = self._get_cid_from_bvid(bvid)
            elif aid:
                cid = self._get_cid_from_aid(aid)
            else:
                raise ValueError("必须提供bvid、aid、epid或ssid")
        
        # 获取弹幕
        danmaku_url = f"https://comment.bilibili.com/{cid}.xml"
        req = urllib.request.Request(
            danmaku_url,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept-Encoding': 'gzip, deflate'
            }
        )
        
        try:
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                data = response.read()
                
                # 尝试多种解压方式
                # 1. 尝试gzip解压
                try:
                    data = gzip.decompress(data)
                except:
                    # 2. 尝试zlib解压（deflate）
                    try:
                        data = zlib.decompress(data)
                    except:
                        # 3. 尝试带窗口位的zlib解压
                        try:
                            data = zlib.decompress(data, -zlib.MAX_WBITS)
                        except:
                            # 如果都失败，使用原始数据
                            pass
                
                return data.decode('utf-8')
        except urllib.error.HTTPError as e:
            raise Exception(f"获取弹幕失败: HTTP {e.code}")
    
    def _get_cid_from_bvid(self, bvid: str) -> str:
        """从BV号获取cid"""
        api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
        req = urllib.request.Request(
            api_url,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        )
        
        try:
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                data = json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            raise Exception(f"获取视频信息失败: HTTP {e.code}")
        
        if data['code'] != 0:
            raise Exception(f"获取视频信息失败: {data.get('message', '未知错误')}")
        
        cid = data['data']['cid']
        print(f"获取到cid: {cid}")
        return str(cid)
    
    def _get_cid_from_aid(self, aid: str) -> str:
        """从AV号获取cid"""
        api_url = f"https://api.bilibili.com/x/web-interface/view?aid={aid}"
        req = urllib.request.Request(
            api_url,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        )
        
        try:
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                data = json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            raise Exception(f"获取视频信息失败: HTTP {e.code}")
        
        if data['code'] != 0:
            raise Exception(f"获取视频信息失败: {data.get('message', '未知错误')}")
        
        cid = data['data']['cid']
        print(f"获取到cid: {cid}")
        return str(cid)
    
    def _get_cid_from_epid(self, epid: str) -> str:
        """从番剧/电影的Episode ID获取cid"""
        # 移除可能的 'ep' 前缀
        epid = epid.replace('ep', '')
        api_url = f"https://api.bilibili.com/pgc/view/web/season?ep_id={epid}"
        req = urllib.request.Request(
            api_url,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        )
        
        try:
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                data = json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            raise Exception(f"获取番剧信息失败: HTTP {e.code}")
        
        if data['code'] != 0:
            raise Exception(f"获取番剧信息失败: {data.get('message', '未知错误')}")
        
        # 查找对应的episode
        episodes = data['result'].get('episodes', [])
        for ep in episodes:
            if str(ep['ep_id']) == str(epid) or str(ep['id']) == str(epid):
                cid = ep['cid']
                title = ep.get('long_title') or ep.get('title', '')
                print(f"找到番剧: {title}")
                print(f"获取到cid: {cid}")
                return str(cid)
        
        raise Exception(f"未找到 ep_id={epid} 对应的剧集")
    
    def _get_cid_from_ssid(self, ssid: str) -> str:
        """从番剧/电影的Season ID获取cid（获取第一集）"""
        # 移除可能的 'ss' 前缀
        ssid = ssid.replace('ss', '')
        api_url = f"https://api.bilibili.com/pgc/view/web/season?season_id={ssid}"
        req = urllib.request.Request(
            api_url,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        )
        
        try:
            with urllib.request.urlopen(req, context=self.ssl_context) as response:
                data = json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            raise Exception(f"获取番剧信息失败: HTTP {e.code}")
        
        if data['code'] != 0:
            raise Exception(f"获取番剧信息失败: {data.get('message', '未知错误')}")
        
        # 获取第一集
        episodes = data['result'].get('episodes', [])
        if not episodes:
            raise Exception("该番剧没有可用的剧集")
        
        first_ep = episodes[0]
        cid = first_ep['cid']
        title = first_ep.get('long_title') or first_ep.get('title', '')
        print(f"找到番剧第一集: {title}")
        print(f"获取到cid: {cid}")
        return str(cid)
    
    def parse_danmaku_xml(self, xml_content: str) -> List[Dict]:
        """
        解析弹幕XML
        
        Returns:
            弹幕列表，每个弹幕包含: time, mode, font_size, color, text
        """
        root = ET.fromstring(xml_content)
        danmaku_list = []
        
        for d in root.findall('d'):
            p = d.attrib['p'].split(',')
            text = d.text
            
            if not text:
                continue
            
            danmaku = {
                'time': float(p[0]),  # 出现时间（秒）
                'mode': int(p[1]),    # 弹幕类型 1-3:滚动 4:底部 5:顶部 6:逆向 7:精准定位 8:高级弹幕
                'font_size': int(p[2]),  # 字号
                'color': int(p[3]),   # 颜色（十进制RGB）
                'timestamp': int(p[4]),  # 发送时间戳
                'pool': int(p[5]),    # 弹幕池
                'sender_id': p[6],    # 发送者ID（加密）
                'dmid': p[7] if len(p) > 7 else '',  # 弹幕ID
                'text': text.strip()
            }
            danmaku_list.append(danmaku)
        
        # 按时间排序
        danmaku_list.sort(key=lambda x: x['time'])
        
        return danmaku_list
    
    def _rgb_int_to_ass_color(self, rgb_int: int) -> str:
        """
        将RGB整数转换为ASS字幕颜色格式
        ASS使用BGR格式: &H00BBGGRR
        """
        r = (rgb_int >> 16) & 0xFF
        g = (rgb_int >> 8) & 0xFF
        b = rgb_int & 0xFF
        return f"&H00{b:02X}{g:02X}{r:02X}"
    
    def _format_time(self, seconds: float) -> str:
        """将秒数转换为ASS时间格式 H:MM:SS.CC"""
        td = timedelta(seconds=seconds)
        hours = int(td.total_seconds() // 3600)
        minutes = int((td.total_seconds() % 3600) // 60)
        secs = td.total_seconds() % 60
        return f"{hours}:{minutes:02d}:{secs:05.2f}"
    
    def _calculate_positions(self, danmaku_list: List[Dict]) -> List[Dict]:
        """
        计算每条弹幕的垂直位置，避免重叠
        """
        # 轨道管理：记录每个轨道上最后一条弹幕的结束时间
        scroll_tracks = {}  # 滚动弹幕轨道
        top_tracks = {}     # 顶部弹幕轨道
        bottom_tracks = {}  # 底部弹幕轨道
        
        max_tracks = self.video_height // self.danmaku_height  # 最大轨道数
        
        for danmaku in danmaku_list:
            mode = danmaku['mode']
            time = danmaku['time']
            
            if mode in [1, 2, 3]:  # 滚动弹幕
                # 寻找可用轨道
                track = self._find_available_track(scroll_tracks, time, max_tracks)
                danmaku['y_pos'] = track * self.danmaku_height
                # 标记轨道被占用直到弹幕完全滚出屏幕
                scroll_tracks[track] = time + self.scroll_time
                
            elif mode == 5:  # 顶部弹幕
                track = self._find_available_track(top_tracks, time, max_tracks // 3)
                danmaku['y_pos'] = track * self.danmaku_height
                top_tracks[track] = time + 4  # 顶部弹幕显示4秒
                
            elif mode == 4:  # 底部弹幕
                track = self._find_available_track(bottom_tracks, time, max_tracks // 3)
                danmaku['y_pos'] = self.video_height - (track + 1) * self.danmaku_height
                bottom_tracks[track] = time + 4  # 底部弹幕显示4秒
                
            else:  # 其他类型暂不处理
                danmaku['y_pos'] = self.video_height // 2
        
        return danmaku_list
    
    def _find_available_track(self, tracks: Dict[int, float], current_time: float, max_tracks: int) -> int:
        """寻找可用的轨道"""
        for i in range(max_tracks):
            if i not in tracks or tracks[i] <= current_time:
                return i
        # 如果所有轨道都被占用，返回第一个轨道（会重叠）
        return 0
    
    def convert_to_ass(self, danmaku_list: List[Dict]) -> str:
        """
        将弹幕列表转换为ASS字幕格式
        """
        # 计算弹幕位置
        danmaku_list = self._calculate_positions(danmaku_list)
        
        ass_content = self.ASS_HEADER
        
        for danmaku in danmaku_list:
            mode = danmaku['mode']
            time = danmaku['time']
            text = danmaku['text'].replace('\n', ' ')  # 移除换行符
            color = self._rgb_int_to_ass_color(danmaku['color'])
            y_pos = danmaku['y_pos']
            
            start_time = self._format_time(time)
            
            if mode in [1, 2, 3]:  # 滚动弹幕
                end_time = self._format_time(time + self.scroll_time)
                # 使用move特效实现滚动
                # move(x1, y1, x2, y2): 从(x1,y1)移动到(x2,y2)
                effect = f"{{\\move({self.video_width}, {y_pos}, {-500}, {y_pos})\\c{color}}}"
                line = f"Dialogue: 0,{start_time},{end_time},Danmaku,,0,0,0,,{effect}{text}\n"
                
            elif mode == 5:  # 顶部固定
                end_time = self._format_time(time + 4)
                effect = f"{{\\pos({self.video_width // 2}, {y_pos})\\c{color}}}"
                line = f"Dialogue: 0,{start_time},{end_time},Danmaku,,0,0,0,,{effect}{text}\n"
                
            elif mode == 4:  # 底部固定
                end_time = self._format_time(time + 4)
                effect = f"{{\\pos({self.video_width // 2}, {y_pos})\\c{color}}}"
                line = f"Dialogue: 0,{start_time},{end_time},Danmaku,,0,0,0,,{effect}{text}\n"
                
            else:  # 其他类型暂时当作滚动弹幕处理
                end_time = self._format_time(time + self.scroll_time)
                effect = f"{{\\move({self.video_width}, {y_pos}, {-500}, {y_pos})\\c{color}}}"
                line = f"Dialogue: 0,{start_time},{end_time},Danmaku,,0,0,0,,{effect}{text}\n"
            
            ass_content += line
        
        return ass_content
    
    def save_ass_file(self, content: str, filename: str):
        """保存ASS字幕文件"""
        with open(filename, 'w', encoding='utf-8-sig') as f:
            f.write(content)
        print(f"字幕文件已保存: {filename}")


def main():
    parser = argparse.ArgumentParser(
        description='将B站视频弹幕转换为ASS字幕文件',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  使用BV号: python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD
  使用AV号: python bilibili_danmu_to_ass.py --aid 170001
  使用EP号: python bilibili_danmu_to_ass.py --epid 1482617
  使用SS号: python bilibili_danmu_to_ass.py --ssid 12345
  指定输出: python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD -o danmaku.ass
  自定义分辨率: python bilibili_danmu_to_ass.py --bvid BV1xx411c7mD --width 3840 --height 2160
        """
    )
    
    parser.add_argument('--bvid', type=str, help='B站视频BV号（如：BV1xx411c7mD）')
    parser.add_argument('--aid', type=str, help='B站视频AV号（如：170001）')
    parser.add_argument('--epid', type=str, help='番剧/电影EP号（如：1482617 或 ep1482617）')
    parser.add_argument('--ssid', type=str, help='番剧/电影SS号（如：12345 或 ss12345）')
    parser.add_argument('--cid', type=str, help='视频分P的cid（可选，不提供则自动获取第一个分P）')
    parser.add_argument('-o', '--output', type=str, help='输出文件名（默认：danmaku.ass）')
    parser.add_argument('--width', type=int, default=1920, help='视频宽度（默认：1920）')
    parser.add_argument('--height', type=int, default=1080, help='视频高度（默认：1080）')
    parser.add_argument('--xml', type=str, help='直接从本地XML文件读取弹幕')
    
    args = parser.parse_args()
    
    # 检查参数
    if not args.xml and not args.bvid and not args.aid and not args.epid and not args.ssid:
        parser.error("必须提供 --bvid、--aid、--epid、--ssid 或 --xml 参数")
    
    # 确定输出文件名
    if args.output:
        output_file = args.output
    elif args.bvid:
        output_file = f"{args.bvid}.ass"
    elif args.aid:
        output_file = f"av{args.aid}.ass"
    elif args.epid:
        epid_clean = args.epid.replace('ep', '')
        output_file = f"ep{epid_clean}.ass"
    elif args.ssid:
        ssid_clean = args.ssid.replace('ss', '')
        output_file = f"ss{ssid_clean}.ass"
    else:
        output_file = "danmaku.ass"
    
    # 创建转换器
    converter = DanmakuConverter(video_width=args.width, video_height=args.height)
    
    try:
        # 获取弹幕XML
        if args.xml:
            print(f"从本地文件读取弹幕: {args.xml}")
            with open(args.xml, 'r', encoding='utf-8') as f:
                xml_content = f.read()
        else:
            print("正在获取弹幕...")
            xml_content = converter.get_danmaku_xml(
                bvid=args.bvid,
                aid=args.aid,
                epid=args.epid,
                ssid=args.ssid,
                cid=args.cid
            )
        
        # 解析弹幕
        print("正在解析弹幕...")
        danmaku_list = converter.parse_danmaku_xml(xml_content)
        print(f"共获取到 {len(danmaku_list)} 条弹幕")
        
        # 转换为ASS格式
        print("正在转换为ASS字幕格式...")
        ass_content = converter.convert_to_ass(danmaku_list)
        
        # 保存文件
        converter.save_ass_file(ass_content, output_file)
        
        print("\n完成！")
        print(f"您可以在播放器（如IINA、Infuse、VLC等）中加载此字幕文件")
        print(f"字幕文件路径: {output_file}")
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())

