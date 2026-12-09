from manim import *
import numpy as np


class TensorTrainEfficientComputation(Scene):
    def fit(self, mob, margin=0.8):
        if mob.width > config.frame_width - margin:
            mob.scale_to_fit_width(config.frame_width - margin)
        return mob

    def fit_height(self, mob, max_h):
        if mob.height > max_h:
            mob.scale_to_fit_height(max_h)
        return mob

    def construct(self):
        self.camera.background_color = "#012817"

        title = Text("圧縮過程でも効率的に計算する方法", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.8)
        self.wait(0.5)

        # ============================================================
        # Part 1: 前回の復習
        # ============================================================
        subtitle = Text("復習：28話のポイント", font_size=27, color=BLUE)
        subtitle.next_to(title, DOWN)
        self.play(Write(subtitle), run_time=0.6)
        self.wait(0.3)

        rv1 = Text(
            "巨大なベクトルは、クロネッカー積と平均場近似で",
            color=WHITE, font_size=25,
        )
        rv1.shift(UP * 1.9)
        self.fit(rv1)
        rv2 = Text(
            "少数の要素に圧縮できることを学んだ",
            color=WHITE, font_size=25,
        )
        rv2.next_to(rv1, DOWN, buff=0.2)
        self.fit(rv2)
        self.play(Write(rv1), run_time=0.8)
        self.play(Write(rv2), run_time=0.7)
        self.wait(0.3)

        rv_lab2 = Text("2変数", color=TEAL, font_size=24)
        rv_eq2 = MathTex(
            r"p_{n_1, n_2} = \sum_{r=1}^{R} p^{(1)}_{n_1, r}\, p^{(2)}_{r, n_2}",
            font_size=38, color=WHITE,
        )
        rv_row2 = VGroup(rv_lab2, rv_eq2).arrange(RIGHT, buff=0.5)
        rv_lab3 = Text("3変数", color=TEAL, font_size=24)
        rv_eq3 = MathTex(
            r"p_{n_1, n_2, n_3} = \sum_{r_1=1}^{R_1} \sum_{r_2=1}^{R_2}"
            r"p^{(1)}_{n_1, r_1}\, p^{(2)}_{r_1, n_2, r_2}\, p^{(3)}_{r_2, n_3}",
            font_size=38, color=WHITE,
        )
        rv_row3 = VGroup(rv_lab3, rv_eq3).arrange(RIGHT, buff=0.5)
        rv_rows = VGroup(rv_row2, rv_row3).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        self.fit(rv_rows)
        rv_rows.shift(DOWN * 0.4)
        self.play(Write(rv_row2), run_time=0.9)
        self.play(Write(rv_row3), run_time=1.1)
        self.wait(0.5)

        rv3 = Text(
            "今回は、これを D 変数に一般化するところから始める",
            color=GOLD, font_size=26, weight=BOLD,
        )
        rv3.shift(DOWN * 2.5)
        self.fit(rv3)
        self.play(Write(rv3), run_time=0.8)
        self.wait(1.8)

        self.play(
            FadeOut(rv1), FadeOut(rv2), FadeOut(rv_rows), FadeOut(rv3),
        )
        self.wait(0.3)

        # ============================================================
        # Part 2: 多変数への一般化
        # ============================================================
        subtitle2 = Text("多変数（D 変数）への一般化", font_size=28, color=GOLD)
        subtitle2.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle2), run_time=0.5)
        self.wait(0.3)

        gd1 = Text("要素ごとに書くと", color=WHITE, font_size=26)
        gd1.shift(UP * 1.9)
        self.play(Write(gd1), run_time=0.6)

        gd_eq = MathTex(
            r"p_{n_1, n_2, \dots, n_D} \simeq "
            r"\sum_{r_1=1}^{R_1} \cdots \sum_{r_{D-1}=1}^{R_{D-1}}"
            r"p^{(1)}_{1, n_1, r_1}\, p^{(2)}_{r_1, n_2, r_2} \cdots "
            r"p^{(D)}_{r_{D-1}, n_D, 1}",
            font_size=42, color=YELLOW,
        )
        self.fit(gd_eq)
        gd_eq.shift(UP * 0.6)
        gd_box = SurroundingRectangle(gd_eq, color=YELLOW, buff=0.2)
        self.play(Write(gd_eq), run_time=1.6)
        self.play(Create(gd_box), run_time=0.5)
        self.wait(0.5)

        gd2 = VGroup(
            Text("・隣どうしの因子は、添字", color=WHITE, font_size=24),
            MathTex(r"r_1, r_2, \dots, r_{D-1}", color=TEAL, font_size=34),
            Text("でつながっている", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        gd3 = VGroup(
            Text("・両端の因子の外側の添字は", color=WHITE, font_size=24),
            MathTex(r"1", color=TEAL, font_size=34),
            Text("に固定（全体の形をそろえるため）", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        gd_notes = VGroup(gd2, gd3).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        self.fit(gd_notes)
        gd_notes.shift(DOWN * 1.6)
        self.play(Write(gd2), run_time=0.8)
        self.play(Write(gd3), run_time=0.8)
        self.wait(1.8)

        self.play(FadeOut(gd1), FadeOut(gd_notes))
        self.play(
            VGroup(gd_eq, gd_box).animate.scale(0.75).shift(UP * 1.1),
            run_time=0.6,
        )

        gd4 = Text(
            "クロネッカー積を使って、ベクトル全体の式を書くと",
            color=WHITE, font_size=26,
        )
        gd4.next_to(gd_box, DOWN, buff=0.4)
        self.fit(gd4)
        self.play(Write(gd4), run_time=0.7)

        gd_vec = MathTex(
            r"\boldsymbol{p} = \boldsymbol{p}_{\underbrace{:, :, \dots, :}_{D}}"
            r"\simeq \sum_{r_1=1}^{R_1} \cdots \sum_{r_{D-1}=1}^{R_{D-1}}"
            r"\boldsymbol{p}^{(1)}_{1, :, r_1} \otimes \boldsymbol{p}^{(2)}_{r_1, :, r_2}"
            r"\otimes \cdots \otimes \boldsymbol{p}^{(D)}_{r_{D-1}, :, 1}",
            font_size=42, color=YELLOW,
        )
        self.fit(gd_vec, margin=1.4)
        gd_vec.next_to(gd4, DOWN, buff=0.4)
        gd_vbox = SurroundingRectangle(gd_vec, color=YELLOW, buff=0.2)
        self.play(Write(gd_vec), run_time=1.6)
        self.play(Create(gd_vbox), run_time=0.5)
        self.wait(0.4)

        gd5 = VGroup(
            Text("※", color=GRAY, font_size=22),
            MathTex(r":", color=GRAY, font_size=30),
            Text("はその添字の全要素を並べたベクトル（", color=GRAY, font_size=22),
            MathTex(r":", color=GRAY, font_size=30),
            Text("が D 個）", color=GRAY, font_size=22),
        ).arrange(RIGHT, buff=0.08)
        self.fit(gd5)
        gd5.to_edge(DOWN, buff=1.5)
        self.play(FadeIn(gd5), run_time=0.6)
        self.wait(2.0)

        self.play(
            FadeOut(gd_eq), FadeOut(gd_box), FadeOut(gd4),
            FadeOut(gd_vec), FadeOut(gd_vbox), FadeOut(gd5),
        )
        self.wait(0.3)

        # ============================================================
        # Part 3: テンソル・トレイン形式
        # ============================================================
        subtitle3 = Text("テンソル・トレイン形式", font_size=30, color=TEAL)
        subtitle3.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle3), run_time=0.5)
        self.wait(0.3)

        tt1 = VGroup(
            Text("このような近似表現を", color=WHITE, font_size=26),
            Text("テンソル・トレイン形式", color=YELLOW, font_size=30, weight=BOLD),
            Text("という", color=WHITE, font_size=26),
        ).arrange(RIGHT, buff=0.15)
        self.fit(tt1)
        tt1.shift(UP * 1.9)
        self.play(Write(tt1), run_time=0.9)
        self.wait(0.3)

        train, cores, bonds = self.tensor_train(
            core_tex=[r"p^{(1)}", r"p^{(2)}", r"p^{(3)}", None, r"p^{(D)}"],
            bond_tex=[r"r_1", r"r_2", r"r_3", r"r_{D-1}"],
            leg_tex=[r"n_1", r"n_2", r"n_3", None, r"n_D"],
            color=TEAL,
        )
        train.move_to(DOWN * 0.1)
        self.play(
            LaggedStart(*[GrowFromCenter(c) for c in cores], lag_ratio=0.15),
            run_time=1.0,
        )
        self.play(
            LaggedStart(*[Create(b) for b in bonds], lag_ratio=0.15),
            FadeIn(train[2:]),
            run_time=1.0,
        )
        self.wait(0.5)

        tt2 = VGroup(
            Text("小さなテンソルが、添字", color=WHITE, font_size=24),
            MathTex(r"r_d", color=TEAL, font_size=34),
            Text("で列車のように連結されている", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        tt2.shift(DOWN * 1.9)
        self.fit(tt2)
        self.play(Write(tt2), run_time=0.8)

        tt3 = VGroup(
            Text("要素数はおよそ", color=WHITE, font_size=24),
            MathTex(r"D \times L \times R^2", color=GREEN, font_size=36),
            Text("（", color=WHITE, font_size=24),
            MathTex(r"R_d \le R", color=WHITE, font_size=32),
            Text("）で、", color=WHITE, font_size=24),
            MathTex(r"L^D", color=RED, font_size=36),
            Text("よりずっと少ない", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.1)
        self.fit(tt3)
        tt3.next_to(tt2, DOWN, buff=0.3)
        self.play(Write(tt3), run_time=0.9)
        self.wait(2.0)

        self.play(FadeOut(tt1), FadeOut(train), FadeOut(tt2), FadeOut(tt3))
        self.wait(0.3)

        # ============================================================
        # Part 4: 注意点 — 素朴な計算ではメモリが減らない
        # ============================================================
        subtitle4 = Text("注意：どうやってこの表現を得るか？", font_size=28, color=RED)
        subtitle4.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle4), run_time=0.5)
        self.wait(0.3)

        nv1 = Text(
            "素朴なやり方：前回のように、一度巨大なベクトルを作ってから分解する",
            color=WHITE, font_size=25,
        )
        nv1.shift(UP * 1.9)
        self.fit(nv1)
        self.play(Write(nv1), run_time=0.8)

        self.naive_pipeline_animation()

        nv2 = Text(
            "これでは、計算過程でのメモリ消費量が削減できない！",
            color=RED, font_size=27, weight=BOLD,
        )
        nv2.shift(DOWN * 2.2)
        self.fit(nv2)
        self.play(Write(nv2), run_time=0.8)
        self.wait(1.2)

        nv3 = Text(
            "そこで：変数毎に特異値分解を繰り返す、効率的な方法を見ていく",
            color=GREEN, font_size=26, weight=BOLD,
        )
        nv3.next_to(nv2, DOWN, buff=0.3)
        self.fit(nv3)
        self.play(Write(nv3), run_time=0.9)
        self.wait(2.0)

        self.play(FadeOut(nv1), FadeOut(self.naive_group), FadeOut(nv2), FadeOut(nv3))
        self.wait(0.3)

        # ============================================================
        # Part 5: データ行列の圧縮
        # ============================================================
        subtitle5 = Text("例：データ行列の圧縮", font_size=30, color=YELLOW)
        subtitle5.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle5), run_time=0.5)
        self.wait(0.3)

        dm1 = Text(
            "元々のモチベーションだった、データ行列の圧縮を例に考える",
            color=WHITE, font_size=25,
        )
        dm1.shift(UP * 1.9)
        self.fit(dm1)
        self.play(Write(dm1), run_time=0.8)

        # 元のデータ行列：列が各データの辞書関数ベクトル
        col_tex = [r"\boldsymbol{\psi}(\boldsymbol{x}_1)", r"\boldsymbol{\psi}(\boldsymbol{x}_2)",
                   r"\cdots", r"\boldsymbol{\psi}(\boldsymbol{x}_N)"]
        row_mat = Matrix([col_tex], h_buff=2.0, bracket_h_buff=0.2)
        row_grp = VGroup(MathTex(r"\Psi_X =", color=WHITE), row_mat).arrange(RIGHT, buff=0.2)
        row_grp.scale(0.8).move_to(UP * 0.9)
        self.play(Write(row_grp), run_time=1.2)

        row_brace = Brace(row_mat, DOWN, buff=0.1, color=WHITE)
        row_brace_lab = Text("N 列（データ番号 n = 1, …, N）", font_size=20, color=WHITE)
        row_brace_lab.next_to(row_brace, DOWN, buff=0.1)
        self.play(GrowFromCenter(row_brace), FadeIn(row_brace_lab), run_time=0.7)

        col_hl = SurroundingRectangle(row_mat.get_entries()[0], color=YELLOW, buff=0.08)
        col_eq = MathTex(
            r"\boldsymbol{\psi}(\boldsymbol{x}_n) = \begin{bmatrix} \psi_1(\boldsymbol{x}_n) \\"
            r"\vdots \\ \psi_M(\boldsymbol{x}_n) \end{bmatrix}",
            font_size=34, color=YELLOW,
        )
        col_txt = Text("各列は、辞書関数の値を並べた\n長さ M の縦ベクトル",
                       font_size=22, color=WHITE, line_spacing=1.2)
        col_grp = VGroup(col_txt, col_eq).arrange(RIGHT, buff=0.6)
        col_grp.move_to(DOWN * 1.65)
        self.play(Create(col_hl), Write(col_eq), FadeIn(col_txt), run_time=1.1)
        self.wait(1.6)

        # 列を順に取り出して縦に積む
        stack_cap = Text("列を左から順に取り出して、縦に積み重ねる",
                         color=GOLD, font_size=25, weight=BOLD)
        stack_cap.move_to(DOWN * 2.35)
        self.fit(stack_cap)
        self.play(
            FadeOut(dm1), FadeOut(row_brace), FadeOut(row_brace_lab),
            FadeOut(col_hl), FadeOut(col_eq), FadeOut(col_txt),
            row_grp.animate.scale(0.8).move_to(UP * 1.85),
            run_time=0.8,
        )

        vec_lab = MathTex(r"\boldsymbol{\psi}_X =\mathrm{vec}(\Psi_X) =", color=WHITE)
        stack = Matrix([[t] for t in col_tex[:2]] + [[r"\vdots"]] + [[col_tex[3]]],
                       v_buff=0.75, element_alignment_corner=ORIGIN)
        rhs = MathTex(
            r"= \begin{bmatrix} \psi_1(\boldsymbol{x}_1) \\ \vdots \\"
            r"\psi_M(\boldsymbol{x}_1) \\ \psi_1(\boldsymbol{x}_2) \\ \vdots \\"
            r"\psi_M(\boldsymbol{x}_N) \end{bmatrix}",
            color=WHITE,
        )
        dm_eq = VGroup(vec_lab, stack, rhs).arrange(RIGHT, buff=0.2)
        self.fit_height(dm_eq, 3.0)
        dm_eq.move_to(DOWN * 0.35 + LEFT * 1.6)

        self.play(Write(vec_lab), FadeIn(stack.get_brackets()), Write(stack_cap), run_time=0.8)
        src = row_mat.get_entries()
        dst = stack.get_entries()
        for k in range(4):
            self.play(TransformFromCopy(src[k], dst[k]), run_time=0.55)
        self.wait(0.4)
        self.play(Write(rhs), run_time=1.2)
        self.wait(0.4)

        dm_size = VGroup(
            Text("要素数", color=WHITE, font_size=22),
            MathTex(r"N \times M", color=GOLD, font_size=32),
            Text("（", color=WHITE, font_size=22),
            MathTex(r"M = L^D", color=GOLD, font_size=32),
            Text("）", color=WHITE, font_size=22),
        ).arrange(RIGHT, buff=0.08)
        dm_size.next_to(dm_eq, RIGHT, buff=0.6)
        self.play(FadeIn(dm_size), run_time=0.6)

        dm2 = Text(
            "データ行列も縦に並べれば 1 本の巨大なベクトルになるので、",
            color=WHITE, font_size=25,
        )
        dm2.shift(DOWN * 2.35)
        self.fit(dm2)
        dm3 = Text(
            "テンソル・トレイン形式に直せば圧縮できそうである",
            color=GOLD, font_size=26, weight=BOLD,
        )
        dm3.next_to(dm2, DOWN, buff=0.2)
        self.fit(dm3)
        self.play(FadeOut(stack_cap), Write(dm2), run_time=0.8)
        self.play(Write(dm3), run_time=0.8)
        self.wait(2.0)

        self.play(FadeOut(row_grp), FadeOut(dm_eq), FadeOut(dm_size), FadeOut(dm2), FadeOut(dm3))
        self.wait(0.3)

        # ============================================================
        # Part 6: 厳密な式をクロネッカー積で書く
        # ============================================================
        subtitle6 = Text("まずは厳密な式をクロネッカー積で表す", font_size=28, color=ORANGE)
        subtitle6.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle6), run_time=0.5)
        self.wait(0.3)

        ex1 = VGroup(
            Text("d 番目の変数にのみ注目した辞書関数", color=WHITE, font_size=24),
            MathTex(r"\boldsymbol{\psi}^{(d)}(\boldsymbol{x}_n)", color=GOLD, font_size=34),
            Text("を使うと", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        self.fit(ex1)
        ex1.shift(UP * 2.0)
        self.play(Write(ex1), run_time=0.8)

        ex_eq = MathTex(
            r"\boldsymbol{\psi}_X = "
            r"\begin{bmatrix} \boldsymbol{\psi}^{(1)}(\boldsymbol{x}_1) & \dots & "
            r"\boldsymbol{\psi}^{(1)}(\boldsymbol{x}_N) \end{bmatrix}"
            r"&\otimes \begin{bmatrix} \boldsymbol{\psi}^{(2)}(\boldsymbol{x}_1) & & \mathbf{0} \\"
            r"& \ddots & \\ \mathbf{0} & & \boldsymbol{\psi}^{(2)}(\boldsymbol{x}_N) \end{bmatrix}"
            r"\otimes \cdots \\"
            r"&\cdots \otimes \begin{bmatrix} \boldsymbol{\psi}^{(D)}(\boldsymbol{x}_1) & & \mathbf{0} \\"
            r"& \ddots & \\ \mathbf{0} & & \boldsymbol{\psi}^{(D)}(\boldsymbol{x}_N) \end{bmatrix}"
            r"\otimes \begin{bmatrix} \boldsymbol{e}_1 \\ \vdots \\ \boldsymbol{e}_N \end{bmatrix}",
            font_size=32, color=YELLOW,
        )
        self.fit(ex_eq)
        self.fit_height(ex_eq, 3.3)
        ex_eq.shift(DOWN * 0.05)
        ex_box = SurroundingRectangle(ex_eq, color=YELLOW, buff=0.15)
        self.play(Write(ex_eq), run_time=2.4)
        self.play(Create(ex_box), run_time=0.5)
        self.wait(0.5)

        ex2 = VGroup(
            Text("ただし、", color=WHITE, font_size=24),
            MathTex(r"\boldsymbol{e}_n", color=TEAL, font_size=34),
            Text("は標準基底（第 n 成分だけが 1 のベクトル）", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        self.fit(ex2)
        ex2.shift(DOWN * 2.35)
        self.play(Write(ex2), run_time=0.8)
        self.wait(0.6)

        ex3 = Text(
            "※ 標準基底が一番右にあるので、先程のベクトルとは最終的な並び方が異なる",
            color=GRAY, font_size=22,
        )
        ex3.next_to(ex2, DOWN, buff=0.25)
        self.fit(ex3)
        self.play(FadeIn(ex3), run_time=0.6)
        self.wait(2.2)

        self.play(FadeOut(ex1), FadeOut(ex2), FadeOut(ex3))
        self.play(
            VGroup(ex_eq, ex_box).animate.scale(0.8).shift(UP * 0.9),
            run_time=0.6,
        )

        # 要素を追って、厳密に一致していることを確認
        ck1 = Text(
            "各ブロックの中身を追うと、要素ごとには",
            color=WHITE, font_size=25,
        )
        ck1.next_to(ex_box, DOWN, buff=0.35)
        self.fit(ck1)
        self.play(Write(ck1), run_time=0.7)

        ck_eq = MathTex(
            r"[\boldsymbol{\psi}_X]_{n_1, n_2, \dots, n_D, n}"
            r"= \psi^{(1)}_{n_1}(\boldsymbol{x}_n)\, \psi^{(2)}_{n_2}(\boldsymbol{x}_n)"
            r"\cdots \psi^{(D)}_{n_D}(\boldsymbol{x}_n)",
            font_size=38, color=GOLD,
        )
        self.fit(ck_eq)
        ck_eq.next_to(ck1, DOWN, buff=0.3)
        self.play(Write(ck_eq), run_time=1.2)
        self.wait(0.5)

        ck2 = VGroup(
            Text("つなぎの添字がデータ番号 n（", color=TEAL, font_size=23, weight=BOLD),
            MathTex(r"R_d = N", color=TEAL, font_size=32),
            Text("）のテンソル・トレイン形式になっている", color=TEAL, font_size=23,
                 weight=BOLD),
        ).arrange(RIGHT, buff=0.08)
        ck2.next_to(ck_eq, DOWN, buff=0.35)
        self.fit(ck2)
        self.play(Write(ck2), run_time=0.9)
        self.wait(2.0)

        self.play(
            FadeOut(ex_eq), FadeOut(ex_box), FadeOut(ck1), FadeOut(ck_eq), FadeOut(ck2),
        )
        self.wait(0.3)

        # ============================================================
        # Part 7: 手法のキモ — 左から変数毎に特異値分解
        # ============================================================
        subtitle7 = Text("手法のキモ：左から変数毎に特異値分解", font_size=28, color=PURPLE)
        subtitle7.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle7), run_time=0.5)
        self.wait(0.3)

        kp1 = Text(
            "この式を、左から変数毎に特異値分解していく",
            color=WHITE, font_size=26,
        )
        kp1.shift(UP * 1.9)
        self.fit(kp1)
        self.play(Write(kp1), run_time=0.8)

        self.sweep_animation()

        kp2 = Text(
            "巨大なベクトルを作らず、小さな特異値分解の繰り返しで圧縮できる",
            color=GREEN, font_size=25, weight=BOLD,
        )
        kp2.shift(DOWN * 2.3)
        self.fit(kp2)
        self.play(Write(kp2), run_time=0.9)
        self.wait(0.5)

        kp3 = Text(
            "具体的な計算手順は、教科書の解説を参照",
            color=GOLD, font_size=25,
        )
        kp3.next_to(kp2, DOWN, buff=0.3)
        self.fit(kp3)
        self.play(Write(kp3), run_time=0.7)
        self.wait(2.0)

        self.play(FadeOut(kp1), FadeOut(self.sweep_group), FadeOut(kp2), FadeOut(kp3))
        self.wait(0.3)

        # ============================================================
        # Part 8: まとめ・次回予告
        # ============================================================
        subtitle8 = Text("まとめ", font_size=34, color=TEAL)
        subtitle8.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle8), run_time=0.6)
        self.wait(0.3)

        summary = VGroup(
            Text("• D 変数に一般化すると、隣どうしがつなぎの添字で結ばれた積和になる",
                 color=WHITE, font_size=26),
            Text("• この近似表現をテンソル・トレイン形式という",
                 color=GOLD, font_size=26, weight=BOLD),
            Text("• 巨大なベクトルを作ってから SVD すると、計算途中のメモリが減らない",
                 color=WHITE, font_size=26),
            Text("• データ行列も縦に並べればベクトルなので、同じ考え方で圧縮できそう",
                 color=WHITE, font_size=26),
            Text("• 厳密な式は、変数毎の辞書と標準基底のクロネッカー積で書ける",
                 color=WHITE, font_size=26),
            Text("• この式を左から変数毎に特異値分解するのが手法のキモ",
                 color=TEAL, font_size=26, weight=BOLD),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        summary.shift(DOWN * 0.1)
        self.fit(summary)

        for row in summary:
            self.play(Write(row), run_time=0.55)
            self.wait(0.15)
        # self.wait(1.2)

        # nxt = Text(
        #     "次回：左から変数毎に特異値分解していく具体的な計算を見ていく",
        #     color=YELLOW, font_size=25, weight=BOLD,
        # )
        # nxt.to_edge(DOWN, buff=0.4)
        # self.fit(nxt)
        # self.play(Write(nxt), run_time=0.9)
        self.wait(2.0)

        self.play(
            FadeOut(VGroup(title, subtitle, summary)), # nxt)),
            run_time=1.0,
        )
        self.wait(0.5)

    # ================================================================
    # テンソル・トレインの図（コア・結合・足）
    # ================================================================
    def tensor_train(self, core_tex, bond_tex, leg_tex, color, spacing=2.2, radius=0.45):
        n = len(core_tex)
        xs = [(i - (n - 1) / 2) * spacing for i in range(n)]

        cores = []
        core_group = VGroup()
        for i, tex in enumerate(core_tex):
            pos = RIGHT * xs[i]
            if tex is None:
                c = MathTex(r"\cdots", font_size=40, color=WHITE).move_to(pos)
            else:
                circ = Circle(radius=radius).move_to(pos)
                circ.set_stroke(color, 3)
                circ.set_fill(color, 0.2)
                lab = MathTex(tex, font_size=30, color=WHITE).move_to(pos)
                c = VGroup(circ, lab)
            cores.append(c)
            core_group.add(c)

        def edge(i, side):
            if core_tex[i] is None:
                return RIGHT * xs[i] + side * 0.4
            return RIGHT * xs[i] + side * radius

        bonds = []
        bond_group = VGroup()
        bond_labels = VGroup()
        for i in range(n - 1):
            line = Line(edge(i, RIGHT), edge(i + 1, LEFT), color=WHITE, stroke_width=3)
            bonds.append(line)
            bond_group.add(line)
            lab = MathTex(bond_tex[i], font_size=30, color=TEAL)
            lab.next_to(line, UP, buff=0.12)
            bond_labels.add(lab)

        legs = VGroup()
        leg_labels = VGroup()
        for i, tex in enumerate(leg_tex):
            if tex is None:
                continue
            top = RIGHT * xs[i] + DOWN * radius
            leg = Line(top, top + DOWN * 0.55, color=WHITE, stroke_width=3)
            legs.add(leg)
            lab = MathTex(tex, font_size=30, color=GOLD)
            lab.next_to(leg, DOWN, buff=0.1)
            leg_labels.add(lab)

        train = VGroup(core_group, bond_group, bond_labels, legs, leg_labels)
        return train, cores, bonds

    # ================================================================
    # 素朴な方法：巨大ベクトル → 行列 → SVD（メモリが膨らむ）
    # ================================================================
    def naive_pipeline_animation(self):
        y = UP * 0.35
        # 巨大なベクトル（細長い棒）
        vec = Rectangle(width=0.35, height=2.4)
        vec.set_stroke(RED, 2)
        vec.set_fill(RED, 0.35)
        vec.move_to(LEFT * 4.6 + y)
        vec_lab = VGroup(
            MathTex(r"\boldsymbol{p}", font_size=32, color=RED),
            MathTex(r"(L^D)", font_size=28, color=RED),
        ).arrange(DOWN, buff=0.08)
        vec_lab.next_to(vec, LEFT, buff=0.25)
        vec_txt = Text("巨大なベクトル", font_size=20, color=WHITE)
        vec_txt.next_to(vec, DOWN, buff=0.2)

        arr1 = Arrow(LEFT * 4.1 + y, LEFT * 2.5 + y, color=WHITE, buff=0)
        arr1_txt = Text("並べ直す", font_size=20, color=WHITE)
        arr1_txt.next_to(arr1, UP, buff=0.1)

        mat = Rectangle(width=1.8, height=1.8)
        mat.set_stroke(RED, 2)
        mat.set_fill(RED, 0.35)
        mat.move_to(LEFT * 1.4 + y)
        mat_lab = MathTex(r"P", font_size=36, color=WHITE).move_to(mat.get_center())
        mat_txt = Text("巨大な行列", font_size=20, color=WHITE)
        mat_txt.next_to(mat, DOWN, buff=0.2)

        arr2 = Arrow(LEFT * 0.3 + y, RIGHT * 1.3 + y, color=WHITE, buff=0)
        arr2_txt = Text("特異値分解", font_size=20, color=WHITE)
        arr2_txt.next_to(arr2, UP, buff=0.1)

        tt = VGroup(*[
            Circle(radius=0.22).set_stroke(GREEN, 2).set_fill(GREEN, 0.3)
            for _ in range(4)
        ]).arrange(RIGHT, buff=0.25)
        for a, b in zip(tt[:-1], tt[1:]):
            tt.add(Line(a.get_right(), b.get_left(), color=WHITE, stroke_width=2))
        tt.move_to(RIGHT * 2.6 + y)
        tt_txt = Text("小さな表現", font_size=20, color=WHITE)
        tt_txt.next_to(tt, DOWN, buff=0.35)

        # メモリ使用量のバー
        mem_axis = Line(RIGHT * 4.6 + DOWN * 0.85, RIGHT * 4.6 + UP * 1.55, color=GRAY)
        mem_lab = Text("メモリ", font_size=20, color=GRAY)
        mem_lab.next_to(mem_axis, DOWN, buff=0.15)

        def bar(h, col):
            b = Rectangle(width=0.45, height=h)
            b.set_stroke(width=0)
            b.set_fill(col, 0.8)
            b.next_to(mem_axis.get_bottom(), RIGHT, buff=0.05)
            b.align_to(mem_axis.get_bottom(), DOWN)
            return b

        mem_bar = bar(0.05, GREEN)
        self.play(Create(mem_axis), FadeIn(mem_lab), FadeIn(mem_bar), run_time=0.5)

        self.play(
            GrowFromEdge(vec, DOWN), Write(vec_lab), FadeIn(vec_txt),
            Transform(mem_bar, bar(2.3, RED)),
            run_time=1.0,
        )
        self.play(GrowArrow(arr1), Write(arr1_txt), run_time=0.5)
        self.play(
            ReplacementTransform(vec.copy(), mat), FadeIn(mat_lab), FadeIn(mat_txt),
            run_time=0.9,
        )
        self.play(GrowArrow(arr2), Write(arr2_txt), run_time=0.5)
        self.play(FadeIn(tt), FadeIn(tt_txt), run_time=0.8)

        peak = DashedLine(
            mem_axis.get_bottom() + UP * 2.3 + LEFT * 0.1,
            mem_axis.get_bottom() + UP * 2.3 + RIGHT * 0.6,
            color=RED,
        )
        peak_txt = Text("ピーク", font_size=18, color=RED)
        peak_txt.next_to(peak, RIGHT, buff=0.08)
        self.play(Create(peak), FadeIn(peak_txt), run_time=0.5)
        self.play(Indicate(vec, color=RED), Indicate(mat, color=RED), run_time=1.0)

        cross = VGroup(
            Cross(vec, stroke_color=RED, stroke_width=6),
            Cross(mat, stroke_color=RED, stroke_width=6),
        )
        self.play(Create(cross), run_time=0.5)

        self.naive_group = VGroup(
            vec, vec_lab, vec_txt, arr1, arr1_txt, mat, mat_lab, mat_txt,
            arr2, arr2_txt, tt, tt_txt, mem_axis, mem_lab, mem_bar, peak, peak_txt, cross,
        )

    # ================================================================
    # 左から変数毎に特異値分解していく様子（概念図）
    # ================================================================
    def sweep_animation(self):
        train, cores, bonds = self.tensor_train(
            core_tex=[r"\psi^{(1)}", r"\psi^{(2)}", r"\psi^{(3)}", None,
                      r"\psi^{(D)}", r"\boldsymbol{e}"],
            bond_tex=[r"N", r"N", r"N", r"N", r"N"],
            leg_tex=[r"n_1", r"n_2", r"n_3", None, r"n_D", r"n"],
            color=ORANGE, spacing=1.9, radius=0.48,
        )
        train.move_to(DOWN * 0.45)
        self.play(FadeIn(train), run_time=0.8)

        note = Text("（つなぎの次元は最初はすべて N）", font_size=20, color=GRAY)
        note.next_to(train, UP, buff=0.3)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.4)

        sweep_y = cores[0].get_center()[1] + 1.05
        sweep = Arrow(
            [train.get_left()[0], sweep_y, 0], [train.get_right()[0], sweep_y, 0],
            color=PURPLE, buff=0, stroke_width=6,
        )
        sweep_txt = Text("左から順に", font_size=24, color=PURPLE)
        sweep_txt.next_to(sweep, UP, buff=0.08)
        self.play(FadeOut(note), GrowArrow(sweep), Write(sweep_txt), run_time=0.8)

        svd_marks = VGroup()
        for c in cores:
            if isinstance(c, MathTex):
                continue
            hl = SurroundingRectangle(c, color=YELLOW, buff=0.08)
            tag = Text("SVD", font_size=18, color=YELLOW, weight=BOLD)
            tag.next_to(hl, UP, buff=0.08)
            self.play(Create(hl), FadeIn(tag), run_time=0.35)
            self.play(c[0].animate.set_fill(GREEN, 0.4).set_stroke(GREEN), FadeOut(hl),
                      run_time=0.35)
            svd_marks.add(tag)
        self.wait(0.6)

        self.sweep_group = VGroup(train, sweep, sweep_txt, svd_marks)
