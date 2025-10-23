# -*- coding: utf-8 -*-

define config.name = _("Minamimachi Story Prototype")
define gui.show_name = True

define build.name = "minamimachi-story"

# Steam向けに後で調整する設定類は build.rpy で追加予定。

define gui.default_font = "fonts/NotoSansJP-VariableFont_wght.ttf"
define gui.text_font = gui.default_font
define gui.name_text_font = gui.default_font
define gui.interface_text_font = gui.default_font

init python:
    if not renpy.loadable(gui.default_font):
        # Windows標準フォントを最終手段として利用。
        fallbacks = [
            "C:/Windows/Fonts/meiryo.ttc",
            "C:/Windows/Fonts/msgothic.ttc",
        ]
        for font_path in fallbacks:
            if renpy.loadable(font_path):
                gui.text_font = font_path
                gui.name_text_font = font_path
                gui.interface_text_font = font_path
                renpy.log("Fallback font for Japanese UI: {}".format(font_path))
                break
        else:
            renpy.log("No Japanese-capable font found. Place one under game/fonts/ to avoid tofu glyphs.")

init 0 python:
    if renpy.loadable(gui.text_font):
        style.default.font = gui.text_font
        style.say_dialogue.font = gui.text_font
        style.say_label.font = gui.text_font
