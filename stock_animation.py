from manim import *

class StockAnimation(Scene):
    def construct(self):

        # ============================================
        # 1. TITLE (Sliding + Smooth Easing)
        # ============================================
        title = Text("Best Time to Buy and Sell Stock II", font_size=50, color=YELLOW)
        title.shift(LEFT * 7)

        self.play(title.animate.shift(RIGHT * 7).set_color(WHITE), run_time=1.5, rate_func=smooth)
        self.play(title.animate.to_edge(UP))
        self.wait(0.4)

        # ============================================
        # 2. TYPEWRITER-STYLE EXAMPLE INPUT/OUTPUT
        # ============================================
        example = Text("Example:\nPrices = [7, 1, 5, 3, 6, 4]\nOutput = 7", font_size=34)

        for char in example:
            self.play(Write(char), run_time=0.015)

        self.wait(0.7)
        self.play(FadeOut(example, shift=UP))

        # ============================================
        # 3. PRICE GRAPH (Smooth)
        # ============================================
        prices = [7, 1, 5, 3, 6, 4]

        points = [
            [i * 1.2 - 3, prices[i] * 0.3 - 1, 0]
            for i in range(len(prices))
        ]

        dots = VGroup(*[Dot(point=p, color=YELLOW).scale(1.2) for p in points])
        lines = VGroup(*[
            Line(dots[i].get_center(), dots[i+1].get_center(), color=BLUE)
            for i in range(len(dots)-1)
        ])
        labels = VGroup(*[
            Text(str(prices[i]), font_size=28).next_to(dots[i], UP)
            for i in range(len(prices))
        ])

        self.play(Create(dots), run_time=1)
        self.play(Create(lines), run_time=1)
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.2))
        self.wait(0.5)

        # ============================================
        # 4. BUY AND SELL LOGIC VISUALS (Enhanced)
        # ============================================
        buys = [1, 3]
        sells = [5, 6]

        buy_indices = [prices.index(x) for x in buys]
        sell_indices = [prices.index(x) for x in sells]

        buy_marks = VGroup(*[
            Circle(color=GREEN).surround(dots[i]).scale(1.3)
            for i in buy_indices
        ])

        sell_marks = VGroup(*[
            Circle(color=RED).surround(dots[i]).scale(1.3)
            for i in sell_indices
        ])

        # Buy pop-in effect
        self.play(LaggedStart(*[
            GrowFromCenter(bm) for bm in buy_marks
        ], lag_ratio=0.4))

        self.wait(0.3)

        # Sell pop-in effect
        self.play(LaggedStart(*[
            GrowFromCenter(sm) for sm in sell_marks
        ], lag_ratio=0.4))

        self.wait(0.4)

        # ============================================
        # 5. BUY → SELL ARROWS (curved smooth arrows)
        # ============================================
        arrow_pairs = [(1, 5), (3, 6)]  # (buy, sell)

        arrows = VGroup()
        for buy, sell in arrow_pairs:
            i = prices.index(buy)
            j = prices.index(sell)

            arrow = CurvedArrow(
                dots[i].get_bottom(),
                dots[j].get_bottom(),
                angle=-1.5,
                color=BLUE
            )
            arrows.add(arrow)

        self.play(LaggedStart(*[
            Create(a) for a in arrows
        ], lag_ratio=0.4))

        self.wait(0.7)

        # ============================================
        # 6. SUMMARY BOX (Clean Ending)
        # ============================================
        summary_box = RoundedRectangle(corner_radius=0.3, width=6, height=1.2, color=WHITE)
        summary_text = Text("Total Profit = 7", font_size=40, color=GREEN)

        summary_group = VGroup(summary_box, summary_text)
        summary_text.move_to(summary_box.get_center())
        summary_group.to_edge(DOWN)

        self.play(FadeIn(summary_box, shift=UP), run_time=0.8)
        self.play(Write(summary_text), run_time=0.8)
        self.wait(2)
