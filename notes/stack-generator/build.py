# -*- coding: utf-8 -*-
"""Builds pretext/assets/stack/draw-the-line-all.xml (20 contexts) from the
two-context prototype's skeleton plus contexts.py.

Usage:  python build.py <skeleton.xml> <out.xml> [seeds.json]
The skeleton is the working two-context draw-the-line.xml.
"""
import re, sys, json
from contexts import C
from labels import L

skel_path, out_path = sys.argv[1], sys.argv[2]
seeds = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else []
s = open(skel_path, encoding="utf8").read()
s = re.sub(r"\s*<deployedseed>\d+</deployedseed>", "", s)

NCTX = len(C)
def wrap(t):
    out = []; cur = ""
    for x in t.split():
        if cur and len(cur) + 1 + len(x) > 14:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x).strip()
    out.append(cur)
    return "<br>".join(out)
for c in C:
    c["act_pos"], c["act_neg"], c["action"] = L[c["key"]]
    c["act_pos_cap"] = c["act_pos"][0].upper() + c["act_pos"][1:]
    c["act_neg_cap"] = c["act_neg"][0].upper() + c["act_neg"][1:]
    c["gl_pos"] = wrap(c["act_pos"]).replace("'", "\\'")
    c["gl_neg"] = wrap(c["act_neg"]).replace("'", "\\'")

def tok(t):
    for a, b in (("<<N>>", "{#N#}"), ("<<PR>>", "{#pr#}"), ("<<A0>>", "{#a0#}"),
                 ("<<B0>>", "{#b0#}"), ("<<A1>>", "{#a1#}"), ("<<B1>>", "{#b1#}")):
        t = t.replace(a, b)
    def money(m):
        v, usd = m.group(1), float(m.group(2))
        kes = usd * 130 / 1000
        usd_s = ("%g" % usd)
        return ('[[if test="%s*%s<1000"]]${#%s*%s#}[[else]]${#fmt1(%s*%s/1000)#} thousand[[/if]]'
                ' (KES {#fmt1(%s*%s)#} thousand)' % (usd_s, v, usd_s, v, usd_s, v, ("%g" % kes), v))
    t = re.sub(r"@@(FP|FN):([\d.]+)@@", money, t)
    return t

def frag(field, fn=lambda c, x: x):
    out = []
    for i, c in enumerate(C, 1):
        v = fn(c, c[field])
        out.append('[[if test="ctx=%d"]]%s[[/if]]' % (i, tok(v)))
    return "".join(out)

def frag_fn(fn):
    out = []
    for i, c in enumerate(C, 1):
        out.append('[[if test="ctx=%d"]]%s[[/if]]' % (i, tok(fn(c))))
    return "".join(out)

# ---------------------------------------------------------------- Maxima
def lst(k):
    return "[" + ", ".join(str(c[k]) for c in C) + "]"

s = s.replace("ctx: rand(2)+1;", "ctx: rand(%d)+1;" % NCTX)
s = s.replace("/* ---------- Which context? 1 = cancer screening, 2 = spam filter ---------- */",
              "/* ---------- Which context? 1 to %d, see notes/stack-generator/contexts.py ---------- */" % NCTX)
a = s.index("smin_l:"); b = s.index("smin: smin_l[ctx];")
s = s[:a] + ("smin_l: %s;\nsmax_l: %s;\nmu0_l:  %s;\nsd0_l:  %s;\npmin_l: %s;\npmax_l: %s;\ndec_l:  %s;\n\n"
             % tuple(lst(k) for k in ("smin", "smax", "mu0", "sd0", "pmin", "pmax", "dec"))) + s[b:]
for nm, ex in (("a0", "mu0-sd0"), ("b0", "mu0+sd0"), ("a1", "mu1-sd1"), ("b1", "mu1+sd1")):
    s = s.replace("%s: fmtc(%s);" % (nm, ex), "%s: if smax>=20 then round(%s) else fmtc(%s);" % (nm, ex, ex))
s = s.replace("smin: smin_l[ctx];", "dec: dec_l[ctx];\nsmin: smin_l[ctx];")
s = s.replace("clampr(x) := float(max(smin, min(smax, round(10*x)/10)));",
              "clampr(x) := float(max(smin, min(smax, round(10^dec*x)/10^dec)));")
s = s.replace("fmtc(x) := if ctx=1 then float(round(10*x)/10) else round(x);",
              "fmtc(x) := if dec=0 then round(x) else float(round(10^dec*x)/10^dec);")
s = s.replace("pr: round(n_pos/10);", "pr: if n_pos<30 then float(round(n_pos)/10) else round(n_pos/10);")
assert "dec_l" in s and "10^dec" in s

# ---------------------------------------------------------------- question text
def setup_block(c):
    rng = ("For the %s, the %s is usually below <<B0>>. "
           "For the %s, it's usually above <<A1>>. "
           '[[if test="a1<b0"]]The two groups overlap, so a %s in the middle could belong to either.'
           '[[else]]This time those usual ranges do not meet, so the groups are fairly easy to tell apart. '
           'But "usually" leaves a few in each group out in the tails, so a %s near the line could still belong to either.[[/if]]') % (c["neg_g"], c["sw"], c["pos_g"], c["sw"], c["sw"])
    return "\n%s\n<p>%s\n%s</p>\n<p>You choose the line.\n%s</p>\n" % (c["setup"], c["base"], rng, c["action"])

a = s.index("<text><![CDATA[") + len("<text><![CDATA[")
b = s.index("<p>Each bar shows how many")
s = s[:a] + frag_fn(setup_block) + "\n\n" + s[b:]
s = re.sub(r'<p>Each bar shows how many \[\[if test="ctx=1"\]\]people\[\[else\]\]emails\[\[/if\]\]\s*had a score in that range\.',
           lambda m: "<p>Each bar shows how many " + frag("items") + " had a " + frag("sw") + " in that range.", s)
s = re.sub(r'<p style="text-align:center;">\[\[if test="ctx=1"\]\]Biomarker level \(made-up units\)\[\[else\]\]Spam score\[\[/if\]\]</p>',
           lambda m: '<p style="text-align:center;">' + frag("axis") + "</p>", s)
assert "Each bar shows how many [[if" in s and 'ctx=20' in s

s = s.replace("'called negative'", "'" + frag("gl_neg") + "'")
s = s.replace("'called positive'", "'" + frag("gl_pos") + "'")
s = s.replace("ymax * 0.95, '[[", "ymax * 0.97, '[[")
s = s.replace("anchorX: 'right', fontSize: 14,", "anchorX: 'right', anchorY: 'top', fontSize: 13,")
s = s.replace("anchorX: 'left', fontSize: 14, fixed: true, highlight: false\n});\nboard.create('text', [function() { return g.X() + pad * 0.45",
              "anchorX: 'left', anchorY: 'top', fontSize: 13, fixed: true, highlight: false\n});\nboard.create('text', [function() { return g.X() + pad * 0.45")
# ---------------------------------------------------------------- feedback
def costs(c):
    out = c["fp_cost"] + "\n" + c["fn_cost"]
    if "@@" in out:
        out += "\n<p>The money figures are invented teaching values, so you can argue with them.</p>"
    if c["balanced"]:
        out += "\n<p>%s</p>" % c["balanced"].replace("\n", " ")
    return out

def loop_block(c):
    if not c["loop"]:
        return ""
    return "<h4>How the line could improve</h4>\n<p>%s</p>" % c["loop"]

FB = r'''<p>You put the line at {#fmt1(thr)#}.
With that line, {#flagged#} @@items@@ get the answer: <em>@@act_pos@@</em>.
{#N-flagged#} get the answer: <em>@@act_neg@@</em>.
Here's the picture again, now with the real groups showing.</p>

[[jsxgraph width="100%" height="360px"]]
var smin = {#smin#}, smax = {#smax#}, bw = {#bw#}, nb = {#nb#};
var cn = {#cn#}, cp = {#cp#};
var thr = {#thr_plot#}, tMiss = {#t_miss#}, tAlarm = {#t_alarm#};
var tot = [];
for (var k = 0; k < nb; k++) { tot.push(cn[k] + cp[k]); }
var ymax = Math.max.apply(null, tot) * 1.15;
var pad = (smax - smin) * 0.05;
var board = JXG.JSXGraph.initBoard(divid, {
    boundingbox: [smin - pad, ymax, smax + pad, -ymax * 0.25],
    axis: true,
    showCopyright: false,
    showNavigation: false,
    pan: {enabled: false},
    zoom: {enabled: false}
});
board.defaultAxes.y.defaultTicks.setAttribute({generateLabelText: function(tick, zero, value) {
    return value < -1e-9 ? '' : String(Math.round(value));
}});
function bar(x0, x1, y0, y1, col) {
    board.create('polygon', [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], {
        fillColor: col, fillOpacity: 0.9,
        borders: {strokeColor: '#ffffff', strokeWidth: 1, fixed: true, highlight: false},
        vertices: {visible: false, fixed: true},
        fixed: true, highlight: false, hasInnerPoints: false
    });
}
for (var k = 0; k < nb; k++) {
    var x0 = smin + k * bw, x1 = x0 + bw;
    if (cn[k] > 0) { bar(x0, x1, 0, cn[k], '#94a3b8'); }
    if (cp[k] > 0) { bar(x0, x1, cn[k], cn[k] + cp[k], '#d55e00'); }
}
function vline(x, col, dash, w, label, yfrac, side) {
    board.create('line', [[x, 0], [x, 1]], {
        strokeColor: col, strokeWidth: w, dash: dash, fixed: true, highlight: false
    });
    board.create('text', [x + (side === 'l' ? -1 : 1) * pad * 0.3, ymax * yfrac, label], {
        anchorX: side === 'l' ? 'right' : 'left', fontSize: 13, strokeColor: col, fixed: true, highlight: false
    });
}
vline(tMiss, '#0072b2', 2, 2, 'misses cost more', 0.88, tMiss > smax - (smax - smin) * 0.3 ? 'l' : 'r');
vline(tAlarm, '#009e73', 2, 2, 'false alarms cost more', 0.78, tAlarm > smax - (smax - smin) * 0.3 ? 'l' : 'r');
vline(thr, '#1e293b', 0, 3, 'your line', 0.97, thr > smax - (smax - smin) * 0.2 ? 'l' : 'r');
[[/jsxgraph]]
<p style="text-align:center;">
<span style="color:#64748b;">&#9632;</span> @@neg_col@@
&nbsp;&nbsp;
<span style="color:#d55e00;">&#9632;</span> @@pos_col@@
&nbsp;&nbsp;
Solid line: yours. Dashed lines: other views of the costs (explained below).</p>

<h4>The four counts</h4>
<p>Down the side is what your line says. Across the top is what's really true.</p>
<table style="border-collapse:collapse; margin:0.5em 0;">
<tr>
<th style="border:1px solid #94a3b8; padding:6px 10px;"></th>
<th style="border:1px solid #94a3b8; padding:6px 10px;">@@pos_col@@</th>
<th style="border:1px solid #94a3b8; padding:6px 10px;">@@neg_col@@</th>
</tr>
<tr>
<th style="border:1px solid #94a3b8; padding:6px 10px;">@@act_pos_cap@@</th>
<td style="border:1px solid #94a3b8; padding:6px 10px;"><strong>{#TP#}</strong> true positives</td>
<td style="border:1px solid #94a3b8; padding:6px 10px;"><strong>{#FP#}</strong> false positives</td>
</tr>
<tr>
<th style="border:1px solid #94a3b8; padding:6px 10px;">@@act_neg_cap@@</th>
<td style="border:1px solid #94a3b8; padding:6px 10px;"><strong>{#FN#}</strong> false negatives</td>
<td style="border:1px solid #94a3b8; padding:6px 10px;"><strong>{#TN#}</strong> true negatives</td>
</tr>
</table>

[[if test="flagged=N"]]
<p>Your line is so far left that everything gets the answer "@@act_pos@@".
Nobody is missed, so there are no false negatives.
But all the @@neg_g@@ are flagged too.
A line like this isn't really sorting anyone.
It's worth asking when a rule like "flag everything" might still be the right call.</p>
[[else]][[if test="flagged=0"]]
<p>Your line is so far right that nothing gets the answer "@@act_pos@@".
There are no false positives, because nobody is flagged.
But all the @@pos_g@@ are missed.
It's worth asking when a rule like "flag nothing" might still be the right call.</p>
[[/if]][[/if]]

<h4>How well the line did</h4>
<p>{#n_pos#} of the {#N#} @@items@@ @@pos_pred@@.
Your line found {#TP#} of them, which is {#fmt1(100*sens)#}%.
That's how many of the real cases it caught. Statisticians call it the <em>sensitivity</em>.</p>
<p>{#n_neg#} of the {#N#} @@items@@ @@neg_pred@@.
Your line correctly cleared {#TN#} of them, which is {#fmt1(100*spec)#}%.
That's how many of the real non-cases it left alone. Statisticians call it the <em>specificity</em>.</p>
[[if test="flagged>0"]]
<p>Of the {#flagged#} @@items@@ where the answer was "@@act_pos@@", {#TP#} @@pos_pred@@,
which is {#fmt1(100*ppv)#}%.
[[if test="n_pos<400"]]
This time only {#n_pos#} in {#N#} were positive.
When few are, even a small share of false alarms among the many negatives can outnumber the real cases.
[[else]]
This time {#n_pos#} in {#N#} were positive.
When many are, most of what you flag is positive, even with a rough line.
[[/if]]
Try again and you'll get a different share.</p>
[[/if]]

<h4>What your line suggests</h4>
<p>Among the @@neg_g@@,
your line flagged {#fmt1(100*fprate)#}%.
Among the @@pos_g@@,
it missed {#fmt1(100*fnrate)#}%.</p>
[[if test="lean=1"]]
<p>So your line flags a bigger share of the negatives than it misses of the positives.
That accepts more @@fp_short@@ to get fewer @@fn_short@@.
If that's what you meant, the costs below might back you up, or they might not.
If it isn't, you can move the line and try again.</p>
[[else]][[if test="lean=2"]]
<p>So your line misses a bigger share of the positives than it flags of the negatives.
That accepts more @@fn_short@@ to get fewer @@fp_short@@.
If that's what you meant, the costs below might back you up, or they might not.
If it isn't, you can move the line and try again.</p>
[[else]]
<p>So your line gives about the same share of each kind of mistake.
It doesn't lean much either way.
Whether that's the right balance depends on what each mistake costs, which we look at next.</p>
[[/if]][[/if]]

<h4>What the mistakes cost here</h4>
@@costs@@

<h4>The second stage</h4>
<p>@@second@@</p>
@@loop@@

<h4>The same scores, with different costs</h4>
<p>The best line depends on the costs as well as the data.
Here are two other views of the same {#N#} scores.
The costs are invented teaching values, so please argue with them.</p>
<p>If a missed case cost 20 times a false alarm, a team would put the line at {#fmt1(t_miss)#}.
That gives {#fp_miss#} false positives and {#fn_miss#} false negatives.</p>
<p>If a false alarm cost 10 times a miss, a team would put the line at {#fmt1(t_alarm)#}.
That gives {#fp_alarm#} false positives and {#fn_alarm#} false negatives.</p>
<p>Yours was at {#fmt1(thr)#}, with {#FP#} false positives and {#FN#} false negatives.
The scores are the same in all three cases. Only the costs change.</p>

<h4>A question to take with you</h4>
<p>@@closer@@</p>'''

def sub_fb(m):
    key = m.group(1)
    if key == "costs":
        return frag_fn(costs)
    if key == "loop":
        return frag_fn(loop_block)
    if key in ("second", "closer"):
        return frag_fn(lambda c, k=key: c[k].replace("\n", " "))
    return frag(key)

fb = re.sub(r"@@(\w+)@@", sub_fb, FB)
a = s.index('<truefeedback format="html">')
a = s.index("<![CDATA[", a) + len("<![CDATA[")
b = s.index("]]></text>", a)
s = s[:a] + fb + s[b:]

# header comment and seeds
s = re.sub(r"<!--\n  PROTOTYPE:.*?-->", "<!--\n  \"Where do you draw the line?\" (chapter 9). %d contexts.\n"
           "  GENERATED by notes/stack-generator/build.py from contexts.py. Edit those, not this file.\n"
           "  The student drags a line over a histogram of scores. After \"Submit Answers\" the page\n"
           "  reveals the true groups, the four counts, how well the line did, the costs,\n"
           "  and where other cost views would put the line on the same data.\n"
           "  There is no right answer. The mark is a completion mark (1/1 for any line).\n"
           "  All numbers, base rates, costs and ratios are invented teaching values, meant to be argued about.\n-->" % NCTX,
           s, flags=re.S)
s = s.replace("  </question>", ("\n" + "\n".join("    <deployedseed>%d</deployedseed>" % x for x in seeds) + "\n" if seeds else "") + "  </question>")
open(out_path, "w", encoding="utf8").write(s)
print("wrote", out_path, len(s), "bytes")
