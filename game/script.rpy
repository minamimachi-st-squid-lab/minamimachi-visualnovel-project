# -*- coding: utf-8 -*-

# Character definitions
define shion = Character("紫音", color="#79a9d1")
define kaito = Character("櫂斗", color="#8fd19e")
define chief = Character("警部", color="#d19479")

# Background assets (placeholder solids can remain until real images exist)
image bg aobajo_night = "backgrounds/aobajo_night.jpg"
image bg sendai_station_stained = Solid("#2d3c64")
image bg sendai_pedestrian = Solid("#2c4059")
image bg sendai_daikannon = Solid("#3b5273")

# Temporary character stand-ins
image shion default = Solid("#f1d7e6")
image kaito default = Solid("#d7f1e4")
image chief default = Solid("#f1edd7")

# Investigation flow flags
default visited_station = False
default visited_pedestrian = False
default visited_daikannon = False


label splashscreen:
    return


label start:
    ## 青葉城跡　伊達政宗像前
    scene bg aobajo_night
    with fade

    narrator "仙台・青葉城跡。月明かりに照らされた伊達政宗像の兜に、異様な影が垂れている。"
    narrator "近づくと、それが青年の遺体であることがわかった。兜に貫かれた胸元からは、血が冷たく黒くなって滴っている。"

    show shion default at right
    with dissolve

    shion "……伊達騒動の亡霊が、現代に舞い戻ったって言うの？"
    show kaito default at left
    with dissolve

    kaito "冗談じゃない。だが、遺体の胸には『政宗の正義を正せ』って書かれた札が刺さっていた。"

    hide shion
    hide kaito
    with dissolve

    narrator "警部があなた――仙台南町通りに事務所を構える調査員・紫音に現場検証を命じた。"
    chief "紫音、伊達騒動を模したこの事件の裏を押さえろ。まずは関連しそうな場所を押さえてくれ。"

    jump investigation_hub


label investigation_hub:
    if visited_station and visited_pedestrian and visited_daikannon:
        jump confrontation

    menu:
        "どこを調べる？"

        "仙台駅ステンドグラス前に向かう" if not visited_station:
            $ visited_station = True
            jump station_scene
        "仙台ペデストリアンデッキを見渡す" if not visited_pedestrian:
            $ visited_pedestrian = True
            jump pedestrian_scene
        "仙台大観音で手掛かりを探す" if not visited_daikannon:
            $ visited_daikannon = True
            jump daikannon_scene
        "調査を振り返る" if visited_station and visited_pedestrian and visited_daikannon:
            jump confrontation


label station_scene:
    scene bg sendai_station_stained
    with fade

    narrator "仙台駅のステンドグラス前。夜の光に浮かぶ緋と碧が、事件の血と静寂を映しているようだった。"

    show shion default at right
    with dissolve

    shion "藩の御用達だったという東北金工館のロゴが、ガラスの下に映り込んでる。遺体の胸板には同じ紋が刻まれていたわ。"

    show kaito default at left
    with dissolve

    kaito "つまり、被害者は伝統工芸の後継者……？　伊達騒動も家督争いが引き金だったな。"

    narrator "緑色のガラスの裂け目に、薄茶色の紙片が挟まっている。そこには『政宗の影は商いの歩廊から現れる』と書かれていた。"

    hide shion
    hide kaito
    with dissolve

    jump investigation_hub


label pedestrian_scene:
    scene bg sendai_pedestrian
    with fade

    narrator "夜風が南町通りから吹き抜け、ペデストリアンデッキに高鳴る鼓動を運ぶ。"
    show shion default at right
    with dissolve

    shion "デッキの柵に血痕……。ここから侍の兜に遺体を移した？"

    show kaito default at left
    with dissolve

    kaito "いや、血痕が途中で途切れてる。輸送車か、仲間がいたか。"

    narrator "柵の影に置かれていた木箱には、『伊達宗重』の名前が鉛筆で走り書きされていた。伊達騒動の張本人……。"

    hide shion
    hide kaito
    with dissolve

    jump investigation_hub


label daikannon_scene:
    scene bg sendai_daikannon
    with fade

    narrator "巨大な仙台大観音の足元で、夜露が白く輝く。観音が全てを見透かしているように感じた。"

    show shion default at right
    with dissolve

    shion "観音像の腰布に、細工師が使う刻印棒が括り付けられてる。しかも新しい。"

    show kaito default at left
    with dissolve

    kaito "ここで札を刻んだのか？　政宗＝正宗……刀匠の文字遊びってところか。"

    narrator "観音像の台座に残された砂の足跡は、南町通り方面へ向かっていた。"

    hide shion
    hide kaito
    with dissolve

    jump investigation_hub


label confrontation:
    scene bg aobajo_night
    with fade

    narrator "全ての手掛かりが揃った。南町通りの事務所で、再び事件の構図を描き出す。"

    show shion default at center
    with dissolve

    shion "政宗の正義を正せ……。目利きの後継争いで外された兄弟が、伊達騒動を模倣して復讐した。"

    show kaito default at left
    with dissolve
    show chief default at right
    with dissolve

    chief "観音像で札を刻み、駅で予告を残し、ペデストリアンデッキで遺体を運んだ。その先は青葉城跡……筋が通ったな。"

    shion "決着は、仙台の南町通りで。ここから先は、私たちの街の物語。"

    hide shion
    hide kaito
    hide chief
    with dissolve

    narrator "――ミステリーはまだ序章に過ぎない。南町通りに潜む真実が、あなたの選択を待っている。"

    return
