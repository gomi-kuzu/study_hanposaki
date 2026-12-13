from manim import *
import numpy as np


BG = "#012817"


class DualityInRobotics(Scene):
    def fit(self, mob, margin=0.8):
        if mob.width > config.frame_width - margin:
            mob.scale_to_fit_width(config.frame_width - margin)
        return mob

    def fitw(self, mob, w):
        if mob.width > w:
            mob.scale_to_fit_width(w)
        return mob

    def mix(self, items, size=24, color=WHITE, weight=NORMAL, mcolor=None):
        """'$...$' は MathTex、それ以外は Text として横に並べる"""
        parts = []
        for s in items:
            if s.startswith("$"):
                parts.append(MathTex(s.strip("$"), font_size=size * 1.4,
                                     color=mcolor or color))
            else:
                parts.append(Text(s, font_size=size, color=color, weight=weight))
        return VGroup(*parts).arrange(RIGHT, buff=0.1)

    def construct(self):
        self.camera.background_color = BG

        title = Text("おまけ：ロボティクスで出てくる双対性の例", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.8)
        self.wait(0.5)

        self.part_dual_definition(title)
        self.part_any_space()
        self.part_row_column()
        self.part_transpose()
        self.part_robot_kinematics()
        self.part_robot_square()
        self.part_statics()
        self.part_virtual_work()
        self.part_summary(title)

    # ================================================================
    # Part 1: 双対ベクトル空間の定義
    # ================================================================
    def part_dual_definition(self, title):
        self.subtitle = Text("導入：双対ベクトル空間とは", font_size=28, color=BLUE)
        self.subtitle.next_to(title, DOWN)
        self.play(Write(self.subtitle), run_time=0.6)
        self.wait(0.3)

        d1 = self.mix(["ベクトル空間", r"$\mathcal{V}$",
                       "の任意の元を入力として、スカラを返す（線形な）関数", "$f$",
                       "を考える"], size=24)
        self.fit(d1)
        d1.move_to(UP * 2.0)
        self.play(Write(d1), run_time=1.0)

        yd = -0.4
        V_ell = Ellipse(width=3.0, height=2.0, color=BLUE_B, stroke_width=3)
        V_ell.set_fill(BLUE_B, 0.12).move_to([-3.8, yd, 0])
        V_lab = MathTex(r"\mathcal{V}", font_size=42, color=BLUE_B)
        V_lab.next_to(V_ell, UP, buff=0.1)
        dots = VGroup(*[
            Dot(V_ell.get_center() + np.array([dx, dy, 0]), radius=0.05, color=GRAY_B)
            for dx, dy in [(-0.9, 0.35), (0.6, 0.5), (-0.4, -0.55), (0.8, -0.35)]
        ])
        v_pos = V_ell.get_center() + np.array([0.15, 0.0, 0])
        v_dot = Dot(v_pos, radius=0.08, color=WHITE)
        v_lab = MathTex(r"\boldsymbol{v}", font_size=32, color=WHITE)
        v_lab.next_to(v_dot, DOWN, buff=0.1)

        line = NumberLine(x_range=[-3, 3, 1], length=4.0, color=WHITE,
                          include_numbers=False).move_to([3.3, yd, 0])
        R_lab = MathTex(r"\mathbb{R}", font_size=40, color=WHITE).next_to(line, RIGHT, buff=0.2)

        self.play(FadeIn(V_ell), Write(V_lab), FadeIn(dots), run_time=0.7)
        self.play(GrowFromCenter(v_dot), Write(v_lab), Create(line), Write(R_lab),
                  run_time=0.8)

        specs = [(1.5, -PI / 10, YELLOW, "f"),
                 (-1.0, -PI / 4, ORANGE, "g"),
                 (2.5, -0.45 * PI, PINK, "h")]
        arrows, labs, vals = [], [], []
        for val, ang, col, name in specs:
            tgt = line.n2p(val)
            arr = CurvedArrow(v_pos, tgt + UP * 0.08, angle=ang, color=col, stroke_width=3)
            lab = MathTex(name, font_size=34, color=col)
            lab.move_to(arr.point_from_proportion(0.5) + UP * 0.22)
            dot = Dot(tgt, radius=0.07, color=col)
            arrows.append(arr)
            labs.append(lab)
            vals.append(dot)

        fv = MathTex(r"f(\boldsymbol{v})", font_size=28, color=YELLOW)
        fv.next_to(vals[0], DOWN, buff=0.2)
        self.play(Create(arrows[0]), Write(labs[0]), run_time=0.9)
        self.play(GrowFromCenter(vals[0]), Write(fv), run_time=0.5)

        eq_f = MathTex(
            r"f:\ \mathcal{V}\to\mathbb{R},\qquad "
            r"f(\alpha\boldsymbol{u}+\beta\boldsymbol{v})"
            r"=\alpha f(\boldsymbol{u})+\beta f(\boldsymbol{v})",
            font_size=36, color=WHITE,
        )
        eq_f.move_to(DOWN * 1.75 + RIGHT * 1.5)
        self.play(Write(eq_f), run_time=1.0)
        self.wait(0.6)

        self.play(
            *[Create(a) for a in arrows[1:]], *[Write(l) for l in labs[1:]],
            *[GrowFromCenter(d) for d in vals[1:]],
            run_time=1.0,
        )
        lab_grp = VGroup(*labs)
        box = DashedVMobject(SurroundingRectangle(lab_grp, color=GOLD, buff=0.15),
                             num_dashes=30)
        dual_lab = MathTex(r"\mathcal{V}^{*}", font_size=40, color=GOLD)
        dual_lab.next_to(box, RIGHT, buff=0.15)
        self.play(Create(box), Write(dual_lab), run_time=0.7)

        d2 = self.mix(["このような関数が張る空間", r"$\mathcal{V}^{*}$",
                       "を、", r"$\mathcal{V}$", "の双対ベクトル空間と呼ぶ"],
                      size=25, color=GOLD, weight=BOLD)
        self.fit(d2)
        d2.move_to(DOWN * 2.55)
        self.play(Write(d2), run_time=1.0)
        self.wait(2.0)

        self.play(
            FadeOut(VGroup(d1, V_ell, V_lab, dots, v_dot, v_lab, line, R_lab, fv,
                           *arrows, *labs, *vals, box, dual_lab, eq_f, d2)),
        )
        self.wait(0.3)

    # ================================================================
    # Part 1b: もとの空間は何でもよい
    # ================================================================
    def part_any_space(self):
        sub = Text("もとのベクトル空間は何でもよい", font_size=28, color=BLUE)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        t1 = Text("もとの空間は、ベクトル空間の定義を満たしていれば何でもよい",
                  font_size=25, color=WHITE)
        self.fit(t1)
        t1.move_to(UP * 1.9)
        self.play(Write(t1), run_time=0.9)

        t2 = Text("第2部で見たように、関数の空間も基底を定めれば実数ベクトル空間と等価に扱える",
                  font_size=24, color=WHITE)
        self.fit(t2)
        t2.move_to(UP * 1.1)
        self.play(Write(t2), run_time=1.0)

        g_eq = MathTex(
            r"g(x) = c_1\varphi_1(x) + c_2\varphi_2(x) + \cdots + c_n\varphi_n(x)",
            font_size=38, color=TEAL,
        )
        lr = MathTex(r"\Longleftrightarrow", font_size=44, color=GRAY)
        c_vec = MathTex(r"\begin{bmatrix} c_1 \\ c_2 \\ \vdots \\ c_n \end{bmatrix}"
                        r"\in \mathbb{R}^n", font_size=38, color=BLUE_B)
        row = VGroup(g_eq, lr, c_vec).arrange(RIGHT, buff=0.4)
        self.fit(row)
        row.move_to(DOWN * 0.6)
        self.play(Write(g_eq), run_time=1.0)
        self.play(Write(lr), FadeIn(c_vec, shift=LEFT * 0.3), run_time=0.8)
        basis_note = self.mix(["基底", r"$\{\varphi_i\}$", "を固定すれば、係数を並べた縦ベクトルと一対一"],
                              size=20, color=GRAY)
        basis_note.next_to(row, DOWN, buff=0.35)
        self.play(FadeIn(basis_note), run_time=0.5)
        self.wait(0.8)

        t3 = self.mix(["→ 以下では、", r"$n$", "次元の実ベクトル空間",
                       r"$\mathbb{R}^n$", "で考えれば十分"],
                      size=25, color=GOLD, weight=BOLD)
        self.fit(t3)
        t3.move_to(DOWN * 2.8)
        self.play(Write(t3), run_time=0.9)
        self.wait(1.8)

        self.play(FadeOut(VGroup(t1, t2, row, basis_note, t3)))
        self.wait(0.3)

    # ================================================================
    # Part 2: 縦ベクトルと横ベクトル
    # ================================================================
    def part_row_column(self):
        sub = Text("簡単な例：縦ベクトルと横ベクトル", font_size=28, color=BLUE)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        r1 = self.mix([r"$n$", "次元の実ベクトル空間を縦ベクトルの集合で定義し、内積で得られるスカラを関数の返り値とみる"],
                      size=23)
        self.fit(r1)
        r1.move_to(UP * 2.05)
        self.play(Write(r1), run_time=1.0)

        eq = MathTex(
            r"\boldsymbol{w}^{\top}\boldsymbol{x}", "=",
            r"\begin{bmatrix} w_1 & w_2 & \cdots & w_n \end{bmatrix}",
            r"\begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}",
            "=", r"\sum_{i=1}^{n} w_i x_i",
            font_size=40, color=WHITE,
        )
        eq[2].set_color(ORANGE)
        eq[3].set_color(BLUE_B)
        eq[5].set_color(YELLOW)
        eq.move_to(UP * 0.1)

        lab_row = Text("横ベクトル（関数）", font_size=20, color=ORANGE)
        lab_row.next_to(eq[2], DOWN, buff=0.3)
        lab_col = Text("縦ベクトル（入力）", font_size=20, color=BLUE_B)
        lab_col.next_to(eq[3], UP, buff=0.15)
        lab_sc = Text("スカラ（返り値）", font_size=20, color=YELLOW)
        lab_sc.next_to(eq[5], DOWN, buff=0.2)

        self.play(Write(eq[3]), FadeIn(lab_col), run_time=0.8)
        self.play(Write(eq[2]), FadeIn(lab_row), run_time=0.8)
        self.play(Write(eq[0]), Write(eq[1]), Write(eq[4]), Write(eq[5]), FadeIn(lab_sc),
                  run_time=1.0)
        self.wait(0.5)

        m1 = self.mix(["横ベクトル", r"$\boldsymbol{w}^{\top}$",
                       "は「縦ベクトルを入力してスカラを返す線形な関数」とみなせる"],
                      size=24)
        self.fit(m1)
        m1.move_to(DOWN * 1.75)
        self.play(Write(m1), run_time=0.9)
        m2 = self.mix(["→", r"$n$", "次元の横ベクトル空間は、縦ベクトル空間の双対ベクトル空間"],
                      size=25, color=GOLD, weight=BOLD)
        self.fit(m2)
        m2.move_to(DOWN * 2.5)
        self.play(Write(m2), run_time=0.9)
        self.wait(1.6)

        # 立場を入れ替える
        lab_row2 = Text("横ベクトル（入力）", font_size=20, color=ORANGE).move_to(lab_row)
        lab_col2 = Text("縦ベクトル（関数）", font_size=20, color=BLUE_B).move_to(lab_col)
        m3 = Text("（ちなみに、縦ベクトルを「横ベクトルを入力する関数」とみれば、逆向きにも双対）",
                  font_size=22, color=GRAY)
        self.fit(m3)
        m3.move_to(DOWN * 3.25)
        self.play(
            Transform(lab_row, lab_row2), Transform(lab_col, lab_col2),
            Indicate(eq[3], color=BLUE_B), Write(m3),
            run_time=1.2,
        )
        self.wait(2.0)

        self.play(FadeOut(VGroup(r1, eq, lab_row, lab_col, lab_sc, m1, m2, m3)))
        self.wait(0.3)

    # ================================================================
    # 双対の四角形の図
    # ================================================================
    def dual_square(self, elems, k_tex, kt_tex, top_eq, bot_eq, pair_tex, pair_txt,
                    caps=None, xs=3.0, yt=1.3, yb=-0.8):
        pos = [(-xs, yt), (xs, yt), (-xs, yb), (xs, yb)]
        cols = [BLUE_B, BLUE_B, ORANGE, ORANGE]
        nodes = VGroup()
        for (x, y), el, c in zip(pos, elems, cols):
            rect = RoundedRectangle(width=1.9, height=1.0, corner_radius=0.15)
            rect.set_stroke(c, 3).set_fill(c, 0.15).move_to([x, y, 0])
            lab = MathTex(el, font_size=34, color=WHITE)
            self.fitw(lab, 1.7)
            lab.move_to(rect)
            nodes.add(VGroup(rect, lab))

        arr_k = Arrow(nodes[0].get_right(), nodes[1].get_left(), buff=0.1, color=WHITE,
                      stroke_width=4)
        k_lab = MathTex(k_tex, font_size=38, color=GREEN).next_to(arr_k, UP, buff=0.08)
        arr_kt = Arrow(nodes[3].get_left(), nodes[2].get_right(), buff=0.1, color=WHITE,
                       stroke_width=4)
        kt_lab = MathTex(kt_tex, font_size=38, color=GREEN).next_to(arr_kt, DOWN, buff=0.08)

        top_m = MathTex(top_eq, font_size=34, color=YELLOW).next_to(arr_k, DOWN, buff=0.2)
        bot_m = MathTex(bot_eq, font_size=34, color=YELLOW).next_to(arr_kt, UP, buff=0.2)

        pairs = VGroup()
        for k, (side, it, ib) in enumerate([(LEFT, 0, 2), (RIGHT, 1, 3)]):
            ln = DashedLine(nodes[it].get_bottom(), nodes[ib].get_top(), color=GRAY,
                            dash_length=0.1)
            lab = VGroup(
                MathTex(pair_tex[k], font_size=28, color=GOLD),
                Text(pair_txt, font_size=18, color=GRAY),
            ).arrange(DOWN, buff=0.06).next_to(ln, side, buff=0.15)
            pairs.add(VGroup(ln, lab))

        cap_grp = VGroup()
        if caps is not None:
            for i, s in enumerate(caps):
                side = LEFT if i in (0, 2) else RIGHT
                cap_grp.add(Text(s, font_size=20, color=cols[i]).next_to(nodes[i], side,
                                                                         buff=0.15))

        return {
            "nodes": nodes,
            "k": VGroup(arr_k, k_lab),
            "kt": VGroup(arr_kt, kt_lab),
            "top_eq": top_m,
            "bot_eq": bot_m,
            "pairs": pairs,
            "caps": cap_grp,
        }

    def generic_square(self):
        return self.dual_square(
            elems=[r"\boldsymbol{b}\in\mathcal{B}", r"\boldsymbol{a}\in\mathcal{A}",
                   r"\boldsymbol{d}\in\mathcal{D}", r"\boldsymbol{c}\in\mathcal{C}"],
            k_tex="K", kt_tex=r"K^{\top}",
            top_eq=r"\boldsymbol{a} = K\boldsymbol{b}",
            bot_eq=r"K^{\top}\boldsymbol{c} = \boldsymbol{d}",
            pair_tex=[r"\boldsymbol{d}^{\top}\boldsymbol{b}", r"\boldsymbol{c}^{\top}\boldsymbol{a}"],
            pair_txt="標準内積",
        )

    # ================================================================
    # Part 3: 線形写像と転置
    # ================================================================
    def part_transpose(self):
        sub = Text("双対ベクトル空間の面白い性質", font_size=28, color=GOLD)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        S = self.generic_square()
        msg_y = DOWN * 3.35

        m1 = self.mix(["標準基底で定義した2つのベクトル空間", r"$\mathcal{A},\mathcal{B}$",
                       "の間に線形写像", "$K$", "があるとする"], size=23)
        self.fit(m1)
        m1.move_to(msg_y)
        self.play(Write(m1), run_time=0.9)
        self.play(FadeIn(S["nodes"][0]), FadeIn(S["nodes"][1]), run_time=0.6)
        self.play(GrowArrow(S["k"][0]), Write(S["k"][1]), run_time=0.6)
        self.play(Write(S["top_eq"]), run_time=0.7)
        self.wait(0.8)

        m2 = self.mix(["それぞれに標準内積で双対ベクトル空間", r"$\mathcal{C},\mathcal{D}$",
                       "を定義する"], size=23)
        self.fit(m2)
        m2.move_to(msg_y)
        self.play(FadeOut(m1), Write(m2), run_time=0.8)
        self.play(FadeIn(S["nodes"][3]), Create(S["pairs"][1][0]), FadeIn(S["pairs"][1][1]),
                  run_time=0.8)
        self.play(FadeIn(S["nodes"][2]), Create(S["pairs"][0][0]), FadeIn(S["pairs"][0][1]),
                  run_time=0.8)
        self.wait(0.8)

        m3 = self.mix(["$\\boldsymbol{c}$", "が", "$\\boldsymbol{a}$",
                       "に返すスカラを、", "$\\boldsymbol{b}$", "の言葉で書き直すと…"],
                      size=23)
        self.fit(m3)
        m3.move_to(msg_y)
        self.play(FadeOut(m2), Write(m3), run_time=0.8)

        eq = MathTex(
            r"\boldsymbol{c}^{\top}\boldsymbol{a}", "=",
            r"\boldsymbol{c}^{\top}K\boldsymbol{b}", "=",
            r"(K^{\top}\boldsymbol{c})^{\top}\boldsymbol{b}", "=",
            r"\boldsymbol{d}^{\top}\boldsymbol{b}",
            font_size=40, color=WHITE,
        )
        eq.move_to(DOWN * 2.05)
        n2 = MathTex(r"(AB)^{\top} = B^{\top}A^{\top}", font_size=24,
                     color=GRAY).next_to(eq[4], DOWN, buff=0.15)
        n3 = MathTex(r"\boldsymbol{d} := K^{\top}\boldsymbol{c}", font_size=26,
                     color=GOLD).next_to(eq[6], DOWN, buff=0.15)
        # \text{を代入} は日本語なので Text に置き換え
        n1 = VGroup(
            Text("を代入", font_size=16, color=GRAY),
        ).arrange(RIGHT, buff=0.06).next_to(eq[2], DOWN, buff=0.15)

        self.play(TransformFromCopy(S["pairs"][1][1][0], eq[0]), run_time=0.8)
        self.play(Write(eq[1]), TransformFromCopy(S["top_eq"], eq[2]), FadeIn(n1), run_time=1.0)
        self.wait(0.5)
        self.play(Write(eq[3]), Write(eq[4]), FadeIn(n2), run_time=1.0)
        self.wait(0.5)
        self.play(Write(eq[5]), Write(eq[6]), FadeIn(n3), run_time=1.0)
        self.play(Indicate(eq[6], color=GOLD), Indicate(S["pairs"][0][1][0], color=GOLD),
                  run_time=1.0)
        self.wait(0.5)

        # d = K^T c を図に戻す
        self.play(TransformFromCopy(n3, S["bot_eq"]), run_time=1.0)
        self.play(GrowArrow(S["kt"][0]), Write(S["kt"][1]), run_time=0.7)
        self.wait(0.4)

        m4 = self.mix(["新しい2つの空間", r"$\mathcal{C},\mathcal{D}$", "は、転置行列",
                       r"$K^{\top}$", "で結ばれる（向きは逆）"],
                      size=24, color=GOLD, weight=BOLD)
        self.fit(m4)
        m4.move_to(msg_y)
        box_t = SurroundingRectangle(S["top_eq"], color=YELLOW, buff=0.1)
        box_b = SurroundingRectangle(S["bot_eq"], color=YELLOW, buff=0.1)
        self.play(FadeOut(m3), Write(m4), Create(box_t), Create(box_b), run_time=1.0)
        self.play(Indicate(S["k"]), Indicate(S["kt"]), run_time=1.0)
        self.wait(1.8)

        m5 = Text("ここまではあくまで線形代数の話。ここから、ロボティクスでの例を見てみよう",
                  font_size=24, color=WHITE)
        self.fit(m5)
        m5.move_to(msg_y)
        self.play(FadeOut(m4), Write(m5), run_time=0.9)
        self.wait(1.6)

        self.play(FadeOut(VGroup(*S.values(), eq, n1, n2, n3, box_t, box_b, m5)))
        self.wait(0.3)

    # ================================================================
    # ロボットアームの図
    # ================================================================
    def robot_arm(self):
        O = np.array([-5.0, -1.8, 0])
        a1, a12 = 65 * DEGREES, -15 * DEGREES
        J1 = O + 1.9 * np.array([np.cos(a1), np.sin(a1), 0])
        P = J1 + 1.6 * np.array([np.cos(a12), np.sin(a12), 0])

        ground = Line(O + np.array([-0.9, -0.3, 0]), O + np.array([0.9, -0.3, 0]),
                      color=GRAY, stroke_width=3)
        base = Rectangle(width=0.6, height=0.3).move_to(O + DOWN * 0.15)
        base.set_stroke(GRAY_B, 2).set_fill(GRAY_D, 1.0)
        link1 = Line(O, J1, color=GRAY_B, stroke_width=12)
        link2 = Line(J1, P, color=GRAY_B, stroke_width=12)
        j0 = Circle(radius=0.14).move_to(O).set_stroke(WHITE, 3).set_fill(BG, 1.0)
        j1 = Circle(radius=0.14).move_to(J1).set_stroke(WHITE, 3).set_fill(BG, 1.0)
        ee = Dot(P, radius=0.1, color=WHITE)
        arm = VGroup(ground, base, link1, link2, j0, j1, ee)
        return arm, O, J1, P

    def joint_arc(self, center, a0, a1, radius, color):
        arc = Arc(radius=radius, start_angle=a0 * DEGREES, angle=(a1 - a0) * DEGREES,
                  arc_center=center, color=color, stroke_width=3)
        arc.add_tip(tip_length=0.15, tip_width=0.15)
        return arc

    # ================================================================
    # Part 4: 微分運動学と仕事
    # ================================================================
    def part_robot_kinematics(self):
        sub = Text("ロボティクスの例：微分運動学", font_size=28, color=TEAL)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        RX, W = 3.1, 6.4

        arm, O, J1, P = self.robot_arm()
        self.play(FadeIn(arm), run_time=0.8)

        r1 = Text("2話や16〜18話のおまけ資料：微分運動学", font_size=24, color=WHITE)
        self.fitw(r1, W)
        r1.move_to([RX, 1.9, 0])
        self.play(Write(r1), run_time=0.8)

        dq1 = self.joint_arc(O, 80, 150, 0.5, BLUE_B)
        dq2 = self.joint_arc(J1, 5, 110, 0.45, BLUE_B)
        dq1_l = MathTex(r"\dot{q}_1", font_size=30, color=BLUE_B)
        dq1_l.move_to(O + 0.85 * np.array([np.cos(140 * DEGREES), np.sin(140 * DEGREES), 0]))
        dq2_l = MathTex(r"\dot{q}_2", font_size=30, color=BLUE_B)
        dq2_l.move_to(J1 + 0.8 * np.array([np.cos(75 * DEGREES), np.sin(75 * DEGREES), 0]))
        dp = Arrow(P, P + np.array([0.45, 0.95, 0]), buff=0, color=GREEN, stroke_width=4)
        dp_l = MathTex(r"\dot{\boldsymbol{p}}", font_size=34, color=GREEN)
        dp_l.next_to(dp.get_end(), RIGHT, buff=0.1)

        eq1 = MathTex(r"\dot{\boldsymbol{p}}", "=", "J", r"\dot{\boldsymbol{q}}",
                      font_size=56, color=WHITE)
        eq1[0].set_color(GREEN)
        eq1[2].set_color(YELLOW)
        eq1[3].set_color(BLUE_B)
        eq1.move_to([RX, 0.6, 0])
        l_p = Text("手先速度", font_size=20, color=GREEN).next_to(eq1[0], DOWN, buff=0.2)
        l_p.shift(LEFT * 0.3)
        l_q = Text("関節速度", font_size=20, color=BLUE_B).next_to(eq1[3], DOWN, buff=0.2)
        l_q.shift(RIGHT * 0.3)
        l_J = Text("ヤコビ行列", font_size=20, color=YELLOW).next_to(eq1[2], UP, buff=0.2)

        self.play(Create(dq1), Create(dq2), Write(dq1_l), Write(dq2_l), run_time=0.8)
        self.play(GrowArrow(dp), Write(dp_l), run_time=0.6)
        self.play(Write(eq1), run_time=0.9)
        self.play(FadeIn(l_p), FadeIn(l_q), FadeIn(l_J), run_time=0.6)

        r2 = Text("関節速度空間と手先速度空間を、ヤコビ行列 J が結ぶ", font_size=23,
                  color=WHITE)
        self.fitw(r2, W)
        r2.move_to([RX, -0.75, 0])
        self.play(Write(r2), run_time=0.8)
        self.wait(1.2)

        # Δt をかける
        r3 = self.mix(["両辺に微小時間", r"$\Delta t$", "をかけても、等式は成り立つ"], size=23)
        self.fitw(r3, W)
        r3.move_to([RX, -1.65, 0])
        eq2 = MathTex(r"\Delta t\,\dot{\boldsymbol{p}}", "=", "J",
                      r"(\Delta t\,\dot{\boldsymbol{q}})", font_size=50, color=WHITE)
        eq2[0].set_color(GREEN)
        eq2[2].set_color(YELLOW)
        eq2[3].set_color(BLUE_B)
        eq2.move_to(eq1)
        self.play(Write(r3), run_time=0.8)
        self.play(ReplacementTransform(eq1, eq2), FadeOut(l_p), FadeOut(l_q), FadeOut(l_J),
                  run_time=1.0)
        r4 = Text("Δt をかけた各ベクトル（微小な移動量）も、依然もとの空間の元",
                  font_size=22, color=GRAY)
        self.fitw(r4, W)
        r4.move_to([RX, -2.4, 0])
        self.play(FadeIn(r4), run_time=0.6)
        self.wait(1.6)

        # 仕事
        sub2 = Text("ロボティクスの例：仕事", font_size=28, color=TEAL)
        sub2.move_to(self.subtitle)
        self.play(
            Transform(self.subtitle, sub2),
            FadeOut(r1), FadeOut(r2), FadeOut(r3), FadeOut(r4),
            eq2.animate.move_to([RX, 1.85, 0]).scale(0.8),
            run_time=0.8,
        )

        tau1 = self.joint_arc(O, 80, 150, 0.5, RED)
        tau2 = self.joint_arc(J1, 5, 110, 0.45, RED)
        tau1_l = MathTex(r"\tau_1", font_size=30, color=RED).move_to(dq1_l)
        tau2_l = MathTex(r"\tau_2", font_size=30, color=RED).move_to(dq2_l)
        F = Arrow(P, P + np.array([0.95, 0.35, 0]), buff=0, color=RED, stroke_width=4)
        F_l = MathTex(r"\boldsymbol{F}", font_size=34, color=RED)
        F_l.next_to(F.get_end(), RIGHT, buff=0.1)

        w0 = Text("力 × 移動量 ＝ 仕事", font_size=26, color=GOLD, weight=BOLD)
        w0.move_to([RX, 0.95, 0])
        self.play(Write(w0), run_time=0.7)

        w1 = self.mix([r"$\boldsymbol{\tau}^{\top}(\Delta t\,\dot{\boldsymbol{q}})$",
                       "：各軸トルクがする仕事"], size=23)
        w1[0].set_color(RED)
        self.fitw(w1, W)
        w1.move_to([RX, 0.1, 0])
        self.play(
            ReplacementTransform(dq1, tau1), ReplacementTransform(dq2, tau2),
            ReplacementTransform(dq1_l, tau1_l), ReplacementTransform(dq2_l, tau2_l),
            Write(w1),
            run_time=1.0,
        )
        self.wait(0.6)

        w2 = self.mix([r"$\boldsymbol{F}^{\top}(\Delta t\,\dot{\boldsymbol{p}})$",
                       "：手先レンチがする仕事"], size=23)
        w2[0].set_color(RED)
        self.fitw(w2, W)
        w2.move_to([RX, -0.75, 0])
        self.play(ReplacementTransform(dp, F), ReplacementTransform(dp_l, F_l), Write(w2),
                  run_time=1.0)
        w3 = Text("レンチ F：並進力と回転力（モーメント）を合わせたもの",
                  font_size=20, color=GRAY)
        self.fitw(w3, W)
        w3.move_to([RX, -1.5, 0])
        self.play(FadeIn(w3), run_time=0.6)
        self.wait(1.2)

        w4 = Text("仕事を「関数の返り値」とみれば…", font_size=25, color=GOLD, weight=BOLD)
        self.fitw(w4, W)
        w4.move_to([RX, -2.5, 0])
        self.play(Write(w4), run_time=0.8)
        self.wait(1.4)

        self.play(FadeOut(VGroup(arm, tau1, tau2, tau1_l, tau2_l, F, F_l,
                                 eq2, w0, w1, w2, w3, w4)))
        self.wait(0.3)

    # ================================================================
    # Part 4b: 双対の図に当てはめる
    # ================================================================
    def part_robot_square(self):
        sub = Text("さっきの図に当てはめると", font_size=28, color=TEAL)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        G = self.generic_square()
        Rb = self.dual_square(
            elems=[r"\Delta t\,\dot{\boldsymbol{q}}", r"\Delta t\,\dot{\boldsymbol{p}}",
                   r"\boldsymbol{\tau}", r"\boldsymbol{F}"],
            k_tex="J", kt_tex=r"J^{\top}",
            top_eq=r"\Delta t\,\dot{\boldsymbol{p}} = J\,(\Delta t\,\dot{\boldsymbol{q}})",
            bot_eq=r"J^{\top}\boldsymbol{F} = \boldsymbol{\tau}",
            pair_tex=[r"\boldsymbol{\tau}^{\top}(\Delta t\,\dot{\boldsymbol{q}})",
                      r"\boldsymbol{F}^{\top}(\Delta t\,\dot{\boldsymbol{p}})"],
            pair_txt="仕事",
            caps=["関節速度空間", "手先速度空間", "関節トルク空間", "手先レンチ空間"],
        )

        gen_parts = VGroup(G["nodes"], G["k"], G["top_eq"], G["pairs"])
        self.play(FadeIn(gen_parts), run_time=0.8)
        self.wait(0.6)

        # 上段：速度空間
        self.play(
            Transform(G["nodes"][0], Rb["nodes"][0]), Transform(G["nodes"][1], Rb["nodes"][1]),
            Transform(G["k"], Rb["k"]), Transform(G["top_eq"], Rb["top_eq"]),
            FadeIn(Rb["caps"][0]), FadeIn(Rb["caps"][1]),
            run_time=1.2,
        )
        self.wait(0.5)
        # 下段：レンチ・トルク空間
        self.play(
            Transform(G["nodes"][2], Rb["nodes"][2]), Transform(G["nodes"][3], Rb["nodes"][3]),
            Transform(G["pairs"], Rb["pairs"]),
            FadeIn(Rb["caps"][2]), FadeIn(Rb["caps"][3]),
            run_time=1.2,
        )
        self.wait(0.5)

        m1 = Text("手先レンチ空間・関節トルク空間は、手先速度空間・関節速度空間の双対空間とみなせる",
                  font_size=23, color=WHITE)
        self.fit(m1)
        m1.move_to(DOWN * 2.3)
        self.play(Write(m1), run_time=1.0)
        self.wait(1.0)

        m2 = Text("手先のユークリッド空間・各軸のコンフィグレーション空間の基底は標準基底、"
                  "仕事の計算は標準内積",
                  font_size=21, color=GRAY)
        self.fit(m2)
        m2.move_to(DOWN * 2.95)
        self.play(FadeIn(m2), run_time=0.7)
        self.wait(0.8)

        m3 = self.mix(["→ 線形代数の枠組みだけで", r"$J^{\top}\boldsymbol{F} = \boldsymbol{\tau}$",
                       "が導ける"], size=25, color=GOLD, weight=BOLD)
        self.fit(m3)
        m3.move_to(DOWN * 3.55)
        self.play(Write(m3), run_time=0.8)
        self.play(GrowArrow(Rb["kt"][0]), Write(Rb["kt"][1]),
                  TransformFromCopy(m3[1], Rb["bot_eq"]), run_time=1.2)
        box = SurroundingRectangle(Rb["bot_eq"], color=YELLOW, buff=0.1)
        self.play(Create(box), run_time=0.5)
        self.wait(2.0)

        self.play(FadeOut(VGroup(*G.values(), Rb["caps"], Rb["kt"], Rb["bot_eq"], box,
                                 m1, m2, m3)))
        self.wait(0.3)

    # ================================================================
    # Part 5: 静力学と双対性
    # ================================================================
    def part_statics(self):
        sub = Text("静力学の式と「双対性」", font_size=28, color=GOLD)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        st = MathTex(r"\boldsymbol{\tau}", "=", r"J^{\top}", r"\boldsymbol{F}",
                     font_size=60, color=WHITE)
        st[0].set_color(RED)
        st[2].set_color(YELLOW)
        st[3].set_color(RED)
        st.move_to(UP * 1.1)
        st_box = SurroundingRectangle(st, color=YELLOW, buff=0.2)
        self.play(Write(st), Create(st_box), run_time=1.0)

        s1 = Text("外力と各軸トルクの釣り合い関係を表す「静力学」の式",
                  font_size=25, color=WHITE)
        s1.move_to(DOWN * 0.3)
        s2 = Text("→ 力制御などで利用される", font_size=24, color=GREEN)
        s2.move_to(DOWN * 1.1)
        self.play(Write(s1), run_time=0.9)
        self.play(Write(s2), run_time=0.7)
        self.wait(1.8)

        self.play(FadeOut(VGroup(st, st_box, s1, s2)))

        def column(x, head, head_col, tex, desc):
            h = Text(head, font_size=28, color=head_col, weight=BOLD)
            e = MathTex(tex, font_size=48, color=WHITE)
            d = Text(desc, font_size=20, color=GRAY)
            g = VGroup(h, e, d).arrange(DOWN, buff=0.4)
            g.move_to([x, 0.4, 0])
            return g

        left = column(-3.4, "微分運動学", GREEN, r"\dot{\boldsymbol{p}} = J\,\dot{\boldsymbol{q}}",
                      "関節速度 → 手先速度")
        right = column(3.4, "静力学", RED, r"\boldsymbol{\tau} = J^{\top}\boldsymbol{F}",
                       "手先レンチ → 関節トルク")
        mid = VGroup(
            MathTex(r"\Longleftrightarrow", font_size=56, color=GOLD),
            Text("双対", font_size=24, color=GOLD, weight=BOLD),
        ).arrange(DOWN, buff=0.1).move_to([0, left[1].get_center()[1], 0])

        self.play(FadeIn(left), run_time=0.8)
        self.play(FadeIn(right), run_time=0.8)
        self.play(GrowFromCenter(mid), run_time=0.7)

        d1 = Text("変換の向きは逆で、行列は転置の関係", font_size=24, color=WHITE)
        d1.move_to(DOWN * 1.7)
        self.play(Write(d1), run_time=0.8)
        d2 = Text("この2式のもつ性質を「微分運動学と静力学の双対性」と呼ぶ",
                  font_size=26, color=GOLD, weight=BOLD)
        self.fit(d2)
        d2.move_to(DOWN * 2.6)
        self.play(Write(d2), run_time=1.0)
        self.wait(2.2)

        self.play(FadeOut(VGroup(left, right, mid, d1, d2)))
        self.wait(0.3)

    # ================================================================
    # Part 6: 補足 仮想仕事の原理
    # ================================================================
    def part_virtual_work(self):
        sub = Text("補足：仮想仕事の原理", font_size=28, color=PURPLE_B)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.5)

        v0 = Text("ちなみにこの関係は、「仮想仕事の原理」を使っても導ける",
                  font_size=25, color=WHITE)
        self.fit(v0)
        v0.move_to(UP * 1.9)
        self.play(Write(v0), run_time=0.9)

        v1 = self.mix(["仮想変位", r"$\delta\boldsymbol{q}$", "と", r"$\delta\boldsymbol{p}$",
                       "に対し、各軸がする仕事と手先への外力（手先力の反力）がする仕事を", r"W", "とする"], size=22, color=GRAY)
        self.fit(v1)
        v1.move_to(UP * 1.1)
        e1 = MathTex(r"\boldsymbol{\tau}^{\top}\delta\boldsymbol{q}-\boldsymbol{F}^{\top}\delta\boldsymbol{p}=W,\qquad",
                     r"\delta\boldsymbol{p} = J\,\delta\boldsymbol{q}",
                     font_size=40, color=WHITE)
        e1.move_to(UP * 0.25)
        e2 = VGroup(
            MathTex(r"\Rightarrow\ (\boldsymbol{\tau} - J^{\top}\boldsymbol{F})^{\top}"
                    r"\delta\boldsymbol{q} = 0", font_size=40, color=WHITE),
            self.mix(["（実際の仕事", r"$W$", "は0なので）"], size=20, color=GRAY),
        ).arrange(RIGHT, buff=0.3)
        e2.move_to(DOWN * 0.75)
        e3 = MathTex(r"\Rightarrow\ \boldsymbol{\tau} = J^{\top}\boldsymbol{F}",
                     font_size=46, color=GOLD)
        e3.move_to(DOWN * 1.8)
        e3_box = SurroundingRectangle(e3, color=GOLD, buff=0.15)

        self.play(FadeIn(v1), run_time=0.6)
        self.play(Write(e1), run_time=1.0)
        self.wait(0.5)
        self.play(Write(e2), run_time=1.0)
        self.wait(0.5)
        self.play(Write(e3), Create(e3_box), run_time=0.9)

        v2 = Text("線形代数（双対空間と転置）の見方と、力学の原理が同じ式にたどり着く",
                  font_size=23, color=YELLOW, weight=BOLD)
        self.fit(v2)
        v2.move_to(DOWN * 2.7)
        self.play(Write(v2), run_time=0.9)
        self.wait(2.0)

        self.play(FadeOut(VGroup(v0, v1, e1, e2, e3, e3_box, v2)))
        self.wait(0.3)

    # ================================================================
    # Part 7: まとめ
    # ================================================================
    def part_summary(self, title):
        sub = Text("まとめ", font_size=34, color=TEAL)
        sub.move_to(self.subtitle)
        self.play(Transform(self.subtitle, sub), run_time=0.6)
        self.wait(0.3)

        summary = VGroup(
            Text("• 双対ベクトル空間：元を入力してスカラを返す線形な関数が張る空間",
                 color=WHITE, font_size=25),
            Text("• 縦ベクトル空間と横ベクトル空間は、内積を通じて互いに双対",
                 color=WHITE, font_size=25),
            Text("• 標準基底・標準内積なら、a = Kb に対して双対側は K^T c = d で結ばれる",
                 color=GOLD, font_size=25, weight=BOLD),
            Text("• 仕事を返り値とみると、レンチ・トルク空間は速度空間の双対空間",
                 color=WHITE, font_size=25),
            Text("• その結果、静力学の式 τ = J^T F が線形代数だけで導ける",
                 color=WHITE, font_size=25),
            Text("• これが「微分運動学と静力学の双対性」（仮想仕事の原理でも導ける）",
                 color=TEAL, font_size=25, weight=BOLD),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        self.fit(summary)
        summary.shift(DOWN * 0.4)

        for row in summary:
            self.play(Write(row), run_time=0.6)
            self.wait(0.15)
        self.wait(2.0)

        self.play(FadeOut(VGroup(title, self.subtitle, summary)), run_time=1.0)
        self.wait(0.5)
