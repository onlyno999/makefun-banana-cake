import os

os.makedirs("/output", exist_ok=True)

entry = """ONE-POUND BANANA CAKE — 1 lb ripe bananas (about 4, skins nearly black), 1/2 lb soft butter, 1/2 lb light brown sugar, 1/2 lb self-raising flour, 2 eggs, 1 tsp baking powder, 1 tsp vanilla, pinch salt. Serves 8, 60 min.
MIX: 1) Heat oven 180C, butter a 2 lb loaf tin. 2) Mash bananas to a rough pulp. 3) Beat butter and sugar pale, 3 min. 4) Beat in eggs and vanilla, then bananas. 5) Fold in flour, baking powder and salt — stop the second it disappears. 6) Tin in, bake 50–55 min until a skewer comes out clean. Cool 10 min in the tin.
VARIATIONS: 1) Chocolate: swap 2 oz flour for cocoa, add dark chocolate chips. 2) Nutty: fold in 3 oz chopped walnuts and a pinch of cinnamon.
TIPS: 1) Black-skinned bananas are the whole trick — yellow ones make a dry cake. 2) Never overmix after the flour goes in, or it turns tough. 3) It keeps 4 days wrapped, and tastes better on day two."""

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
