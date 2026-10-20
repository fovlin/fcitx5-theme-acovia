# color_list = { color_name: hex_code }
color_list = {
    "red":   "#6f0000",
    "gold":  "#7f5f00",
    "green": "#4f8f00",
    "blue":  "#004f8f",
    "aqua":  "#006f6f",
    "purple":"#6f006f",
    "pink":  "#8f004f"
}

# panal_color = { background_color, border_color, font_color }
panel_color = {
    "dark": ("#1a1a1a", "#4a4a4a", "#ffffff"),
    "light": ("#efefef", "#afafaf", "#000000")
}

# style = ( radius, panal_border_size )
style = (12, 1)


def gen_cfg(name, font_color):
    conf = f'''# 重点色
# AccentColorField=

[Metadata]
# 名称
Name={name}
# 版本
Version=0
# 作者
Author=Fovlin
# 描述
Description="A simple theme"

[InputPanel]
# 一般文字颜色
NormalColor={font_color}
# 高亮文字颜色
HighlightColor={font_color}
# 高亮背景颜色
HighlightBackgroundColor=#00000000
# 高亮候选词文本颜色
HighlightCandidateColor=#f6f5f4
# 候选词标签文本大小系数
# LabelTextSizeFactor=100
# 候选词标签文本颜色
# CandidateLabelColor=
# 高亮候选词标签文本颜色
# HighlightCandidateLabelColor=
# 候选词注释文本大小系数
# CommentTextSizeFactor=75
# 候选词注释文本颜色
# CandidateCommentColor=
# 高亮候选词注释文本颜色
# HighlightCandidateCommentColor=
# KWin 下启用模糊
EnableBlur=True
# 模糊遮罩
# BlurMask=
# 竖排列表时使用所有横向空间高亮
# FullWidthHighlight=True
# 页面按钮垂直对齐
# PageButtonAlignment=Bottom

# [InputPanel/BlurMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

[InputPanel/Background]
# 背景图片
Image=panel.svg
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

[InputPanel/Background/Margin]
# 左侧边距
Left=10
# 右侧边距
Right=10
# 顶部边距
Top=10
# 底部边距
Bottom=10

# [InputPanel/Background/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

[InputPanel/Highlight]
# 背景图片
Image=highlight.svg
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

[InputPanel/Highlight/Margin]
# 左侧边距
Left=12
# 右侧边距
Right=12
# 顶部边距
Top=6
# 底部边距
Bottom=6

# [InputPanel/Highlight/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [InputPanel/Highlight/HighlightClickMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [InputPanel/ContentMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

[InputPanel/TextMargin]
# 左侧边距
Left=16
# 右侧边距
Right=16
# 顶部边距
Top=12
# 底部边距
Bottom=12

# [InputPanel/PrevPage]
# 图片
# Image=

# [InputPanel/PrevPage/ClickMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [InputPanel/NextPage]
# 图片
# Image=

# [InputPanel/NextPage/ClickMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [InputPanel/ShadowMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu]
# 一般文字颜色
# NormalColor=#000000
# 选中项文本颜色
# HighlightCandidateColor=#ffffff
# 间隔
# Spacing=0
# KWin 下启用模糊
# EnableBlur=False
# 模糊遮罩
# BlurMask=

# [Menu/BlurMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Background]
# 背景图片
# Image=
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

# [Menu/Background/Margin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Background/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Highlight]
# 背景图片
# Image=
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

# [Menu/Highlight/Margin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Highlight/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Separator]
# 背景图片
# Image=
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

# [Menu/Separator/Margin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/Separator/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/CheckBox]
# 背景图片
# Image=
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

# [Menu/CheckBox/Margin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/CheckBox/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/SubMenu]
# 背景图片
# Image=
# 颜色
# Color=#ffffff
# 边框颜色
# BorderColor=#ffffff00
# 边框宽度
# BorderWidth=0
# 覆盖图片
# Overlay=
# 覆盖图片位置
# Gravity="Top Left"
# 覆盖图片 X 偏移
# OverlayOffsetX=0
# 覆盖图片 Y 偏移
# OverlayOffsetY=0
# 显示区域不足时隐藏覆盖图片
# HideOverlayIfOversize=False

# [Menu/SubMenu/Margin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/SubMenu/OverlayClipMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/ContentMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0

# [Menu/TextMargin]
# 左侧边距
# Left=0
# 右侧边距
# Right=0
# 顶部边距
# Top=0
# 底部边距
# Bottom=0'''
    return conf