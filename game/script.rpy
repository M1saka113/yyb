# ============================================================
# 《起风时，与你并肩》——心动协议·捷风路线
# 基于原创剧本改编，素材为 AI 生成（美术）/ 程序合成（音乐）
# ============================================================

define y  = Character("袁义博", color="#8ecae6")
define yn = Character(None, what_italic=True, what_color="#a9b8c9")
define j  = Character("捷风", color="#7ee0c0")
define o  = Character("Ω-捷风", color="#b892d8")
define b  = Character("布史东", color="#e0a458")
define p  = Character("凤凰", color="#ef8a5f")
define c  = Character("零", color="#9ec9e8")
define n  = Character(None, what_color="#d8d8d8")

image bg_alley      = "images/bg_alley.png"
image bg_bedroom    = "images/bg_bedroom.png"
image bg_restaurant = "images/bg_restaurant.png"
image bg_rooftop   = "images/bg_rooftop.png"
image bg_safehouse  = "images/bg_safehouse.png"
image bg_title      = "images/bg_title.png"
image bg_venice     = "images/bg_venice.png"
image bg_warehouse  = "images/bg_warehouse.png"

image yyb = "images/yyb.png"
image jett = "images/jett.png"
image omega = "images/omega_jett.png"

# 袁义博的真实照片（现实世界CG / 一眼认出本人）
image photo_smile   = "images/photo_yyb_smile.jpg"
image photo_close   = "images/photo_yyb_close.jpg"
image photo_headset = "images/photo_yyb_headset.jpg"
image photo_profile = "images/photo_yyb_profile.jpg"
image photo_night   = "images/photo_yyb_night.jpg"

# 真实照片以全屏 CG 方式呈现
transform photo_full:
    xalign 0.5 yalign 0.5
    zoom 1.0

transform t_left:
    xalign 0.28 yalign 1.0
transform t_right:
    xalign 0.72 yalign 1.0
transform t_center:
    xalign 0.5 yalign 1.0

# ============================================================
label start:
    $ affinity = 0
    $ believe = False
    $ affname = ""
    jump prologue

# ------------------------------------------------------------
label prologue:
    play music "audio/bgm_night.wav" fadein 2.0

    # ===== 现实世界 · 真实照片开场 =====
    scene photo_smile with fade
    n "——这是袁义博。照片里这个戴黑框眼镜、笑得有点傻的年轻人，就是他本人。"
    n "认识他的人一眼就能认出来：那副眼镜，那件蓝色T恤，还有那台永远攥在手里的手机。"
    yn "（你的袁神，如假包换。）"
    n "19岁，没谈过恋爱，标准宅男。最大的爱好，是一款叫《无畏契约》的游戏。"
    scene photo_headset with dissolve
    n "戴上黄色耳机，他就是网吧里最普通的那一个——直到屏幕亮起，残局开始。"
    scene photo_close with dissolve
    n "「我游戏里可凶了。」他总是这么说。虽然现实里，连和店员说声谢谢都要在心里排练一遍。"

    # ===== 进入游戏世界 =====
    scene bg_bedroom with fade
    n "深夜。键盘的敲击声，像雨点落在铁皮屋顶上。"
    n "泡面凉了。屏幕的蓝光映在一副黑框眼镜上。"
    yn "残局 1v3。箭头标了三个位置，烟还有两秒散。稳住——我是捷风，我怕谁。"
    y "捷风，最后一个……看我的。"
    n "指尖敲出那套熟到不能再熟的连招——逐风、起飞、五把飞刀倾泻而出。"
    yn "三杀。ACE。漂亮，这波我能吹一年。"
    n "他伸手去按「继续匹配」。屏幕忽然泛起一层不属于任何皮肤的绿光。"
    y "……系统更新？我客户端没提示啊。"
    n "绿光从屏幕里漫出来，漫过键盘，漫上他的手背。风扇停转。"
    yn "等一下，我泡面还没吃完——"
    n "世界掉线。"
    scene bg_alley with fade
    play music "audio/bgm_tension.wav" if_changed
    n "雨。柏油路的气味。韩语招牌在湿漉漉的巷子里晃成一片模糊的光。"
    n "袁义博脸朝下摔在一堆纸箱旁，眼镜歪了。他撑起来，第一反应是摸手机——没有信号。"
    yn "首尔？我什么时候买的机票？不对，我连护照都没办过……"
    n "一阵疾风从巷口卷过。路边摊的塑料布被掀飞，一辆失控的摩托车朝他冲来。"
    y "哇啊啊啊——！"
    n "风在他耳边炸开。某种力量拽住他的后领，把他整个人往侧方一扯。他摔进垃圾桶旁，抬头——"
    show jett at t_center with hpunch
    n "屋顶边缘，银白色的高马尾被雨丝勾出一缕亮线。翠色的眼睛俯视着他。腰间的飞刀在路灯下泛着冷光。"
    yn "这、这个剪影……"
    y "捷风？！"
    n "屋顶上的人影僵住了半秒。下一瞬，她已经落在他面前，一把飞刀抵在他喉结旁三厘米处。"
    j "你怎么知道这个名字。"
    yn "完了。她真人比游戏里凶一百倍。而且——她看我的眼神，像在看一个不该存在的 bug。"
    "「捷风」两个字的余音还在雨里打转。他的舌尖抵住上颚，那句「我是你的玩家」转了一圈，被咽了回去。"
    menu:
        "如何回答捷风的质问？"
        "如实说「我来自另一个世界」":
            $ affname = "诚实"
            yn "算了，赌一把。反正都掉线了。"
            y "我……我来自另一个世界。我不知道怎么来的。"
            j "……另一个世界。"
            n "她的刀没有收回，但眼神里多了一丝极轻的动摇。"
        "含糊其辞「我……在网上看到的」":
            j "网上。哪个网站会写我的名字？"
            yn "她不信。气氛更冷了。"
        "强装镇定「我是你的粉丝，别紧张」":
            y "我是你的粉丝！别紧张，我人畜无害的！"
            j "……粉丝。"
            n "她的嘴角动了一下，像是在笑，又像是在冷笑。"
    j "粉丝也好，做梦也好。跟我走——别想跑，你跑不过风。"
    n "她转身。袁义博看着她腾空跃上雨棚，脑子里冒出一句极不合时宜的弹幕："
    yn "……这操作，不按 W 也能上墙？"
    hide jett with dissolve
    jump chapter1

# ------------------------------------------------------------
label chapter1:
    scene bg_safehouse with fade
    play music "audio/bgm_daily.wav" if_changed
    n "狭小的安全屋。捷风卸下飞刀囊，随手扔在桌上。她摘下半截面罩，露出线条锋利的侧脸。"
    show jett at t_right with dissolve
    j "说吧。你到底是谁。「捷风」这个名字，普通人只在新闻里见过——而且新闻里说，我是通缉犯。"
    show yyb at t_left with dissolve
    y "我……我真的来自另一个地方。在你那个世界，你叫韩善宇，首尔仁寺洞人，高中田径队的，说自己是城里最快的人。后来你上了厨艺学校，在你家餐厅掌勺。"
    n "捷风的手停在半空。"
    j "……这些，你为什么知道。"
    yn "因为我在维基上把你的资料背过三遍啊！但这种话现在说出来更像变态吧？！"
    y "我……我做梦梦到的。"
    j "梦。行。"
    n "她没再追问。袁义博不知道的是，她此刻想到的不是「这人可疑」，而是——这个人说的每一个字都对，连「仁寺洞」那种她从不对外提起的地名都对。"
    j "这儿不是能随便乱走的地方。外面有人想抓我。你既然来了，就别添乱。"
    n "接下来的三天，袁义博成了安全屋里的「编外人员」。"
    n "他学会了用没有瓦斯炉的厨房热速食饭，把捷风吐槽「刀工像在切地图边界」。"
    j "（尝了一口他煎的蛋）这是蛋？我看着像地图边界。"
    y "这叫……战术煎蛋。边缘信息素封锁。"
    j "……你平时跟人就这样说话？"
    yn "她居然笑了。虽然只有半秒。虽然可能是在嘲笑我。但是——好可爱。不对，不是可爱，是酷。对，酷。"
    scene bg_rooftop with fade
    n "傍晚。天台。捷风在练身法。她从矮墙上一跃而下，落地前用风把自己往侧方一送，悄无声息。"
    j "看好了。风不会为谁停留。想追上我？Try to catch me."
    n "她化作一道白影掠过天台。袁义博下意识在脑子里报出数据。"
    yn "逐风冲刺距离大约六米……起飞二段跳高度……等等，现实里也有 CD 吗？"
    n "风忽然绕上他的手腕。他低头，看见一缕看不见摸不着、却真实存在的气流缠住他的指节。"
    j "（落在他面前，微微喘息）怎么，游戏里没体验过吧。这是真的风。"
    y "（轻声）……嗯。真的。"
    n "他第一次意识到，屏幕里的「技能特效」，在这里是有温度的。"
    menu:
        "天台上的回应——"
        "「你的风，比游戏里漂亮。」":
            $ affinity += 2
            y "你的风，比游戏里漂亮。"
            j "（偏过头）……油嘴滑舌。"
        "「我好像……有点追不上你。」":
            $ affinity += 1
            y "我好像……有点追不上你。"
            j "追不上就对了。风从来不等人。"
        "「我先问下，这技能几秒 CD？」":
            y "我先问下，这技能几秒 CD？"
            j "……你真的是玩家？"
    j "少发呆。明天有任务，你既然知道那么多——就当我的「地图向导」。答错了，我把你丢在王国公司的仓库里。"
    yn "等等，我连现实地图都看不懂啊！……不过 Bind 的传送门位置我熟。应该、大概、能活。"
    hide yyb with dissolve
    hide jett with dissolve
    jump chapter2

# ------------------------------------------------------------
label chapter2:
    scene bg_safehouse with fade
    play music "audio/bgm_tension.wav" if_changed
    b "（通讯器，砂纸般的声音）Jett，王国公司仁川仓库发现源能异常。侦察显示有欧米伽信号。你带人去确认。"
    j "收到。"
    j "（看向袁义博）你。跟着。别说错一个字。"
    scene bg_warehouse with fade
    n "仁川仓库。王国公司的 logo 在阴影里泛着冷光。袁义博蹲在集装箱后，脑子飞速运转。"
    yn "这个布局……A 点、B 点、中间一条快速通道。不像仓库，像地图。等等——传送带、传送门、两个包点——这不是 Bind 吗？！"
    y "（压低声音）捷风，别走中间。左边第三个集装箱后有传送装置，会直接把你送到 B 区火力点。"
    j "……你怎么知道。"
    yn "因为我在这张图上打过三千场啊！"
    y "猜的。相信我，我游戏感好。"
    n "捷风半信半疑地改道。三秒后，一队黑衣人从原路线冲出，火力扫过他们刚才站立的位置。"
    j "（瞳孔一缩）……你继续说。"
    n "突入。袁义博没有能力，却像开了透视一样报点。"
    y "烟要散了——往左三步！他们换弹了，两秒！捷风，你的逐风刷新了，现在上！"
    yn "她怎么知道我的技能什么时候刷新……连「两秒」都报得出来。"
    n "她踏风而起，五把飞刀在空中排成一线。敌人应声倒下。"
    j "（落地，第一次用认真的目光看他）袁义博。你到底是什么人。"
    y "（推眼镜，笑得有点心虚）一个……游戏打得好的人？"
    n "仓库深处。源能装置正在低鸣。捷风正要靠近——"
    j "等等。"
    show omega_jett at t_right with dissolve
    o "（声音像从水底传来）善宇。你还是这么慢。"
    n "阴影里走出一个人。银白高马尾，墨绿与黑的战斗服。那张脸——和捷风一模一样。"
    show jett at t_left with dissolve
    n "捷风整个人僵住了。她的手指微微发抖，飞刀囊里的刀轻轻碰撞。"
    yn "Ω-Jett……她资料里写的那个「另一个自己」。真人比想象中……更让人头皮发麻。"
    o "（视线转向袁义博，微微歪头）还有你。你不该在这里。你不属于任何一个地球。"
    y "……哈？"
    n "Ω-Jett 没有解释。她刀锋一扬，风压炸开——"
    menu:
        "捷风僵住的这一秒，你怎么做——"
        "冲上去替她挡下第一波攻击":
            $ affinity += 3
            y "（冲上前）韩善宇！小心！"
            n "风刃擦着他的肩膀划过，撕裂了蓝 T 恤。捷风的瞳孔猛地收缩。"
            j "……你疯了吗！"
        "喊她的名字「韩善宇！回来！」":
            $ affinity += 3
            $ believe = True
            y "韩善宇！回来！别听她的！"
            n "那个名字像一根线，把捷风从回忆的深渊里拽了回来。"
            j "（声音发颤）……你叫我什么。"
        "用游戏术语喊「你的大招还有三把刀！醒醒！」":
            $ affinity += 1
            y "你的大招还有三把刀！醒醒！"
            j "（嘴角抽搐）……这种时候你还说这个。"
            n "但她的手，确确实实握住了刀。"
    n "无论哪个选项，捷风都会在这一秒回神。Ω-Jett 的身影随风散去，只留下一句——"
    o "下一次，我会把你也一起带走。"
    hide omega_jett with dissolve
    n "仓库归于寂静。捷风站在原地，呼吸很重。"
    j "（低声）……谢谢。"
    yn "她道谢的样子，比 ACE 还让我心跳快。完了，这波是真心动了。"
    hide yyb with dissolve
    hide jett with dissolve
    jump chapter3

# ------------------------------------------------------------
label chapter3:
    scene bg_safehouse with fade
    play music "audio/bgm_night.wav" if_changed
    n "安全屋。深夜。捷风坐在窗边，手里攥着一张烧焦边角的照片——一家餐厅的全家福，她站在中间，穿着厨艺学校的制服。"
    show jett at t_right with dissolve
    j "那家店，仁寺洞最角落的一家小店。我爸掌勺，我妈算账，我负责把客人逗笑。"
    j "然后她来了。同样是张脸，同样的风。她把店烧了，把我打得像条狗。后来威尼斯那场灾难，所有人都以为是我干的。"
    j "（声音很轻）我不能解释。没人会相信「另一个地球还有一个我」。所以我只能跑。跑到现在。"
    yn "我知道。我全知道。我在屏幕外面看过你的全部资料，可直到这一刻我才明白——「被通缉的辐能者」不是一句设定，是她不能回头的家。"
    show yyb at t_left with dissolve
    y "捷风。我来的那个地方，你的故事是一个游戏。所有人都叫你「捷风」，背你的台词，用你的技能赢比赛。"
    j "……游戏。"
    y "嗯。我玩了三年。我用你拿了无数次五杀。我以为了解你——直到我发现，你连一顿安稳饭都吃不上。"
    n "他说着，脑海里闪过那个熟悉的夜晚——那个还在现实里、对着屏幕傻笑的自己。"
    scene photo_night with hpunch
    yn "（那才是真正的我啊。一个连夜跑出家门都要挑没人的路走的普通人。）"
    scene bg_safehouse with dissolve
    n "长久的沉默。"
    j "（忽然笑了一声，短促又轻）所以你背得出我的台词，对吧。「Try to catch me」。"
    y "（脸红）……对。"
    j "那你告诉我，袁义博。你跑这么远来，是为了抓住我，还是为了看我跑？"
    n "她转过头。翠色的眼睛里没有挑衅，只有很久很久没被人看穿过的、安静的疲惫。"
    menu:
        "回答捷风的问题——"
        "「我想站在你旁边。不是追，也不是看。」":
            $ affinity += 4
            $ believe = True
            y "我想站在你旁边。不是追，也不是看。"
            j "（怔住）……站在旁边。"
        "「我不确定。但我知道，你不用再一个人跑了。」":
            $ affinity += 3
            y "我不确定。但我知道，你不用再一个人跑了。"
            j "（低头）……笨蛋。"
        "「我……我只是不小心掉过来的。」":
            $ affinity += 1
            y "我……我只是不小心掉过来的。"
            n "捷风转身背对他。"
    scene bg_rooftop with fade
    n "天台。风很大。捷风摘下最后一层面具，让风把银白色的头发吹得乱七八糟。"
    j "风是自由的。我也不打算为谁停。"
    y "那如果——有人愿意跟着风一起跑呢。"
    n "她没回答。只是抬起手，一缕风绕过他的手腕，像一句没说出口的「好」。"
    j "（小声）你的眼镜歪了。"
    y "……嗯。没关系。"
    j "我说，歪了。"
    n "她伸手，替他把眼镜扶正。指尖擦过他的鼻梁，很轻，却烫得他一整晚都没睡着。"
    yn "完了。彻底完了。我好像……真的喜欢上她了。"
    hide yyb with dissolve
    hide jett with dissolve
    jump chapter4

# ------------------------------------------------------------
label chapter4:
    scene bg_safehouse with fade
    play music "audio/bgm_battle.wav" if_changed
    b "（通讯室，布史东摊开地图）情报确认。欧米伽在威尼斯旧城区布置了第二枚爆能器，打算再次引爆并嫁祸给 Jett。一旦成功，Protocol 将不得不对她实行永久收容。"
    p "（吹口哨）那我们家最快的人，这回得跑赢自己的影子了。"
    j "（声音冷得像刀）这次，是我的私事。"
    j "（看了一眼袁义博）你留下。这是命令。"
    yn "又是这句。每次都是这句。可是——我的战术直觉告诉我，这一波如果我不在，她会出事。"
    n "捷风离开后，他盯着地图看了十秒。然后站起来。"
    y "……抱歉，命令我听不进去。我游戏里从来不该在队友需要的时候蹲泉水。"
    scene bg_venice with fade
    n "威尼斯。水巷。夜色像墨。爆能器的绿光在教堂尖顶下闪烁。"
    show jett at t_right
    show omega_jett at t_left
    n "捷风与 Ω-Jett 在空气中交错。两道风撞在一起，掀起水柱。"
    o "你看，善宇。你连打倒我都要靠别人吗。"
    j "闭嘴。"
    n "Ω-Jett 的飞刀划破雨幕，直取捷风后心。捷风想侧身——慢了半拍。"
    show yyb at t_center with hpunch
    y "（从巷口冲出，用尽全力把她推开）韩善宇！你的逐风还没好——别硬吃！"
    n "那一瞬间，他眼前的世界变了。"
    yn "所有人的技能都亮起一层淡淡的倒计时光圈。Ω-Jett 的飞刀有轨迹，有速度，有「剩余冷却」。像游戏，像 HUD，像他打了三千场训练营练出来的直觉——只是这一次，是真的。"
    yn "原来如此……我不是「游戏感好」。我是能看见这些。这就是我的源能反应吗——"
    y "（抬头，喊出声）捷风！她出刀前会先抬右肩！下一刀——往左！我帮你读！"
    j "（瞳孔震动）……你看见了。"
    menu:
        "关键时刻——"
        "「我看见了。相信我一次，就像天台那次一样。」":
            $ affinity += 5
            y "我看见了。相信我一次，就像天台那次一样。"
            j "（咬牙）……好。我信你。"
        "「别管我，专心打！」":
            $ affinity += 3
            y "别管我，专心打！"
            j "知道了！"
        "「我也不知道怎么回事，但快跟上！」":
            $ affinity += 2
            y "我也不知道怎么回事，但快跟上！"
            j "跟紧了！"
    n "她踏风而起。袁义博站在雨里，像教练一样喊出每一个时机——"
    y "现在！她逐风 CD 还有一秒——上！飞刀偏左——躲！爆能器进入吸收阶段了，三、二、一——"
    n "捷风在城市的风中高速穿梭，五把飞刀精准地钉进爆能器的核心。装置炸开一团绿色雾气，却没有吞噬任何源能。"
    show omega_jett at t_left with dissolve
    o "（站在雨里，第一次露出近似「兴趣」的表情）有意思。你果然不是这个世界的人。"
    n "她没有再战，身影融入风里。"
    o "下次见，袁义博。"
    hide omega_jett with dissolve
    hide yyb with dissolve
    hide jett with dissolve
    jump chapter5

# ------------------------------------------------------------
label chapter5:
    scene bg_venice with fade
    play music "audio/bgm_romance.wav" if_changed
    n "教堂台阶。捷风坐在那里，手在抖——不是因为伤，是因为终于停下来之后，那些压了太久的东西全涌上来了。"
    show jett at t_right with dissolve
    j "我刚才差点就赢了。差一点。可我还是需要别人告诉我该往哪走。"
    show yyb at t_left with dissolve
    y "你不一样。你只是……太久没被人相信了。"
    j "你相信我？你知道我杀过人，被通缉，连自己是谁都得藏起来。你凭什么信我。"
    y "（推眼镜）因为我知道你所有故事。也因为——"
    n "他停住。风把他的刘海吹乱。"
    y "因为你在游戏里跑得那么快，却从来没跑出过别人的误解。我想……做那个不用你回头解释的人。"
    n "捷风低下头。很久，她伸手，抓住他的袖子。"
    j "袁义博。你是个笨蛋。"
    y "……嗯，我知道。"
    j "但笨蛋说的话，好像比较可信。"
    n "她靠在他肩上。雨后的风很轻，带着威尼斯的咸味。"
    j "如果我一直是通缉犯呢。如果我不能回家，不能摘下面具，不能在任何一张照片里留下名字——你还要跟着这阵风吗。"
    yn "我在屏幕后面看了你三年，喜欢了三年。现在她问我，要不要跟着她走一条没有终点的路。"
    y "风停不停是你的事。我追不追是我的事。"
    n "他握住她的手。"
    y "而且——「Try to catch me」的意思是，你希望有人追得上，对吧。"
    j "（猛地抬头，眼眶有点红，嘴角却是硬的）……谁告诉你的。"
    y "你。刚才。"
    j "（把脸埋进他肩膀，闷闷地）……别看我。"
    n "雨后威尼斯，两人相拥，风把白衬衫吹得猎猎作响。"
    hide yyb with dissolve
    hide jett with dissolve
    jump chapter6

# ------------------------------------------------------------
label chapter6:
    scene bg_venice with fade
    play music "audio/bgm_tension.wav" if_changed
    b "（通讯器）Jett，任务完成。但 Cypher 截获消息——Ω 方公开了「威尼斯袭击者」的影像，画面里的人和你一模一样。舆论已经炸了。你必须马上撤回基地，接受保护性收容。"
    show jett at t_right with dissolve
    n "捷风沉默。"
    show yyb at t_left with dissolve
    yn "收容意味着什么，我知道。资料里写过——她将永远不能走出 Protocol 的大门。不是因为她有罪，而是因为「没有人能证明她不是那个人」。"
    n "捷风站起来，走到水边。"
    j "我跑累了，袁义博。"
    y "那就别跑了。"
    j "可是我一旦停下，就再也跑不起来了。"
    n "她回头看他。那一瞬间，袁义博的「战术直觉」捕捉到了什么——远处屋顶上，Ω-Jett 的身影再次出现，手里握着一枚新的爆能器。她不是来杀人的，她是来「被看见」的——让所有人亲眼看到「捷风」再次发动袭击。"
    show omega_jett at t_center with dissolve
    yn "她想让全世界亲眼看着捷风堕落。如果我现在喊破，捷风会陷入两难；如果不喊，她会背负永远洗不清的罪名……"
    menu:
        "最终抉择——"
        "当众喊出真相，公开自己的「战术直觉」作为证据":
            if affinity >= 12 and believe:
                jump end_great
            else:
                $ affinity += 1
                jump end_normal_fallback
        "不暴露 Ω-Jett 的存在，陪捷风撤回基地接受收容":
            jump end_normal
        "犹豫的一秒里，没有出声":
            jump end_bad

# ------------------------------------------------------------
label end_great:
    scene bg_venice with fade
    play music "audio/bgm_ending.wav" if_changed
    show yyb at t_left with dissolve
    show jett at t_right with dissolve
    y "（深吸一口气，摘下眼镜，让所有人看见他的眼睛）各位！看着我——我能看见技能的冷却和弹道！这不是游戏！你们现在看到的「捷风」，是欧米伽地球的复制体！真正的韩善宇，一分钟前还和我一起拆掉了爆能器！"
    j "（怔住）你……要把自己暴露给全世界？"
    y "（推回眼镜，笑）我是穿越来的。本来就不属于这里。但至少这一局，我不想躲在烟雾后面。"
    c "（通讯里，得意洋洋）搞定啦！顺便说一句，这位小哥的资料我查不到——他是唯一一个连我数据库都识别不出的人哦。"
    n "Cypher 的监控影像同步公开。画面清晰地拍到 Ω-Jett 与捷风并肩又对立的瞬间——两个「捷风」同时出现在镜头里。真相大白。"
    hide yyb with dissolve
    hide jett with dissolve
    scene bg_restaurant with fade
    n "三个月后。仁寺洞。一家小餐厅重新开张，招牌写着「善宇食堂」。"
    show jett at t_right with dissolve
    show yyb at t_left with dissolve
    j "袁义博，传说中的「第六人」——特工协议史上第一个没有能力、却比谁都快的分析师。"
    y "别瞎说，我只是游戏感好。"
    j "（凑近，翠色的眼睛弯起来）那现在——你要追上我吗？"
    n "她转身跑出店门。风卷起路边的传单。"
    y "（推眼镜，笑了）来了。"
    n "仁寺洞的街道，两人奔跑，风把笑声吹得很远。"
    "「GREAT END　疾风与眼镜」达成。"
    yn "尾声：我的「战术直觉」被布史东正式登记为辐能能力，代号「第六人」。我没回去——至少现在没有。捷风终于不用再摘下面具。偶尔她还是会想起 Ω-Jett，但她说：「这次我知道，风会回来。」"
    jump credits

label end_normal_fallback:
    scene bg_venice with fade
    play music "audio/bgm_sad.wav" if_changed
    show jett at t_right with dissolve
    show yyb at t_left with dissolve
    y "（深吸一口气）各位！你们看到的「捷风」是欧米伽的复制体！真正的韩善宇——"
    n "他喊出了真相。可因为没有足够的证据链，Protocol 仍在舆论压力下对她实行了保护性收容。"
    j "（隔着玻璃）……你做到了。虽然不够漂亮。"
    y "……对不起。"
    j "别说对不起。你是我见过最勇敢的笨蛋。"
    n "捷风的名字暂时沉寂，但真相已经种下。也许有一天，它会长成树。"
    "「NORMAL END　未完的真相」达成。"
    jump credits

label end_normal:
    scene bg_venice with fade
    play music "audio/bgm_sad.wav" if_changed
    show jett at t_right with dissolve
    show yyb at t_left with dissolve
    y "……我跟你回去。"
    n "不暴露 Ω-Jett 的存在，陪捷风撤回基地接受收容。爆能器被阻止，捷风的名字得以洗清——但代价是，袁义博存在于这个世界的「锚点」消失了。"
    n "Vatican 的广场上，绿光从他脚下升起。捷风抓住他的手，却只抓住一把风。"
    j "袁义博！"
    y "（声音越来越远）我……好像要掉线了。韩善宇——你要好好吃饭！别再吃泡面了——！"
    scene bg_bedroom with fade
    n "他睁开眼。自己的房间。泡面凉了。屏幕上是 VALORANT 大厅。"
    yn "……回来了。"
    n "他走到楼下，路过那张熟悉的乒乓球桌。路灯下，玻璃的反光里映出一张脸——"
    scene photo_smile with fade
    n "还是那副黑框眼镜，还是那件蓝色T恤。镜子里的人，和故事开始时照片里的他，一模一样。"
    yn "（我回来了。变回那个没人认得的普通人。）"
    scene bg_bedroom with dissolve
    n "他沉默了很久，点开特工列表，选中捷风。"
    y "……「Try to catch me」啊。"
    n "他戴上耳机。屏幕里的捷风转过身，翠色的眼睛看着他——和那天在天台上一模一样。"
    yn "也许有一天，他会再掉线一次。"
    "「NORMAL END　隔着屏幕的风」达成。"
    jump credits

label end_bad:
    scene bg_venice with fade
    play music "audio/bgm_sad.wav" if_changed
    show jett at t_right with dissolve
    show yyb at t_left with dissolve
    n "那一秒的犹豫里，Ω-Jett 的飞刀射向捷风。袁义博闭上眼——"
    n "再睁开时，他站在自己的房间里。"
    scene bg_bedroom with fade
    yn "一切都像一场梦。他疯狂搜索新闻，却找不到任何关于「韩善宇」的信息。VALORANT 更新了新赛季，捷风的台词改了一句，他盯着那行字看了整夜。"
    scene photo_profile with fade
    n "窗外的玻璃映出他的侧脸——还是那个戴眼镜的普通人，和一切开始前一模一样。"
    yn "（什么都没发生过。对这个世界来说，我从来没存在过。）"
    scene bg_bedroom with dissolve
    yn "我明明……追过那阵风啊。"
    n "屏幕里的捷风依然在跑，依然在笑，依然说「Try to catch me」。只是这一次，她再也不会回头了。"
    "「BAD END　无人记得的旁观者」达成。"
    yn "（提示）这一次，先喊出她的名字。"
    jump credits

# ------------------------------------------------------------
label credits:
    scene photo_smile with fade
    play music "audio/bgm_ending.wav" if_changed
    n "——照片里这个人，就是袁义博本人——"
    pause 1.5
    scene bg_title with dissolve
    n "《起风时，与你并肩》"
    n "——心动协议·捷风路线——"
    n "剧本 / 程序 / 美术统筹：WorkBuddy"
    n "主角立绘：基于袁义博本人照片二创"
    n "捷风角色设定：© Riot Games（VALORANT 世界观二次创作）"
    n "美术素材：AI 生成　音乐：程序原创合成"
    n "感谢游玩。"
    return
