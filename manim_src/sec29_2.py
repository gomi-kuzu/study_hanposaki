from manim import *
import numpy as np


BG = "#012817"


class KoopmanMatrixCompression(Scene):
    def fit(self, mob, margin=0.8):
        if mob.width > config.frame_width - margin:
            mob.scale_to_fit_width(config.frame_width - margin)
        return mob

    def fit_height(self, mob, max_h):
        if mob.height > max_h:
            mob.scale_to_fit_height(max_h)
        return mob

    def construct(self):
        self.camera.background_color = BG

        title = Text("クープマン行列を圧縮するには", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.8)
        self.wait(0.5)

        # ============================================================
        # Part 1: 前回の復習と今回の目標
        # ============================================================
        subtitle = Text("復習：前の動画のポイントと今回の目標", font_size=27, color=BLUE)
        subtitle.next_to(title, DOWN)
        self.play(Write(subtitle), run_time=0.6)
        self.wait(0.3)

        rv1 = VGroup(
            Text("データ行列", color=WHITE, font_size=25),
            MathTex(r"\Psi_X", color=GOLD, font_size=36),
            Text("を（ベクトルに並べ直した上で）テンソル・トレイン形式で圧縮した",
                 color=WHITE, font_size=25),
        ).arrange(RIGHT, buff=0.12)
        self.fit(rv1)
        rv1.shift(UP * 1.9)
        self.play(Write(rv1), run_time=0.9)

        train1, cores1, bonds1, _, _ = self.tensor_train(
            core_tex=[r"\psi^{(1)}", r"\psi^{(2)}", None, r"\psi^{(D)}", r"\psi^{(D+1)}"],
            bond_tex=[r"r_1", r"r_2", r"r_{D-1}", r"r_D"],
            leg_tex=[r"n_1", r"n_2", None, r"n_D", r"n_{D+1}"],
            color=TEAL, spacing=2.2, radius=0.48,
        )
        train1.shift(UP * 0.35)
        self.play(
            LaggedStart(*[GrowFromCenter(c) for c in cores1], lag_ratio=0.15),
            run_time=1.0,
        )
        self.play(
            LaggedStart(*[Create(b) for b in bonds1], lag_ratio=0.15),
            FadeIn(train1[2:]),
            run_time=1.0,
        )
        data_tag = Text("データ番号", font_size=18, color=GRAY)
        data_tag.next_to(train1[4][-1], DOWN, buff=0.1)
        self.play(FadeIn(data_tag), run_time=0.4)
        self.wait(0.6)

        rv2 = Text(
            "今回：これを使って、26話のクープマン行列を圧縮する",
            color=GOLD, font_size=26, weight=BOLD,
        )
        rv2.shift(DOWN * 1.75)
        self.fit(rv2)
        self.play(Write(rv2), run_time=0.8)

        k_eq = MathTex(r"\widehat{K} = \Psi_Y\, \Psi_X^{+}", font_size=46, color=YELLOW)
        k_eq.shift(DOWN * 2.7)
        k_box = SurroundingRectangle(k_eq, color=YELLOW, buff=0.18)
        self.play(Write(k_eq), Create(k_box), run_time=1.0)
        self.wait(0.5)

        rv3 = Text(
            "詳細な式展開は教科書に譲り、各計算が「なぜ必要か」を整理する",
            color=GRAY, font_size=22,
        )
        rv3.to_edge(DOWN, buff=0.25)
        self.fit(rv3)
        self.play(FadeIn(rv3), run_time=0.6)
        self.wait(1.8)

        self.play(
            FadeOut(rv1), FadeOut(train1), FadeOut(data_tag),
            FadeOut(rv2), FadeOut(k_eq), FadeOut(k_box), FadeOut(rv3),
        )
        self.wait(0.3)

        # ============================================================
        # Part 2: 登場人物
        # ============================================================
        subtitle2 = Text("登場人物：2つの行列とその積", font_size=28, color=GOLD)
        subtitle2.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle2), run_time=0.5)
        self.wait(0.3)

        ch1 = VGroup(
            Text("登場人物は、データ行列", color=WHITE, font_size=25),
            MathTex(r"\Psi_Y", color=BLUE_B, font_size=36),
            Text("と、データ行列", color=WHITE, font_size=25),
            MathTex(r"\Psi_X", color=ORANGE, font_size=36),
            Text("の疑似逆行列", color=WHITE, font_size=25),
            MathTex(r"\Psi_X^{+}", color=ORANGE, font_size=36),
        ).arrange(RIGHT, buff=0.12)
        self.fit(ch1)
        ch1.shift(UP * 1.9)
        self.play(Write(ch1), run_time=1.0)

        def mat_rect(w, h, col, tex):
            r = Rectangle(width=w, height=h)
            r.set_stroke(col, 3)
            r.set_fill(col, 0.25)
            lab = MathTex(tex, font_size=36, color=WHITE).move_to(r)
            return VGroup(r, lab)

        K_m = mat_rect(2.0, 2.0, GREEN, r"\widehat{K}")
        eq_sign = MathTex("=", font_size=44, color=WHITE)
        Y_m = mat_rect(1.0, 2.0, BLUE_B, r"\Psi_Y")
        X_m = mat_rect(2.0, 1.0, ORANGE, r"\Psi_X^{+}")
        mats = VGroup(K_m, eq_sign, Y_m, X_m).arrange(RIGHT, buff=0.35)
        X_m.align_to(Y_m, UP)
        mats.move_to(UP * 0.35)

        K_dim = MathTex(r"M \times M", font_size=28, color=GREEN).next_to(K_m, DOWN, buff=0.15)
        Y_dim = MathTex(r"M \times N", font_size=28, color=BLUE_B).next_to(Y_m, DOWN, buff=0.15)
        X_dim = MathTex(r"N \times M", font_size=28, color=ORANGE).next_to(X_m, DOWN, buff=0.15)

        self.play(FadeIn(Y_m), FadeIn(Y_dim), run_time=0.6)
        self.play(FadeIn(X_m), FadeIn(X_dim), run_time=0.6)
        self.play(Write(eq_sign), FadeIn(K_m), FadeIn(K_dim), run_time=0.7)

        dim_note = VGroup(
            MathTex(r"M = L^D", color=WHITE, font_size=30),
            Text("：辞書関数の数（巨大）", color=WHITE, font_size=20),
            MathTex(r"N", color=WHITE, font_size=30),
            Text("：データ数", color=WHITE, font_size=20),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        dim_note[1].next_to(dim_note[0], RIGHT, buff=0.1)
        dim_note[3].next_to(dim_note[2], RIGHT, buff=0.1)
        dim_note[2:].next_to(dim_note[0], DOWN, buff=0.2, aligned_edge=LEFT)
        dim_note.next_to(mats, RIGHT, buff=0.6)
        self.play(FadeIn(dim_note), run_time=0.6)
        self.wait(0.4)

        ch_eq = MathTex(
            r"\widehat{K}_{i,j} = \sum_{n=1}^{N} [\Psi_Y]_{i,n}\, [\Psi_X^{+}]_{n,j}",
            font_size=38, color=YELLOW,
        )
        ch_eq.shift(DOWN * 1.85)
        self.play(Write(ch_eq), run_time=1.0)
        self.play(
            Indicate(Y_dim[0][2], color=YELLOW), Indicate(X_dim[0][0], color=YELLOW),
            run_time=1.0,
        )

        ch2 = Text(
            "行列積で、データ番号 n について和をとって消している",
            color=WHITE, font_size=24,
        )
        ch2.shift(DOWN * 2.75)
        self.fit(ch2)
        self.play(Write(ch2), run_time=0.8)
        self.wait(1.6)

        ch3 = VGroup(
            Text("どれも", color=RED, font_size=24, weight=BOLD),
            MathTex(r"M = L^D", color=RED, font_size=34),
            Text("を含む巨大な行列 → テンソル・トレイン形式で扱いたい",
                 color=RED, font_size=24, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        ch3.move_to(ch2)
        self.fit(ch3)
        self.play(FadeOut(ch2), Write(ch3), run_time=0.9)
        self.wait(1.8)

        self.play(
            FadeOut(ch1), FadeOut(mats), FadeOut(K_dim), FadeOut(Y_dim), FadeOut(X_dim),
            FadeOut(dim_note), FadeOut(ch_eq), FadeOut(ch3),
        )
        self.wait(0.3)

        # ============================================================
        # Part 3: 何が必要かを整理する
        # ============================================================
        subtitle3 = Text("何が必要かを整理する", font_size=28, color=TEAL)
        subtitle3.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle3), run_time=0.5)
        self.wait(0.3)

        nd1 = VGroup(
            # Text("仮に", color=WHITE, font_size=25),
            # MathTex(r"\Psi_Y", color=BLUE_B, font_size=36),
            # Text("と", color=WHITE, font_size=25),
            # MathTex(r"\Psi_X^{+}", color=ORANGE, font_size=36),
            Text("データ行列のテンソル・トレイン形式を得ることができるならあとは…",
                 color=WHITE, font_size=25),
        ).arrange(RIGHT, buff=0.12)
        self.fit(nd1)
        nd1.shift(UP * 1.8)
        self.play(Write(nd1), run_time=1.0)

        def item(tag_txt, tag_col, left, right):
            tag = Text(tag_txt, font_size=28, color=tag_col, weight=BOLD)
            arr = MathTex(r"\Rightarrow", color=GRAY, font_size=34)
            return VGroup(tag, left, arr, right).arrange(RIGHT, buff=0.22)

        it1 = item(
            "・", WHITE,
            Text("テンソル・トレイン形式どうしの積が必要", color=WHITE, font_size=24),
            Text("教科書「テンソル・トレイン形式の積」", color=TEAL, font_size=24),
        )
        it2 = item(
            "・", WHITE,
            VGroup(
                MathTex(r"\Psi_Y", color=BLUE_B, font_size=34),
                Text("の TT 形式", color=WHITE, font_size=24),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Text("辞書関数の入力を", color=WHITE, font_size=24),
                MathTex(r"\{\boldsymbol{x}_n\} \to \{\boldsymbol{y}_n\}", color=GREEN,
                        font_size=32),
                Text("に変えるだけ", color=WHITE, font_size=24),
            ).arrange(RIGHT, buff=0.1),
        )
        it3 = item(
            "・", WHITE,
            VGroup(
                MathTex(r"\Psi_X^{+}", color=ORANGE, font_size=34),
                Text("の TT 形式", color=WHITE, font_size=24),
            ).arrange(RIGHT, buff=0.1),
            Text("疑似逆行列をどう作る？", color=ORANGE, font_size=25, weight=BOLD),
        )
        items = VGroup(it1, it2, it3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        self.fit(items, margin=1.6)
        items.move_to(DOWN * 0.15)

        mk1 = MathTex(r"\checkmark", color=GREEN, font_size=40).next_to(it1, RIGHT, buff=0.25)
        mk2 = MathTex(r"\checkmark", color=GREEN, font_size=40).next_to(it2, RIGHT, buff=0.25)

        self.play(Write(it1), run_time=1.0)
        self.play(FadeIn(mk1), run_time=0.4)
        self.wait(0.6)
        self.play(Write(it2), run_time=1.1)
        self.play(FadeIn(mk2), run_time=0.4)
        self.wait(0.6)
        self.play(Write(it3), run_time=1.0)
        self.play(Indicate(it3[3], color=RED), run_time=0.9)
        self.wait(0.4)

        nd2 = VGroup(
            Text("大きな課題：", color=GOLD, font_size=26, weight=BOLD),
            MathTex(r"\Psi_X^{+}", color=GOLD, font_size=38),
            Text("のテンソル・トレイン形式を得ること", color=GOLD, font_size=26, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        self.fit(nd2)
        nd2.shift(DOWN * 2.5)
        self.play(Write(nd2), run_time=0.9)
        self.wait(2.0)

        self.play(FadeOut(nd1), FadeOut(items), FadeOut(mk1), FadeOut(mk2), FadeOut(nd2))
        self.wait(0.3)

        # # ============================================================
        # # Part 4: 部品① テンソル・トレイン形式の積
        # # ============================================================
        # subtitle4 = Text("部品①：テンソル・トレイン形式の積", font_size=28, color=TEAL)
        # subtitle4.next_to(title, DOWN)
        # self.play(Transform(subtitle, subtitle4), run_time=0.5)
        # self.wait(0.3)

        # pr1 = VGroup(
        #     Text("教科書にならい", color=WHITE, font_size=24),
        #     MathTex(r"\boldsymbol{\psi}_Y \to \boldsymbol{q},\quad "
        #             r"\boldsymbol{\psi}_X^{+} \to \boldsymbol{p}^{\top}",
        #             color=WHITE, font_size=34),
        #     Text("と書くと", color=WHITE, font_size=24),
        # ).arrange(RIGHT, buff=0.15)
        # self.fit(pr1)
        # pr1.shift(UP * 1.95)
        # self.play(Write(pr1), run_time=0.9)

        # eq_q = MathTex(
        #     r"\boldsymbol{q} = \sum_{r'_1=1}^{R'_1}\cdots\sum_{r'_D=1}^{R'_D}"
        #     r"\boldsymbol{q}^{(1)}_{1,:,r'_1}\otimes\cdots\otimes"
        #     r"\boldsymbol{q}^{(D+1)}_{r'_D,:,1}",
        #     font_size=36, color=BLUE_B,
        # )
        # eq_q.shift(UP * 0.85)
        # eq_p = MathTex(
        #     r"\boldsymbol{p}^{\top} = \sum_{r_1=1}^{R_1}\cdots\sum_{r_D=1}^{R_D}"
        #     r"\big(\boldsymbol{p}^{(1)}_{1,:,r_1}\big)^{\top}\otimes\cdots\otimes"
        #     r"\big(\boldsymbol{p}^{(D+1)}_{r_D,:,1}\big)^{\top}",
        #     font_size=36, color=ORANGE,
        # )
        # eq_p.shift(DOWN * 0.45)
        # self.play(Write(eq_q), run_time=1.2)
        # self.play(Write(eq_p), run_time=1.2)
        # self.wait(0.5)

        # prop = VGroup(
        #     Text("クロネッカー積の性質", color=WHITE, font_size=22),
        #     MathTex(
        #         r"(\boldsymbol{a}\otimes\boldsymbol{b})"
        #         r"(\boldsymbol{c}^{\top}\otimes\boldsymbol{d}^{\top})"
        #         r"= (\boldsymbol{a}\boldsymbol{c}^{\top})\otimes(\boldsymbol{b}\boldsymbol{d}^{\top})",
        #         color=YELLOW, font_size=34,
        #     ),
        # ).arrange(RIGHT, buff=0.3)
        # self.fit(prop)
        # prop.shift(DOWN * 1.75)
        # self.play(Write(prop), run_time=1.0)
        # pr2 = Text(
        #     "を使うと、因子ごとに掛け算できる（28.1 節の式 (28.9) のあたり）",
        #     color=WHITE, font_size=23,
        # )
        # pr2.shift(DOWN * 2.55)
        # self.fit(pr2)
        # self.play(Write(pr2), run_time=0.8)
        # self.wait(1.8)

        # self.play(FadeOut(pr1), FadeOut(eq_q), FadeOut(eq_p), FadeOut(prop), FadeOut(pr2))

        # pr3 = Text("因子ごとに掛け算すると（教科書の式 (29.25)）", color=WHITE, font_size=24)
        # pr3.shift(UP * 1.95)
        # self.fit(pr3)
        # self.play(Write(pr3), run_time=0.7)

        # eq_s = MathTex(
        #     r"\boldsymbol{q}\,\boldsymbol{p}^{\top} = "
        #     r"\sum_{r'_1}\cdots\sum_{r'_D}\sum_{r_1}\cdots\sum_{r_D}"
        #     r"&\Big[\boldsymbol{q}^{(1)}_{1,:,r'_1}"
        #     r"\big(\boldsymbol{p}^{(1)}_{1,:,r_1}\big)^{\top}\Big]\otimes\cdots \\"
        #     r"&\cdots\otimes\Big[\boldsymbol{q}^{(D+1)}_{r'_D,:,1}"
        #     r"\big(\boldsymbol{p}^{(D+1)}_{r_D,:,1}\big)^{\top}\Big]",
        #     font_size=34, color=YELLOW,
        # )
        # self.fit(eq_s)
        # eq_s.next_to(pr3, DOWN, buff=0.35)
        # self.play(Write(eq_s), run_time=1.8)
        # self.wait(0.5)

        # pn1 = Text(
        #     "・各 [ ] の中は「列ベクトル × 行ベクトル」＝ 小さな行列",
        #     color=WHITE, font_size=23,
        # )
        # pn2 = VGroup(
        #     Text("・つなぎの添字は組", color=WHITE, font_size=23),
        #     MathTex(r"(r'_d, r_d)", color=TEAL, font_size=32),
        #     Text("→ まとめて", color=WHITE, font_size=23),
        #     MathTex(r"\tilde{r}_d = 1, \dots, \tilde{R}_d = R'_d \times R_d", color=TEAL,
        #             font_size=32),
        # ).arrange(RIGHT, buff=0.1)
        # pn3 = Text(
        #     "・和の数（＝記憶すべき要素数）がかなり増える → メモリ使用量に注意",
        #     color=RED, font_size=23,
        # )
        # pnotes = VGroup(pn1, pn2, pn3).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        # self.fit(pnotes)
        # pnotes.shift(DOWN * 1.0)
        # for row in pnotes:
        #     self.play(Write(row), run_time=0.8)
        #     self.wait(0.2)
        # self.wait(1.2)

        # self.play(FadeOut(pnotes))
        # pn4 = Text(
        #     "最後に、データ番号の添字について（対角成分の）和をとれば行列積になる",
        #     color=WHITE, font_size=24,
        # )
        # pn4.shift(DOWN * 0.7)
        # self.fit(pn4)
        # pn4_eq = MathTex(
        #     r"s^{(D+1)}_{\tilde{r}_D, 1} = \sum_{n=1}^{N} s^{(D+1)}_{\tilde{r}_D, n, n, 1}",
        #     font_size=40, color=GOLD,
        # )
        # pn4_eq.shift(DOWN * 1.75)
        # pn4_tag = Text("(29.30)", color=GRAY, font_size=20).next_to(pn4_eq, RIGHT, buff=0.4)
        # self.play(Write(pn4), run_time=0.9)
        # self.play(Write(pn4_eq), FadeIn(pn4_tag), run_time=1.0)
        # pn5 = Text(
        #     "→ データ番号が消え、クープマン行列（の形）が得られる",
        #     color=GREEN, font_size=24, weight=BOLD,
        # )
        # pn5.shift(DOWN * 2.75)
        # self.fit(pn5)
        # self.play(Write(pn5), run_time=0.8)
        # self.wait(2.0)

        # self.play(
        #     FadeOut(pr3), FadeOut(eq_s), FadeOut(pn4), FadeOut(pn4_eq),
        #     FadeOut(pn4_tag), FadeOut(pn5),
        # )
        # self.wait(0.3)

        # ============================================================
        # Part 5: 部品② 疑似逆行列のアイデア（18話の復習）
        # ============================================================
        subtitle5 = Text("疑似逆行列をどう作る？", font_size=28, color=ORANGE)
        subtitle5.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle5), run_time=0.5)
        self.wait(0.3)

        pi_row = VGroup(
            Text("（特異値分解）", color=WHITE, font_size=22),
            MathTex(r"X = U\Sigma_R V^{\top}", color=WHITE, font_size=40),
            MathTex(r"\Longrightarrow", color=GRAY, font_size=36),
            Text("（疑似逆行列）", color=WHITE, font_size=22),
            MathTex(r"X^{+} = V\Sigma_R^{-1}U^{\top}", color=WHITE, font_size=40),
        ).arrange(RIGHT, buff=0.2)
        self.fit(pi_row)
        pi_row.shift(UP * 1.8)
        pi_tag = Text("(18話で出てきた)", color=GRAY, font_size=20).next_to(pi_row, DOWN, buff=0.1)
        pi_tag.align_to(pi_row, RIGHT)
        self.play(Write(pi_row), FadeIn(pi_tag), run_time=1.3)
        self.wait(0.5)

        pi1 = Text("2つを見比べてみると…", color=WHITE, font_size=24)
        pi1.shift(UP * 0.75)
        self.play(Write(pi1), run_time=0.6)

        la = MathTex("X", "=", "U", r"\Sigma_R", r"V^{\top}", font_size=54, color=WHITE)
        la.shift(DOWN * 0.3)
        self.play(Write(la), run_time=0.8)
        self.wait(0.3)
        sig_hl = SurroundingRectangle(la[3], color=RED, buff=0.08)
        self.play(Create(sig_hl), run_time=0.4)

        lb = MathTex(r"(X^{+})^{\top}", "=", "U", r"(\Sigma_R^{-1})^{\top}", r"V^{\top}",
                     font_size=54, color=WHITE)
        lb.move_to(la)
        lb[0].set_color(GOLD)
        lb[3].set_color(RED)
        swap_txt = VGroup(
            MathTex(r"\Sigma_R", color=RED, font_size=34),
            Text("を", color=RED, font_size=22),
            MathTex(r"(\Sigma_R^{-1})^{\top}", color=RED, font_size=34),
            Text("にすり替える", color=RED, font_size=22),
        ).arrange(RIGHT, buff=0.1)
        swap_txt.next_to(lb, DOWN, buff=0.35)
        self.play(
            ReplacementTransform(la, lb),
            FadeOut(sig_hl), FadeIn(swap_txt),
            run_time=1.2,
        )
        self.wait(0.5)

        chk = MathTex(
            r"\because\ (V\Sigma_R^{-1}U^{\top})^{\top} = U(\Sigma_R^{-1})^{\top}V^{\top}",
            color=GRAY, font_size=32,
        )
        chk.next_to(lb, RIGHT, buff=0.6)
        if chk.get_right()[0] > config.frame_width / 2 - 0.3:
            chk.next_to(swap_txt, DOWN, buff=0.2)
        self.play(FadeIn(chk), run_time=0.6)
        self.wait(1.0)

        lc = MathTex(r"(X^{+})^{\top}", "=", "U", r"\Sigma_R^{-1}", r"V^{\top}",
                     font_size=54, color=WHITE)
        lc.move_to(lb)
        lc[0].set_color(GOLD)
        lc[3].set_color(RED)
        pi2 = VGroup(
            Text("・", color=WHITE, font_size=24),
            MathTex(r"\Sigma_R", color=TEAL, font_size=34),
            Text("やその逆行列は対角行列 → 転置しても変わらない → 必要なのは逆行列化だけ",
                 color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.08)
        self.fit(pi2)
        pi2.shift(DOWN * 2.05)
        self.play(
            ReplacementTransform(lb, lc),
            FadeOut(swap_txt), FadeOut(chk),
            run_time=1.0,
        )
        self.play(Write(pi2), run_time=1.0)
        self.wait(0.6)

        pi3 = VGroup(
            Text("・最後に全体を転置すれば", color=WHITE, font_size=24),
            MathTex(r"X^{+} = V\Sigma_R^{-1}U^{\top}", color=GOLD, font_size=36),
            Text("が得られる", color=WHITE, font_size=24),
        ).arrange(RIGHT, buff=0.12)
        self.fit(pi3)
        pi3.next_to(pi2, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(Write(pi3), run_time=0.9)
        self.wait(0.4)

        pi4 = Text(
            "これをテンソル・トレイン形式の中で行えばよい",
            color=GOLD, font_size=25, weight=BOLD,
        )
        pi4.move_to(pi1)
        self.play(FadeOut(pi1), Write(pi4), run_time=0.8)
        self.wait(2.0)

        self.play(
            FadeOut(pi_row), FadeOut(pi_tag), FadeOut(pi4), FadeOut(lc),
            FadeOut(pi2), FadeOut(pi3),
        )
        self.wait(0.3)

        # ============================================================
        # Part 6: テンソル・トレイン形式のどこに Σ があるか
        # ============================================================
        subtitle6 = Text("テンソル・トレイン形式のどこに Σ がある？", font_size=28, color=YELLOW)
        subtitle6.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle6), run_time=0.5)
        self.wait(0.3)

        sg1 = Text(
            "左から順に特異値分解すると、特異値の行列は右へ右へと押し出されていく",
            color=WHITE, font_size=24,
        )
        self.fit(sg1)
        sg1.shift(UP * 1.95)
        self.play(Write(sg1), run_time=0.9)

        y6 = 0.45
        r6 = 0.42
        leg_tex6 = [r"n_1", r"n_2", r"n_3", None, r"n_D", r"n_{D+1}"]
        train6, cores6, bonds6, legs6, leglabs6 = self.tensor_train(
            core_tex=[r"\psi^{(1)}", r"\psi^{(2)}", r"\psi^{(3)}", None,
                      r"\psi^{(D)}", r"\psi^{(D+1)}"],
            bond_tex=None,
            leg_tex=leg_tex6,
            color=ORANGE, spacing=2.15, radius=r6,
        )
        xs6 = self.last_xs
        train6.shift(UP * y6)
        self.play(FadeIn(train6), run_time=0.8)

        mids = [np.array([(xs6[i] + xs6[i + 1]) / 2, y6, 0]) for i in range(len(xs6) - 1)]
        sig = self.sigma_node(r"\Sigma", YELLOW).move_to(mids[0])
        for i in range(len(mids)):
            c = cores6[i]
            is_core = not isinstance(c, MathTex)
            if is_core:
                hl = SurroundingRectangle(c, color=YELLOW, buff=0.06)
                tag = Text("SVD", font_size=16, color=YELLOW, weight=BOLD)
                tag.next_to(hl, UP, buff=0.05)
                self.play(Create(hl), FadeIn(tag), run_time=0.3)
                anims = [
                    c[0].animate.set_fill(GREEN, 0.4).set_stroke(GREEN),
                    FadeOut(hl), FadeOut(tag),
                ]
            else:
                anims = []
            if i == 0:
                anims.append(GrowFromCenter(sig))
            else:
                anims.append(sig.animate.move_to(mids[i]))
            self.play(*anims, run_time=0.45)
        sig_lab = MathTex(r"\Sigma^{(D)}_{X,R_D}", font_size=30, color=YELLOW)
        sig_lab.next_to(sig, UP, buff=0.12)
        self.play(Write(sig_lab), run_time=0.6)
        self.wait(0.5)

        u_part = VGroup(*cores6[:5], legs6[:4], leglabs6[:4])
        v_part = VGroup(cores6[5], legs6[4], leglabs6[4])
        br_u = Brace(u_part, DOWN, buff=0.1, color=WHITE)
        br_v = Brace(v_part, DOWN, buff=0.1, color=WHITE)
        br_u_lab = VGroup(
            MathTex(r"U", color=WHITE, font_size=34),
            Text("に相当（まとめると列が正規直交）", color=WHITE, font_size=21),
        ).arrange(RIGHT, buff=0.1).next_to(br_u, DOWN, buff=0.1)
        br_v_lab = VGroup(
            MathTex(r"V^{\top}", color=WHITE, font_size=34),
            Text("に相当", color=WHITE, font_size=21),
        ).arrange(RIGHT, buff=0.1).next_to(br_v, DOWN, buff=0.1)
        self.play(GrowFromCenter(br_u), FadeIn(br_u_lab), run_time=0.7)
        self.play(GrowFromCenter(br_v), FadeIn(br_v_lab), run_time=0.7)

        e6 = MathTex(r"\Psi_X", r"\simeq", r"U", r"\,\Sigma^{(D)}_{X,R_D}\,", r"V^{\top}",
                     font_size=42, color=WHITE)
        e6[3].set_color(YELLOW)
        e6.shift(DOWN * 2.35)
        e6_tag = Text("（教科書の式 (29.17) の最後のSVD）", color=GRAY, font_size=20)
        e6_tag.next_to(e6, RIGHT, buff=0.3)
        self.play(Write(e6), FadeIn(e6_tag), run_time=1.0)
        sg2 = VGroup(
            Text("左から順に SVD したからこそ、全体がこの", color=GOLD, font_size=22,
                 weight=BOLD),
            MathTex(r"U\Sigma V^{\top}", color=GOLD, font_size=32),
            Text("の形になっている", color=GOLD, font_size=22, weight=BOLD),
        ).arrange(RIGHT, buff=0.1)
        self.fit(sg2)
        sg2.shift(DOWN * 3.15)
        self.play(Write(sg2), run_time=0.9)
        self.wait(1.8)

        # Σ を逆行列にすり替える
        sg3 = Text(
            "この Σ を逆行列（対角成分の逆数）にすり替える",
            color=RED, font_size=25, weight=BOLD,
        )
        self.fit(sg3)
        sg3.move_to(sg1)
        sig_inv = self.sigma_node(r"\Sigma^{-1}", RED).move_to(sig)
        sig_lab_inv = MathTex(r"\big(\Sigma^{(D)}_{X,R_D}\big)^{-1}", font_size=30, color=RED)
        sig_lab_inv.next_to(sig_inv, UP, buff=0.12)
        e6b = MathTex(r"(\Psi_X^{+})^{\top}", r"\simeq", r"U",
                      r"\,\big(\Sigma^{(D)}_{X,R_D}\big)^{-1}\,", r"V^{\top}",
                      font_size=42, color=WHITE)
        e6b[0].set_color(GOLD)
        e6b[3].set_color(RED)
        e6b.move_to(e6)
        self.play(FadeOut(sg1), Write(sg3), FadeOut(sg2), FadeOut(e6_tag), run_time=0.8)
        self.play(
            Transform(sig, sig_inv), Transform(sig_lab, sig_lab_inv),
            ReplacementTransform(e6, e6b),
            run_time=1.2,
        )
        self.wait(2.0)

        # ============================================================
        # Part 7: テンソル・トレイン形式の転置
        # ============================================================
        subtitle7 = Text("最後に転置：テンソル・トレイン形式の転置", font_size=28, color=PURPLE_B)
        subtitle7.next_to(title, DOWN)
        self.play(
            Transform(subtitle, subtitle7),
            FadeOut(sg3), FadeOut(br_u), FadeOut(br_u_lab), FadeOut(br_v), FadeOut(br_v_lab),
            FadeOut(e6b),
            run_time=0.7,
        )
        self.wait(0.3)

        tr1 = Text("転置は、形式的な要素（各コア）をそれぞれ転置するだけ",
                   color=WHITE, font_size=24)
        self.fit(tr1)
        tr1.shift(UP * 1.95)
        self.play(Write(tr1), run_time=0.8)

        legs_up, labs_up = self.tt_legs(xs6, y6, leg_tex6, r6, UP)
        self.play(
            Transform(legs6, legs_up), Transform(leglabs6, labs_up),
            sig_lab.animate.next_to(sig, DOWN, buff=0.12),
            run_time=1.3,
        )
        self.wait(0.5)

        tr_eq = VGroup(
            MathTex(
                r"(\boldsymbol{a}\otimes\boldsymbol{b}\otimes\cdots)^{\top}"
                r"= \boldsymbol{a}^{\top}\otimes\boldsymbol{b}^{\top}\otimes\cdots",
                color=YELLOW, font_size=38,
            ),
            Text("（順番はそのまま）", color=YELLOW, font_size=22),
        ).arrange(RIGHT, buff=0.2)
        self.fit(tr_eq)
        tr_eq.shift(DOWN * 0.95)
        tr_cf = MathTex(r"\text{cf. }\ (AB)^{\top} = B^{\top}A^{\top}", color=GRAY, font_size=30)
        tr_cf.next_to(tr_eq, DOWN, buff=0.2)
        self.play(Write(tr_eq), run_time=1.0)
        self.play(FadeIn(tr_cf), run_time=0.5)
        self.wait(0.6)

        tr2 = VGroup(
            MathTex(r"U", color=WHITE, font_size=34),
            Text("に相当する部分も", color=WHITE, font_size=23),
            MathTex(r"V^{\top}", color=WHITE, font_size=34),
            Text("に相当する部分も、その場でコアごとに転置できる", color=WHITE, font_size=23),
        ).arrange(RIGHT, buff=0.1)
        self.fit(tr2)
        tr2.shift(DOWN * 2.3)
        self.play(Write(tr2), run_time=0.9)
        tr3 = Text(
            "→ 巨大な行列を作って、全体を転置する必要はない",
            color=GREEN, font_size=25, weight=BOLD,
        )
        self.fit(tr3)
        tr3.next_to(tr2, DOWN, buff=0.3)
        self.play(Write(tr3), run_time=0.8)
        self.wait(1.0)

        tr4 = VGroup(
            Text("これで", color=GOLD, font_size=26, weight=BOLD),
            MathTex(r"\boldsymbol{\psi}_X^{+}", color=GOLD, font_size=38),
            Text("のテンソル・トレイン形式が得られた", color=GOLD, font_size=26, weight=BOLD),
        ).arrange(RIGHT, buff=0.12)
        self.fit(tr4)
        tr4.move_to(tr3)
        self.play(FadeOut(tr3), Write(tr4), run_time=0.9)
        self.wait(2.0)

        self.play(
            FadeOut(train6), FadeOut(sig), FadeOut(sig_lab),
            FadeOut(tr1), FadeOut(tr_eq), FadeOut(tr_cf), FadeOut(tr2), FadeOut(tr4),
        )
        self.wait(0.3)

        # ============================================================
        # Part 8: 教科書の計算過程を眺め直す
        # ============================================================
        subtitle8 = Text("もう一度、教科書の計算過程を眺めてみる", font_size=28, color=GREEN)
        subtitle8.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle8), run_time=0.5)
        self.wait(0.3)

        self.flow_chart()
        self.wait(0.3)

        # ============================================================
        # Part 9: テンソルネットワーク図
        # ============================================================
        subtitle9 = Text("最後に出てきたテンソルネットワーク図の概要", font_size=28, color=TEAL)
        subtitle9.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle9), run_time=0.5)
        self.wait(0.3)

        credit = Text(
            "参考：kaityo256「テンソルのグラフ表現」(Qiita) / "
            "T.-D. Bradley \"Matrices as Tensor Network Diagrams\" (math3ma)",
            color=GRAY, font_size=15,
        )
        self.fit(credit)
        credit.to_edge(DOWN, buff=0.2)
        self.play(FadeIn(credit), run_time=0.5)

        self.network_basics()
        self.network_contraction()
        self.network_koopman()

        self.play(FadeOut(credit))
        self.wait(0.3)

        # ============================================================
        # Part 10: まとめ
        # ============================================================
        subtitle10 = Text("まとめ", font_size=34, color=TEAL)
        subtitle10.next_to(title, DOWN)
        self.play(Transform(subtitle, subtitle10), run_time=0.6)
        self.wait(0.3)

        summary = VGroup(
            Text("• クープマン行列の圧縮には、2つの TT 形式と、その積が必要",
                 color=WHITE, font_size=25),
            Text("• 時間発展後のデータ行列は、入力を変えるだけで前の動画と同じ手順で作れる",
                 color=WHITE, font_size=25),
            Text("• 疑似逆行列は、Σ を逆行列にすり替えて転置すれば得られる",
                 color=GOLD, font_size=25, weight=BOLD),
            Text("• 左から順に SVD した TT 形式では、Σ はデータ番号のコアの手前に集まる",
                 color=WHITE, font_size=25),
            Text("• TT 形式の転置はコアごとの転置だけ → 巨大な行列は作らなくてよい",
                 color=WHITE, font_size=25),
            Text("• TT 形式の積では、つなぎの添字の数が掛け算で増える → メモリに注意",
                 color=WHITE, font_size=25),
            Text("• テンソルネットワーク図：丸 = テンソル、足 = 添字、つなぐ = 和",
                 color=TEAL, font_size=25, weight=BOLD),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        self.fit(summary)
        summary.shift(DOWN * 0.35)

        for row in summary:
            self.play(Write(row), run_time=0.55)
            self.wait(0.15)
        self.wait(2.0)

        self.play(FadeOut(VGroup(title, subtitle, summary)), run_time=1.0)
        self.wait(0.5)

    # ================================================================
    # テンソル・トレインの図（コア・結合・足）
    # ================================================================
    def tt_legs(self, xs, y, leg_tex, radius, direction, length=0.55, font_size=26,
                color=WHITE, lab_color=GOLD):
        legs = VGroup()
        labels = VGroup()
        for x, tex in zip(xs, leg_tex):
            if tex is None:
                continue
            start = np.array([x, y, 0]) + direction * radius
            leg = Line(start, start + direction * length, color=color, stroke_width=3)
            lab = MathTex(tex, font_size=font_size, color=lab_color)
            lab.next_to(leg, direction, buff=0.1)
            legs.add(leg)
            labels.add(lab)
        return legs, labels

    def tensor_train(self, core_tex, bond_tex, leg_tex, color, spacing=2.2, radius=0.45,
                     leg_dir=DOWN):
        n = len(core_tex)
        xs = [(i - (n - 1) / 2) * spacing for i in range(n)]
        self.last_xs = xs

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
                if lab.width > 1.7 * radius:
                    lab.scale_to_fit_width(1.7 * radius)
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
            if bond_tex is not None and bond_tex[i] is not None:
                lab = MathTex(bond_tex[i], font_size=30, color=TEAL)
                lab.next_to(line, -leg_dir, buff=0.12)
                bond_labels.add(lab)

        legs, leg_labels = self.tt_legs(xs, 0, leg_tex, radius, leg_dir)

        train = VGroup(core_group, bond_group, bond_labels, legs, leg_labels)
        return train, cores, bonds, legs, leg_labels

    def sigma_node(self, tex, color):
        d = Square(side_length=0.44).rotate(PI / 4)
        d.set_stroke(color, 3)
        d.set_fill(BG, 1.0)
        lab = MathTex(tex, font_size=24, color=color).move_to(d)
        if lab.width > 0.42:
            lab.scale_to_fit_width(0.42)
        return VGroup(d, lab)

    # ================================================================
    # 教科書の計算過程のフローチャート
    # ================================================================
    def flow_chart(self):
        def box(top, sub, col, w=2.7, h=1.0):
            rect = RoundedRectangle(width=w, height=h, corner_radius=0.12)
            rect.set_stroke(col, 2.5)
            rect.set_fill(col, 0.15)
            if isinstance(sub, str):
                sub = Text(sub, font_size=16, color=GRAY)
            txt = VGroup(top, sub).arrange(DOWN, buff=0.1)
            if txt.width > w - 0.2:
                txt.scale_to_fit_width(w - 0.2)
            txt.move_to(rect)
            return VGroup(rect, txt)

        def tx(s, size=20, col=WHITE):
            return Text(s, font_size=size, color=col)

        def mt(s, size=30, col=WHITE):
            return MathTex(s, font_size=size, color=col)

        bx = [-3.0, 0.3, 3.6]
        rx = 5.75
        lx = -5.75
        ys = [1.35, 0.0, -1.35]

        # 行1：疑似逆行列
        a1 = box(VGroup(mt(r"\boldsymbol{\psi}_X"), tx("を TT 形式に")).arrange(RIGHT, buff=0.08),
                 "左から順に SVD (29.17)", ORANGE)
        a2 = box(VGroup(mt(r"\Sigma^{(D)}_{X,R_D}"), tx("を逆行列に")).arrange(RIGHT, buff=0.08),
                 "対角成分の逆数 (29.28)", ORANGE)
        a3 = box(tx("各コアを転置"), "形式的な要素の転置", ORANGE)
        row_a = VGroup(a1, a2, a3)
        for b, x in zip(row_a, bx):
            b.move_to([x, ys[0], 0])
        res_a = mt(r"\boldsymbol{\psi}_X^{+}", 36, ORANGE).move_to([rx, ys[0], 0])
        lab_a = VGroup(tx("疑似逆行列", 20, ORANGE)).move_to([lx, ys[0], 0])

        # 行2：Ψ_Y
        b1 = box(VGroup(mt(r"\boldsymbol{\psi}_Y"), tx("を TT 形式に")).arrange(RIGHT, buff=0.08),
                 VGroup(tx("入力を", 16, GRAY), mt(r"\boldsymbol{y}_n", 24, GRAY),
                        tx("に変えるだけ", 16, GRAY)).arrange(RIGHT, buff=0.06),
                 BLUE_B)
        b1.move_to([bx[0], ys[1], 0])
        res_b = mt(r"\boldsymbol{\psi}_Y", 36, BLUE_B).move_to([rx, ys[1], 0])
        lab_b = VGroup(tx("データ行列", 20, BLUE_B)).move_to([lx, ys[1], 0])
        b_note = tx("（前の動画と同じ手順）", 18, GRAY).move_to([(bx[1] + bx[2]) / 2, ys[1] + 0.25, 0])

        # 行3：積
        c1 = box(tx("TT 形式の積"), "(29.25)〜(29.27)", GREEN)
        c2 = box(tx("データ番号で和"), "(29.30)", GREEN)
        c3 = box(tx("最後のコアを吸収"), "(29.31)", GREEN)
        row_c = VGroup(c1, c2, c3)
        for b, x in zip(row_c, bx):
            b.move_to([x, ys[2], 0])
        res_c = mt(r"\widehat{K}", 38, GREEN).move_to([rx, ys[2], 0])
        lab_c = mt(r"\boldsymbol{\psi}_Y\cdot\boldsymbol{\psi}_X^{+}", 28, GREEN).move_to([lx, ys[2], 0])

        def arrows(row, res):
            g = VGroup()
            for p, q in zip(row[:-1], row[1:]):
                g.add(Arrow(p.get_right(), q.get_left(), buff=0.05, color=WHITE,
                            stroke_width=3, max_tip_length_to_length_ratio=0.35))
            g.add(Arrow(row[-1].get_right(), res.get_left(), buff=0.1, color=WHITE,
                        stroke_width=3, max_tip_length_to_length_ratio=0.35))
            return g

        arr_a = arrows(row_a, res_a)
        arr_c = arrows(row_c, res_c)
        arr_b = Arrow(b1.get_right(), res_b.get_left(), buff=0.1, color=WHITE, stroke_width=3,
                      max_tip_length_to_length_ratio=0.05)

        grp_a = VGroup(lab_a, row_a, arr_a, res_a)
        grp_b = VGroup(lab_b, b1, arr_b, b_note, res_b)
        grp_c = VGroup(lab_c, row_c, arr_c, res_c)

        self.play(FadeIn(lab_a), run_time=0.3)
        for b, a in zip(row_a, arr_a):
            self.play(FadeIn(b), GrowArrow(a), run_time=0.5)
        self.play(Write(res_a), run_time=0.4)
        self.play(FadeIn(lab_b), FadeIn(b1), run_time=0.5)
        self.play(GrowArrow(arr_b), FadeIn(b_note), Write(res_b), run_time=0.6)
        self.play(FadeIn(lab_c), run_time=0.3)
        for b, a in zip(row_c, arr_c):
            self.play(FadeIn(b), GrowArrow(a), run_time=0.5)
        self.play(Write(res_c), run_time=0.4)
        self.wait(0.6)

        whys = [
            (grp_a, "Σ はデータ番号のコアの手前に集まっている → 逆数にして転置するだけ"),
            (grp_b, "辞書関数の入力を変えるだけで、前の動画の手順がそのまま使える"),
            (VGroup(c1, c2), "行列積 = データ番号をそろえて掛けて和 → 積の後にデータ番号で和"),
            (c3, "和をとった最後のコアは小さいので、手前に吸収して要素数を減らす"),
        ]
        why_txt = None
        hl = None
        for target, s in whys:
            new_txt = Text(s, color=YELLOW, font_size=24)
            self.fit(new_txt)
            new_txt.move_to(DOWN * 2.45)
            new_hl = SurroundingRectangle(target, color=YELLOW, buff=0.08)
            if why_txt is None:
                self.play(Create(new_hl), Write(new_txt), run_time=0.8)
            else:
                self.play(
                    ReplacementTransform(hl, new_hl), FadeOut(why_txt), Write(new_txt),
                    run_time=0.8,
                )
            why_txt, hl = new_txt, new_hl
            self.wait(1.6)

        fin = Text(
            "各計算が「どの部品を作るためのものか」を意識して、教科書を読み直してみよう",
            color=GOLD, font_size=23, weight=BOLD,
        )
        self.fit(fin)
        fin.move_to(DOWN * 3.15)
        self.play(FadeOut(hl), Write(fin), run_time=0.9)
        self.wait(2.0)

        self.play(FadeOut(grp_a), FadeOut(grp_b), FadeOut(grp_c), FadeOut(why_txt), FadeOut(fin))

    # ================================================================
    # テンソルネットワーク図：部品
    # ================================================================
    def tn_node(self, pos, col, r=0.17, hollow=False):
        c = Circle(radius=r).move_to(pos)
        c.set_stroke(col, 3)
        c.set_fill(BG if hollow else col, 1.0)
        return c

    def tn_leg(self, node, direction, length=0.5, col=WHITE):
        start = node.get_center() + direction * node.width / 2
        return Line(start, start + direction * length, color=col, stroke_width=3)

    def tn_idx(self, tex, leg, direction, size=24):
        return MathTex(tex, font_size=size, color=GOLD).next_to(leg, direction, buff=0.08)

    # ================================================================
    # テンソルネットワーク図：基本（ノードと足）
    # ================================================================
    def network_basics(self):
        nb1 = Text("テンソルを「丸（ノード）」、添字を「足（線）」で表す",
                   color=WHITE, font_size=25)
        self.fit(nb1)
        nb1.shift(UP * 1.95)
        self.play(Write(nb1), run_time=0.8)

        col = TEAL
        y = 0.35
        xs = [-4.8, -1.6, 1.6, 4.8]
        items = VGroup()

        # スカラー
        n0 = self.tn_node([xs[0], y, 0], col)
        nm0 = MathTex(r"a", font_size=34, color=WHITE).next_to(n0, UP, buff=0.25)
        items.add(VGroup(n0, nm0))

        # ベクトル
        n1 = self.tn_node([xs[1], y, 0], col)
        l1 = self.tn_leg(n1, DOWN)
        i1 = self.tn_idx("i", l1, DOWN)
        nm1 = MathTex(r"v_i", font_size=34, color=WHITE).next_to(n1, UP, buff=0.25)
        items.add(VGroup(n1, l1, i1, nm1))

        # 行列
        n2 = self.tn_node([xs[2], y, 0], col)
        l2a = self.tn_leg(n2, LEFT)
        l2b = self.tn_leg(n2, RIGHT)
        i2a = self.tn_idx("i", l2a, LEFT)
        i2b = self.tn_idx("j", l2b, RIGHT)
        nm2 = MathTex(r"A_{ij}", font_size=34, color=WHITE).next_to(n2, UP, buff=0.25)
        items.add(VGroup(n2, l2a, l2b, i2a, i2b, nm2))

        # 3階テンソル
        n3 = self.tn_node([xs[3], y, 0], col)
        l3a = self.tn_leg(n3, LEFT)
        l3b = self.tn_leg(n3, RIGHT)
        l3c = self.tn_leg(n3, DOWN)
        i3a = self.tn_idx("i", l3a, LEFT)
        i3b = self.tn_idx("k", l3b, RIGHT)
        i3c = self.tn_idx("j", l3c, DOWN)
        nm3 = MathTex(r"T_{ijk}", font_size=34, color=WHITE).next_to(n3, UP, buff=0.25)
        items.add(VGroup(n3, l3a, l3b, l3c, i3a, i3b, i3c, nm3))

        caps = VGroup()
        for x, s in zip(xs, ["スカラー（足 0 本）", "ベクトル（足 1 本）",
                             "行列（足 2 本）", "3 階テンソル（足 3 本）"]):
            caps.add(Text(s, font_size=20, color=WHITE).move_to([x, -0.95, 0]))

        for it, cp in zip(items, caps):
            self.play(FadeIn(it), FadeIn(cp), run_time=0.6)
        self.wait(0.4)

        nb2 = Text("足の数 = 添字の数（テンソルの階数）", color=GOLD, font_size=25, weight=BOLD)
        nb2.shift(DOWN * 2.0)
        self.play(Write(nb2), run_time=0.8)
        self.wait(1.6)

        self.play(FadeOut(nb1), FadeOut(items), FadeOut(caps), FadeOut(nb2))

    # ================================================================
    # テンソルネットワーク図：縮約
    # ================================================================
    def network_contraction(self):
        nc1 = Text("足をつなぐ = その添字について和をとる（縮約）", color=WHITE, font_size=25)
        self.fit(nc1)
        nc1.shift(UP * 1.95)
        self.play(Write(nc1), run_time=0.8)

        col = TEAL
        y = 0.55
        xs = [-5.4, -2.7, 0.0, 2.7, 5.4]

        def nm(tex, node, direction=UP):
            return MathTex(tex, font_size=28, color=WHITE).next_to(node, direction, buff=0.12)

        def link(a, b, tex=None):
            ln = Line(a.get_right(), b.get_left(), color=WHITE, stroke_width=3)
            g = VGroup(ln)
            if tex is not None:
                g.add(MathTex(tex, font_size=22, color=GOLD).next_to(ln, DOWN, buff=0.06))
            return g

        def open_legs(a, b, tex):
            # つなぐ前：それぞれのノードから同じ添字の足が 1 本ずつ出ている状態
            la = self.tn_leg(a, DOWN, 0.3)
            lb = self.tn_leg(b, DOWN, 0.3)
            return VGroup(la, lb, self.tn_idx(tex, la, DOWN, 22),
                          self.tn_idx(tex, lb, DOWN, 22))

        # 各図を (つなぐ前から残る部分, つなぐ前の足, つないだ後の線) に分ける
        diagrams = VGroup()
        pres = []
        posts = []

        # 内積
        u = self.tn_node([xs[0] - 0.5, y, 0], col)
        v = self.tn_node([xs[0] + 0.5, y, 0], col)
        base = VGroup(u, v, nm("u", u), nm("v", v))
        pres.append(open_legs(u, v, "i"))
        posts.append(link(u, v, "i"))
        diagrams.add(base)

        # 行列×ベクトル
        A = self.tn_node([xs[1] - 0.3, y, 0], col)
        v2 = self.tn_node([xs[1] + 0.6, y, 0], col)
        lA = self.tn_leg(A, LEFT, 0.4)
        base = VGroup(A, v2, lA, self.tn_idx("i", lA, LEFT, 22), nm("A", A), nm("v", v2))
        pres.append(open_legs(A, v2, "j"))
        posts.append(link(A, v2, "j"))
        diagrams.add(base)

        # 行列積
        A3 = self.tn_node([xs[2] - 0.45, y, 0], col)
        B3 = self.tn_node([xs[2] + 0.45, y, 0], col)
        lA3 = self.tn_leg(A3, LEFT, 0.35)
        lB3 = self.tn_leg(B3, RIGHT, 0.35)
        base = VGroup(A3, B3, lA3, lB3, self.tn_idx("i", lA3, LEFT, 22),
                      self.tn_idx("j", lB3, RIGHT, 22), nm("A", A3), nm("B", B3))
        pres.append(open_legs(A3, B3, "k"))
        posts.append(link(A3, B3, "k"))
        diagrams.add(base)

        # トレース
        A4 = self.tn_node([xs[3], y, 0], col)
        lA4a = self.tn_leg(A4, LEFT, 0.35)
        lA4b = self.tn_leg(A4, RIGHT, 0.35)
        base = VGroup(A4, lA4a, lA4b, nm("A", A4, DOWN))
        pres.append(VGroup(self.tn_idx("i", lA4a, LEFT, 22), self.tn_idx("i", lA4b, RIGHT, 22)))
        loop = ArcBetweenPoints(lA4b.get_end(), lA4a.get_end(), angle=PI, color=WHITE,
                                stroke_width=3)
        idx4 = MathTex("i", font_size=22, color=GOLD).next_to(loop, UP, buff=0.06)
        posts.append(VGroup(loop, idx4))
        diagrams.add(base)

        # 外積（つながない）
        u5 = self.tn_node([xs[4] - 0.4, y, 0], col)
        v5 = self.tn_node([xs[4] + 0.4, y, 0], col)
        lu5 = self.tn_leg(u5, DOWN, 0.3)
        lv5 = self.tn_leg(v5, DOWN, 0.3)
        base = VGroup(u5, v5, lu5, lv5, self.tn_idx("i", lu5, DOWN, 22),
                      self.tn_idx("j", lv5, DOWN, 22), nm("u", u5), nm("v", v5))
        pres.append(None)
        posts.append(None)
        diagrams.add(base)

        eqs = VGroup(
            MathTex(r"\sum_i u_i v_i", font_size=30),
            MathTex(r"\sum_j A_{ij} v_j", font_size=30),
            MathTex(r"\sum_k A_{ik} B_{kj}", font_size=30),
            MathTex(r"\sum_i A_{ii}", font_size=30),
            MathTex(r"u_i v_j", font_size=30),
        )
        caps = VGroup(*[
            Text(s, font_size=19, color=WHITE)
            for s in ["内積", "行列×ベクトル", "行列積", "トレース", "外積（つながない）"]
        ])
        for x, e, c in zip(xs, eqs, caps):
            e.set_color(YELLOW).move_to([x, -0.65, 0])
            c.move_to([x, -1.45, 0])

        hint = Text("まず各テンソルの足を描き、同じ添字の足どうしをつなぐ",
                    color=GRAY, font_size=21)
        self.fit(hint)
        hint.shift(DOWN * 2.25)
        self.play(FadeIn(hint), run_time=0.5)

        for k, (d, e, c) in enumerate(zip(diagrams, eqs, caps)):
            pre, post = pres[k], posts[k]
            if pre is None:
                self.play(FadeIn(d), FadeIn(c), Write(e), run_time=0.8)
            else:
                self.play(FadeIn(d), FadeIn(pre), FadeIn(c), run_time=0.6)
                self.wait(0.4)
                self.play(ReplacementTransform(pre, post), Write(e), run_time=0.9)
                d.add(post)
            self.wait(0.3)

        self.play(FadeOut(hint), run_time=0.3)
        nc2 = Text("つながっていない足 = 結果に残る添字", color=GOLD, font_size=24, weight=BOLD)
        nc2.shift(DOWN * 2.25)
        self.play(Write(nc2), run_time=0.7)
        self.wait(0.6)
        nc3 = VGroup(
            Text("つながずに並べると外積（クロネッカー積）→ 教科書の", color=TEAL, font_size=22),
            MathTex(r"\boldsymbol{q}\,\boldsymbol{p}^{\top}", color=TEAL, font_size=32),
            Text("の形", color=TEAL, font_size=22),
        ).arrange(RIGHT, buff=0.1)
        self.fit(nc3)
        nc3.next_to(nc2, DOWN, buff=0.25)
        self.play(Indicate(diagrams[4], color=TEAL), Write(nc3), run_time=1.0)
        self.wait(1.6)

        self.play(FadeOut(nc1), FadeOut(diagrams), FadeOut(eqs), FadeOut(caps),
                  FadeOut(nc2), FadeOut(nc3))

    # ================================================================
    # テンソルネットワーク図：クープマン行列の計算（図 29.2 のイメージ）
    # ================================================================
    def dot_chain(self, xs, y, color, leg_dir, leg_tex, bond_tex, bond_side,
                  dotted_bond=1, r=0.15, leg_len=0.42):
        nodes = VGroup()
        for i, x in enumerate(xs):
            nodes.add(self.tn_node([x, y, 0], color, r=r, hollow=(i == len(xs) - 1)))
        bonds = VGroup()
        bond_labels = VGroup()
        for i in range(len(xs) - 1):
            a = nodes[i].get_right()
            b = nodes[i + 1].get_left()
            if i == dotted_bond:
                ln = DashedLine(a, b, color=color, dash_length=0.08, stroke_width=3)
            else:
                ln = Line(a, b, color=color, stroke_width=3)
            bonds.add(ln)
            if bond_tex[i] is not None:
                lab = MathTex(bond_tex[i], font_size=22, color=TEAL)
                lab.next_to(ln, bond_side, buff=0.08)
                bond_labels.add(lab)
        legs, labels = self.tt_legs(xs, y, leg_tex, r, leg_dir, length=leg_len, font_size=22)
        return nodes, bonds, bond_labels, legs, labels

    def network_koopman(self):
        nk1 = Text("テンソル・トレイン形式は、足 3 本のノード（＝コア）を一列につないだ形",
                   color=WHITE, font_size=24)
        self.fit(nk1)
        nk1.shift(UP * 2.0)
        self.play(Write(nk1), run_time=0.8)

        xs = [-2.6, -1.3, 0.9, 2.2]
        yt, yb = 0.85, -0.85
        top_leg_tex = [r"n_1", r"n_2", r"n_D", r"n_{D+1}"]
        bot_leg_tex = [r"m_1", r"m_2", r"m_D", r"m_{D+1}"]

        # ψ_X（足は下向き）
        t_nodes, t_bonds, t_blabs, t_legs, t_labs = self.dot_chain(
            xs, yt, ORANGE, DOWN, top_leg_tex, [r"r_1", None, r"r_D"], UP,
        )
        t_name = MathTex(r"\boldsymbol{\psi}_X", font_size=36, color=ORANGE)
        t_name.move_to([-4.3, yt, 0])
        self.play(FadeIn(t_nodes), Create(t_bonds), FadeIn(t_blabs), FadeIn(t_name),
                  run_time=0.8)
        self.play(Create(t_legs), FadeIn(t_labs), run_time=0.6)
        hollow_note = Text("白丸：データ番号の添字をもつコア", color=GRAY, font_size=18)
        hollow_note.next_to(t_nodes[-1], RIGHT, buff=0.5)
        self.play(FadeIn(hollow_note), run_time=0.5)
        self.wait(0.8)

        # 転置 = 足の向きを反転
        nk2 = Text("転置 = 足の向きを上下反転（Σ は逆数にしておく）", color=PURPLE_B,
                   font_size=24, weight=BOLD)
        self.fit(nk2)
        nk2.shift(DOWN * 2.3)
        self.play(Write(nk2), run_time=0.8)
        t_legs_up, t_labs_up = self.tt_legs(xs, yt, top_leg_tex, 0.15, UP, length=0.42,
                                            font_size=22)
        t_blabs_dn = VGroup(*[b.copy().next_to(t_bonds[i], DOWN, buff=0.08)
                              for b, i in zip(t_blabs, [0, 2])])
        t_name_inv = MathTex(r"\boldsymbol{\psi}_X^{+}", font_size=36, color=ORANGE)
        t_name_inv.move_to(t_name)
        self.play(
            Transform(t_legs, t_legs_up), Transform(t_labs, t_labs_up),
            Transform(t_blabs, t_blabs_dn), Transform(t_name, t_name_inv),
            FadeOut(hollow_note),
            run_time=1.2,
        )
        self.wait(0.6)

        # ψ_Y（足は下向き）
        b_nodes, b_bonds, b_blabs, b_legs, b_labs = self.dot_chain(
            xs, yb, BLUE_B, DOWN, bot_leg_tex, [r"r'_1", None, r"r'_D"], UP,
        )
        b_name = MathTex(r"\boldsymbol{\psi}_Y", font_size=36, color=BLUE_B)
        b_name.move_to([-4.3, yb, 0])
        self.play(
            FadeIn(b_nodes), Create(b_bonds), FadeIn(b_blabs), FadeIn(b_name),
            Create(b_legs), FadeIn(b_labs),
            run_time=0.9,
        )
        nk3 = Text("クープマン行列の計算（教科書 図 29.2 [3] のイメージ）",
                   color=WHITE, font_size=24)
        self.fit(nk3)
        nk3.move_to(nk2)
        self.play(FadeOut(nk2), Write(nk3), run_time=0.8)
        self.wait(0.6)

        # コアごとの掛け算
        pair_boxes = VGroup(*[
            DashedVMobject(
                SurroundingRectangle(VGroup(t_nodes[i], b_nodes[i]), color=GREEN, buff=0.12),
                num_dashes=24,
            )
            for i in range(3)
        ])
        nk4 = Text("① 上下のコアごとに掛け算（式 (29.25)〜(29.27)）", color=GREEN, font_size=23)
        self.fit(nk4)
        nk4.move_to(nk3)
        self.play(FadeOut(nk3), Create(pair_boxes), Write(nk4), run_time=1.0)
        self.wait(1.0)

        # データ番号の足をつないで和
        loop = ArcBetweenPoints(
            t_nodes[-1].get_right(), b_nodes[-1].get_right(), angle=-PI,
            color=WHITE, stroke_width=3,
        )
        loop_lab = VGroup(
            Text("データ番号で和", color=GOLD, font_size=18),
            MathTex(r"(n_{D+1} = m_{D+1})", color=GOLD, font_size=22),
        ).arrange(DOWN, buff=0.06).next_to(loop, RIGHT, buff=0.15)
        nk5 = Text("② データ番号の足どうしをつなぐ = データ番号で和（式 (29.30)）",
                   color=GOLD, font_size=23)
        self.fit(nk5)
        nk5.move_to(nk4)
        self.play(
            FadeOut(t_legs[-1]), FadeOut(t_labs[-1]), FadeOut(b_legs[-1]), FadeOut(b_labs[-1]),
            Create(loop), FadeIn(loop_lab), FadeOut(nk4), Write(nk5),
            run_time=1.1,
        )
        self.wait(1.2)

        # 上下を合体
        m_nodes, m_bonds, m_blabs, m_legs_dn, m_labs_dn = self.dot_chain(
            xs, 0.0, GREEN, DOWN, bot_leg_tex[:3] + [None],
            [r"\tilde{r}_1", None, r"\tilde{r}_D"], UP,
        )
        m_legs_up, m_labs_up = self.tt_legs(xs, 0.0, top_leg_tex[:3] + [None], 0.15, UP,
                                            length=0.42, font_size=22)
        m_nodes[-1].set_fill(GREEN, 1.0)
        nk6 = VGroup(
            Text("上下を合体：つなぎの添字は", color=GREEN, font_size=23),
            MathTex(r"\tilde{r}_d = (r'_d, r_d)", color=GREEN, font_size=32),
        ).arrange(RIGHT, buff=0.1)
        self.fit(nk6)
        nk6.move_to(nk5)

        self.play(
            *[ReplacementTransform(VGroup(t_nodes[i], b_nodes[i]), m_nodes[i]) for i in range(4)],
            ReplacementTransform(VGroup(t_bonds, b_bonds), m_bonds),
            ReplacementTransform(VGroup(t_blabs, b_blabs), m_blabs),
            ReplacementTransform(VGroup(*t_legs[:3]), m_legs_up),
            ReplacementTransform(VGroup(*t_labs[:3]), m_labs_up),
            ReplacementTransform(VGroup(*b_legs[:3]), m_legs_dn),
            ReplacementTransform(VGroup(*b_labs[:3]), m_labs_dn),
            FadeOut(pair_boxes), FadeOut(loop), FadeOut(loop_lab),
            FadeOut(t_name), FadeOut(b_name),
            FadeOut(nk5), Write(nk6),
            run_time=1.4,
        )
        # ReplacementTransform で変形済みの元の部品を取り除く
        self.remove(t_nodes, b_nodes, t_bonds, b_bonds, t_blabs, b_blabs,
                    t_legs, t_labs, b_legs, b_labs)
        self.wait(1.0)

        # 最後のコアを手前に吸収
        nk7 = Text("③ 足のない最後のコアを、手前のコアに吸収（式 (29.31)）",
                   color=TEAL, font_size=23)
        self.fit(nk7)
        nk7.move_to(nk6)
        self.play(Indicate(m_nodes[-1], color=YELLOW), FadeOut(nk6), Write(nk7), run_time=0.9)
        self.play(
            m_nodes[-1].animate.move_to(m_nodes[2]).set_opacity(0),
            FadeOut(m_bonds[2]), FadeOut(m_blabs[1]),
            run_time=0.9,
        )
        self.play(Indicate(m_nodes[2], color=YELLOW), run_time=0.7)

        k_name = MathTex(r"\widehat{K}", font_size=40, color=GREEN).move_to([-4.3, 0, 0])
        nk8 = Text(
            "各コアが上下に足を 1 本ずつもつ（行列）→ クープマン行列のテンソル・トレイン形式",
            color=GOLD, font_size=23, weight=BOLD,
        )
        self.fit(nk8)
        nk8.move_to(nk7)
        self.play(Write(k_name), FadeOut(nk7), Write(nk8), run_time=1.0)
        self.wait(2.2)

        # ------------------------------------------------------------
        # 行列なのに足が 2 本より多い？ → 足を束ねると行列（2 階）
        # ------------------------------------------------------------
        cx = sum(xs[:3]) / 3
        top_end, bot_end = 0.57, -0.57
        y_bundle, y_thick = 1.1, 1.55

        nk9 = VGroup(
            Text("行列なのに足が多い？ → 上の足を束ねると列の添字", color=WHITE, font_size=23),
            MathTex(r"j", color=GOLD, font_size=32),
            Text("、下の足を束ねると行の添字", color=WHITE, font_size=23),
            MathTex(r"i", color=GOLD, font_size=32),
        ).arrange(RIGHT, buff=0.1)
        self.fit(nk9)
        nk9.move_to(nk8)

        conv_up = VGroup(*[
            Line([x, top_end, 0], [cx, y_bundle, 0], color=WHITE, stroke_width=3)
            for x in xs[:3]
        ])
        conv_dn = VGroup(*[
            Line([x, bot_end, 0], [cx, -y_bundle, 0], color=WHITE, stroke_width=3)
            for x in xs[:3]
        ])
        thick_up = Line([cx, y_bundle, 0], [cx, y_thick, 0], color=WHITE, stroke_width=8)
        thick_dn = Line([cx, -y_bundle, 0], [cx, -y_thick, 0], color=WHITE, stroke_width=8)
        lab_j = MathTex(r"j = (n_1, n_2, \dots, n_D)", font_size=24, color=GOLD)
        lab_j.next_to(thick_up, RIGHT, buff=0.12)
        lab_i = MathTex(r"i = (m_1, m_2, \dots, m_D)", font_size=24, color=GOLD)
        lab_i.next_to(thick_dn, RIGHT, buff=0.12)

        self.play(FadeOut(nk8), Write(nk9), run_time=0.9)
        self.play(
            Create(conv_up), Create(thick_up), ReplacementTransform(m_labs_up, lab_j),
            run_time=1.0,
        )
        self.play(
            Create(conv_dn), Create(thick_dn), ReplacementTransform(m_labs_dn, lab_i),
            run_time=1.0,
        )
        self.wait(1.2)

        # 鎖全体を 1 つのノードにまとめる = 足 2 本の行列
        chain = VGroup(*m_nodes[:3], m_bonds[0], m_bonds[1], m_blabs[0],
                       m_legs_up, m_legs_dn, conv_up, conv_dn)
        chain_copy = chain.copy()
        big_node = self.tn_node([cx, 0, 0], GREEN, r=0.3)
        big = VGroup(
            big_node,
            Line([cx, 0.3, 0], [cx, y_bundle, 0], color=WHITE, stroke_width=3),
            Line([cx, -0.3, 0], [cx, -y_bundle, 0], color=WHITE, stroke_width=3),
        )
        nk10 = VGroup(
            Text("束ねて見れば、足 2 本 = 行列（2 階テンソル）", color=GREEN, font_size=24,
                 weight=BOLD),
            MathTex(r"\widehat{K}_{i,j}", color=GREEN, font_size=34),
        ).arrange(RIGHT, buff=0.15)
        self.fit(nk10)
        nk10.move_to(nk9)
        self.play(
            ReplacementTransform(chain, big),
            k_name.animate.next_to(big_node, LEFT, buff=0.25),
            FadeOut(nk9), Write(nk10),
            run_time=1.4,
        )
        # 変形済みの元の部品を取り除く
        self.remove(*m_nodes, m_bonds, m_blabs, m_legs_up, m_legs_dn, conv_up, conv_dn)
        self.wait(1.2)

        # 具体例：D = 2, L = 3
        ex = VGroup(
            VGroup(
                Text("例：", color=WHITE, font_size=22),
                MathTex(r"D = 2,\ L = 3", color=WHITE, font_size=32),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex(r"\widehat{K}_{i,\,j}", color=GREEN, font_size=34),
                MathTex(r":\ 9 \times 9", color=WHITE, font_size=32),
                Text("（足 2 本）", color=WHITE, font_size=20),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex(r"\Updownarrow", color=GRAY, font_size=34),
                Text("中身は同じ 81 個の数", color=GRAY, font_size=20),
            ).arrange(RIGHT, buff=0.15),
            VGroup(
                MathTex(r"\widehat{K}_{(m_1,m_2),\,(n_1,n_2)}", color=GREEN, font_size=34),
                MathTex(r":\ 3\times3\times3\times3", color=WHITE, font_size=32),
                Text("（足 4 本）", color=WHITE, font_size=20),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, buff=0.28)
        if ex.width > 4.8:
            ex.scale_to_fit_width(4.8)
        ex.move_to([4.35, 0, 0])
        for row in ex:
            self.play(FadeIn(row), run_time=0.6)
        self.wait(1.0)

        nk11 = Text(
            "階数は「添字をどう区切って見るか」で決まる（束ねる・ばらす = reshape）",
            color=GOLD, font_size=23, weight=BOLD,
        )
        self.fit(nk11)
        nk11.move_to(nk10)
        self.play(FadeOut(nk10), Write(nk11), run_time=0.9)
        self.wait(1.8)

        # ばらして小さなコアで扱う
        nk12 = VGroup(
            Text("保存・計算はばらして小さなコアで（各足の次元は", color=GREEN, font_size=23),
            MathTex(r"L", color=GREEN, font_size=32),
            Text("だけ）", color=GREEN, font_size=23),
        ).arrange(RIGHT, buff=0.1)
        self.fit(nk12)
        nk12.move_to(nk11)
        k_back = k_name.copy().move_to([-4.3, 0, 0])
        self.play(
            ReplacementTransform(big, chain_copy),
            Transform(k_name, k_back),
            FadeOut(nk11), Write(nk12),
            run_time=1.4,
        )
        self.wait(2.0)

        self.play(
            FadeOut(nk1), FadeOut(nk12), FadeOut(k_name), FadeOut(ex),
            FadeOut(chain_copy), FadeOut(thick_up), FadeOut(thick_dn),
            FadeOut(lab_j), FadeOut(lab_i),
        )
