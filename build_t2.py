import sys, os, re, json, shutil, itertools
sys.path.insert(0, "/home/claude/work/q2")
from t2common import *
import q9a, q9b
from helpers2 import ev, table

REPO = "/home/claude/work/repo7/cs-main"
SL = "/home/claude/work/slides2"

# ------------------------------------------------------------------ helper: copy slide images flat into each topic folder
def copy_slides(key, folder, prefix):
    os.makedirs(f"{REPO}/{folder}", exist_ok=True)
    files = sorted(f for f in os.listdir(f"{SL}/{key}") if f.endswith(".jpg"))
    for old in os.listdir(f"{REPO}/{folder}"):
        if old.startswith(prefix + "-slide-"): os.remove(f"{REPO}/{folder}/{old}")
    for i, f in enumerate(files, 1): shutil.copy(f"{SL}/{key}/{f}", f"{REPO}/{folder}/{prefix}-slide-{i:02d}.jpg")
    return len(files)

def gate_card(name, expr, words, fn, n_in=2):
    if n_in == 1:
        rows = [(a, fn(a)) for a in (0, 1)]; hd = ["A", "P"]
    else:
        rows = [(a, b, fn(a, b)) for a in (0, 1) for b in (0, 1)]; hd = ["A", "B", "P"]
    return f'<div class="mini"><h4>{name}</h4><p><span class="f">{e(expr)}</span></p><p>{words}</p>{tt(hd, rows)}</div>'

# ================================================================== TOPIC 9.1 DIGITAL LOGIC GATES
def build_9a():
    P = "m9a"; n = copy_slides("9a", "module9a", P)
    buz = [(a, b, c, int(a == 1 and b == 1 and c == 0)) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    gates = "".join([
        gate_card("Buffer", "P = A", "Copies the input to the output.", lambda a: a, 1),
        gate_card("NOT", "P = A'", "Flips the input: 0 becomes 1 and 1 becomes 0.", lambda a: 1 - a, 1),
        gate_card("AND", "P = A·B", "1 only when <b>both</b> inputs are 1.", lambda a, b: a & b),
        gate_card("OR", "P = A + B", "0 only when <b>both</b> inputs are 0.", lambda a, b: a | b),
        gate_card("NAND", "P = (A·B)'", "AND followed by NOT. 0 only when both inputs are 1.", lambda a, b: 1 - (a & b)),
        gate_card("NOR", "P = (A + B)'", "OR followed by NOT. 1 only when both inputs are 0.", lambda a, b: 1 - (a | b)),
        gate_card("XOR", "P = A ⊕ B", "1 when the inputs are <b>different</b>.", lambda a, b: a ^ b),
        gate_card("XNOR", "P = (A ⊕ B)'", "1 when the inputs are the <b>same</b>.", lambda a, b: 1 - (a ^ b))])
    F = "XY + Y'Z"; ftab = [(x, y, z, ev(F, X=x, Y=y, Z=z)) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    laws = [("Identity element", "X + 0 = X", "X · 1 = X"), ("Null (dominance)", "X + 1 = 1", "X · 0 = 0"), ("Tautology", "X + X = X", "X · X = X"),
            ("Complement", "X + X' = 1", "X · X' = 0"), ("Involution", "(X')' = X", ""), ("Commutative", "X + Y = Y + X", "XY = YX"),
            ("Associative", "(X + Y) + Z = X + (Y + Z)", "(XY)Z = X(YZ)"), ("Distributive", "X(Y + Z) = XY + XZ", "X + YZ = (X + Y)(X + Z)"), ("De Morgan", "(X + Y)' = X'·Y'", "(X·Y)' = X' + Y'")]
    study = f'''
<div class="card"><h3>1 · Digital systems</h3><p>A <b>digital system</b> is a system whose inputs and outputs fall within a <b>discrete, finite set of values</b> (in practice: 0 and 1). There are two main types:</p>
<div class="two"><div class="mini"><h4>Combinational</h4><p>The output depends <b>only on the current inputs</b>. (This is the type you design in this topic.)</p></div><div class="mini"><h4>Sequential</h4><p>The output depends on <b>both past and present inputs</b>, so the circuit has memory.</p></div></div></div>
<div class="card"><h3>2 · Designing combinational logic: the four aims</h3><ol><li>Express the inputs and outputs of the system in <b>binary form</b>.</li><li>Develop the relationship between inputs and outputs as a <b>truth table</b>.</li><li><b>Simplify</b> the Boolean expression.</li><li><b>Select suitable electronic devices</b> (gates) to implement the function.</li></ol></div>
<div class="card"><h3>3 · Worked example: the car buzzer</h3><p>A buzzer sounds when the <b>lights are on</b>, the <b>door is open</b> and <b>no key is in the ignition</b>. Each condition becomes a binary variable:</p>
{tt(["Variable", "Value 1 means", "Value 0 means"], [["A", "Lights are on", "Lights are off"], ["B", "Door is open", "Door is closed"], ["C", "Key is in ignition", "Key is out of ignition"], ["P", "Buzzer is on", "Buzzer is off"]])}
<p>Three inputs give 2³ = <b>8 rows</b>. The buzzer is on in only one row:</p>{tt(["A", "B", "C", "P"], buz, hi=[6])}
<div class="note">The only row with P = 1 is A = 1, B = 1, C = 0, so <span class="f">P = A · B · C'</span>. C is complemented because the key must be <b>out</b>.</div>{fig(P, 6, "Slide 6: the truth table and the logic-gate circuit for the buzzer")}</div>
<div class="card"><h3>4 · Logical operations and notation</h3><div class="three"><div class="mini"><h4>AND</h4><p>Written with a dot: <span class="f">A·B</span></p></div><div class="mini"><h4>OR</h4><p>Written with a plus: <span class="f">A + B</span></p></div><div class="mini"><h4>NOT</h4><p>An overbar, a quote after (<span class="f">A'</span>), or <span class="f">~A</span> before the variable.</p></div></div>
<p>Reading examples: <span class="f">Y = A·B</span> is “Y equals A AND B”; <span class="f">Z = X + Y</span> is “Z equals X OR Y”; <span class="f">X = ~A</span> is “X equals NOT A”.</p>
<div class="note warn"><b>Careful:</b> in Boolean algebra <b>1 + 1 = 1</b> (it means 1 OR 1). That is not the same as arithmetic 1 + 1 = 2.</div></div>
<div class="card"><h3>5 · Logic gates and truth tables</h3><p>Each gate has a symbol, an expression and a truth table. Learn the rule in words, then you can rebuild any table.</p><div class="two">{gates}</div>
<div class="figs">{fig(P, 11, "Slide 11: AND and OR")}{fig(P, 12, "Slide 12: NAND and NOR")}</div>{fig(P, 13, "Slide 13: XOR and XNOR")}</div>
<div class="card"><h3>6 · NOT A AND NOT B is not NOT(A AND B)</h3><p>The two expressions look similar but are different. For A = 0 and B = 1: <span class="f">A'·B' = 1·0 = 0</span> but <span class="f">(A·B)' = (0)' = 1</span>. By De Morgan, <span class="f">A'·B' = (A + B)'</span> (a NOR), while <span class="f">(A·B)'</span> is a NAND.</p>
<p><b>Primitive gates:</b> every circuit can be built from AND, OR and NOT. In practice <b>inverting gates (NAND, NOR) need fewer transistors and work faster</b> than their non-inverting cousins.</p>{fig(P, 16, "Slide 16: building with primitive gates")}</div>
<div class="card"><h3>7 · Truth tables, equations and logic diagrams</h3><p>A Boolean equation, a truth table and a logic diagram can all describe the <b>same function</b>. The <b>truth table is unique</b>, but expressions and diagrams are not, which gives flexibility when you implement a function.</p>
<p>Example: <span class="f">F = XY + Y'Z</span></p>{tt(["X", "Y", "Z", "F"], ftab, hi=[i for i, r in enumerate(ftab) if r[3]])}{fig(P, 20, "Slide 20: equation, truth table and logic diagram of one function")}</div>
<div class="card"><h3>8 · Minimizing a complex expression</h3><p>A second buzzer sounds when the <b>lights are on</b> or the <b>car is left in gear</b> (not in Park) and the <b>keys are out</b>. With A = lights, B = in gear, C = keys (0 = out), P = 1 in three rows:</p>
<p><span class="f">P = A'·B·C' + A·B'·C' + A·B·C'</span> which simplifies to <span class="f">P = A·C' + B·C' = (A + B)·C'</span>.</p>
<div class="figs">{fig(P, 21, "Slide 21")}{fig(P, 22, "Slide 22: simplified form")}</div></div>
<div class="card"><h3>9 · Boolean algebra and its laws</h3><p>Boolean algebra was invented by <b>George Boole in 1854</b>. It is defined on the set <b>B = {{0, 1}}</b> with two binary operators (+ and ·) and one unary operator (complement).</p>
{tt(["Law", "OR form", "AND form"], [list(l) for l in laws])}{fig(P, 25, "Slide 25: the Boolean laws")}
<h3 style="margin-top:18px">Useful theorems</h3>{tt(["Theorem", "Form", "Dual form"], [["Minimization", "XY + X'Y = Y", "(X + Y)(X' + Y) = Y"], ["Absorption", "X + XY = X", "X·(X + Y) = X"], ["Simplification", "X + X'Y = X + Y", "X·(X' + Y) = X·Y"], ["De Morgan", "(X + Y)' = X'·Y'", "(X·Y)' = X' + Y'"]])}{fig(P, 29, "Slide 29: useful theorems")}</div>
<div class="card"><h3>10 · Worked simplifications from the slides</h3><p><b>Slide 26.</b> <span class="f">P = A(B + C) + A(C' + B')</span></p><ol><li>Distribute: A·B + A·C + A·C' + A·B'</li><li>Re-distribute: A(B + B') + A(C + C')</li><li>Complement: A·1 + A·1</li><li>Tautology: A + A = <b>A</b></li></ol>
<p><b>Consensus theorem (Activity 3).</b> <span class="f">AB + A'C + BC = AB + A'C</span>. Insert (A + A') · BC, expand, and the extra terms are absorbed by AB and A'C.</p>{fig(P, 28, "Slide 28: proof of the consensus theorem")}
<p><b>Activity 3 (5 min).</b> Simplify <span class="f">AB + A'CD + A'BD + A'CD' + ABCD</span> to the smallest number of literals. Result: <span class="f">B(A + D) + A'C</span>, which has <b>5 literals</b>.</p>{fig(P, 31, "Slide 31: solution with 5 literals")}</div>
<div class="card"><h3>Key points</h3><ul><li>Digital systems use discrete values; combinational circuits depend only on current inputs.</li><li>Design flow: binary form, truth table, simplify, choose gates.</li><li>Basic operations: AND, OR, NOT. Primitive gates can build anything; NAND and NOR are cheap and fast.</li><li>XOR = inputs differ; XNOR = inputs the same.</li><li>Truth tables are unique; expressions and diagrams are not.</li><li>Simplify with the Boolean laws, De Morgan and the useful theorems (minimization, absorption, simplification, consensus).</li></ul></div>'''
    sqi = [
        dict(src="Slide 4 · Example", q="A buzzer sounds when the lights are on, the door is open and no key is in the ignition. What is the best way to <b>represent</b> each of these conditions?", sol="Represent each one as a <b>binary variable</b>: A = 1 lights on, B = 1 door open, C = 1 key in ignition, and P = 1 for buzzer on. Binary form lets you build a truth table."),
        dict(src="Slides 5-6 · Example", q="For the buzzer, which input row (A B C, written as three digits) makes the buzzer sound?", kind="text", answers=["110"], hint="three digits, e.g. 000", sol="Row <b>110</b>: lights on (1), door open (1), key out (0). So P = A·B·C'."),
        dict(src="Slide 15 · Activity 1", q="Take A = 0 and B = 1. What is the value of <b>NOT A AND NOT B</b>?", kind="text", answers=["0"], hint="0 or 1", sol="A' = 1 and B' = 0, so A'·B' = 1·0 = <b>0</b>."),
        dict(src="Slide 15 · Activity 1", q="Take A = 0 and B = 1. What is the value of <b>NOT(A AND B)</b>?", kind="text", answers=["1"], hint="0 or 1", sol="A·B = 0, so NOT(A·B) = <b>1</b>. The two values differ (0 and 1), which proves the two statements are not the same."),
        dict(src="Slide 17 · Activity 2", q="The circuit has an OR gate on A and B, an AND gate followed by NOT (a NAND) on A and B, and an AND gate combining both. Give the output column P for the rows AB = 00, 01, 10, 11 as four digits.", kind="text", answers=["0110"], hint="four digits, e.g. 0000", sol="A+B = 0,1,1,1 and (A·B)' = 1,1,1,0. Multiplying them gives P = <b>0 1 1 0</b>."),
        dict(src="Slide 17 · Activity 2", q="Name the equivalent primitive gate for the Activity 2 circuit.", kind="text", answers=["xor", "exclusiveor"], hint="gate name", sol="P is 1 only when the inputs differ, so the circuit is an <b>XOR</b> gate."),
        dict(src="Slides 21-22 · Minimizing", q="The second buzzer sounds when (lights on OR in gear) AND keys out. Write P in its simplest form using A, B, C (C = 1 means the key is in).", kind="expr", target="(A+B)C'", maxLit=4, hint="e.g. (A+B)C'", sol="P = A'BC' + AB'C' + ABC' = <b>(A + B)·C'</b> (equivalently AC' + BC')."),
        dict(src="Slide 26 · Example", q="Simplify <b>P = A(B + C) + A(C' + B')</b>.", kind="expr", target="A(B+C)+A(C'+B')", maxLit=1, hint="one letter", sol="A·B + A·C + A·C' + A·B' = A(B + B') + A(C + C') = A·1 + A·1 = <b>A</b>."),
        dict(src="Slide 27 · Activity 3", q="Simplify <b>AB + A'C + BC</b>.", kind="expr", target="AB+A'C+BC", maxLit=4, hint="e.g. AB+A'C", sol="By the <b>consensus theorem</b>: AB + A'C + BC = <b>AB + A'C</b>."),
        dict(src="Slide 30 · Activity 3 (5 min)", q="Simplify to the smallest number of literals: <b>AB + A'CD + A'BD + A'CD' + ABCD</b>.", kind="expr", target="AB+A'CD+A'BD+A'CD'+ABCD", maxLit=5, hint="at most 5 literals", sol="A'CD + A'CD' = A'C, and ABCD is absorbed by AB. That leaves AB + A'C + A'BD = B(A + A'D) + A'C = <b>B(A + D) + A'C</b> (5 literals)."),
        dict(src="Slide 34 · Questions for consideration", q="How can we attain the simplest expression? Is there only one minimum-cost circuit?", sol="Use the Boolean laws and theorems step by step (distribute, complement, tautology, absorption, consensus). There is <b>not</b> always only one minimum-cost circuit: expressions and diagrams are not unique, so several different circuits can implement the same truth table at the same cost."),
    ]
    body = f'''<section class="blk" id="study"><h2 class="sec">📘 Study notes</h2><p class="lead">Everything from your slides, explained step by step with the original diagrams.</p>{study}</section>
<section class="blk" id="sq"><h2 class="sec">✍️ Questions from your slides</h2><p class="lead">These are the activities and questions that appear in the PowerPoint. Solve them yourself, check your answer, then open the solution.</p><div class="card">{slide_questions(sqi, P)}</div></section>
<section class="blk" id="quiz"><div class="card cta"><div><h3 style="margin:0 0 6px">🎯 100-question practice quiz</h3><p>Easy, tricky and complex questions on this whole topic, with scores by section and difficulty.</p></div><a class="btn" href="../term2quiz/index.html#9a">Start the quiz →</a></div></section>
{viewer(P, n)}'''
    html_ = shell("Digital Logic Gates · Term 2", body, eyebrow="Term 2 · Topic 01", h1='Digital <span>Logic Gates</span>', desc="Boolean algebra, gates, truth tables and simplification explained in plain steps, with the diagrams from your slides.", pills=[("study", "Study notes"), ("sq", "Slide questions"), ("quiz", "Practice quiz"), ("slides", "Slides")], stats=[("35", "slides"), ("11", "slide questions"), ("100", "practice questions")])
    open(f"{REPO}/module9a/index.html", "w", encoding="utf-8").write(html_)
    return n

# ================================================================== TOPIC 9.2 DATA REPRESENTATION
def build_9b():
    P = "m9b"; n = copy_slides("9b", "module9b", P)
    num = tt(["Decimal", "Binary", "Octal", "Hex"], [[i, format(i, "04b"), format(i, "o"), format(i, "X")] for i in range(16)])
    steps123 = []; m = 123
    while m: steps123.append([f"{m} ÷ 2", m // 2, m % 2]); m //= 2
    steps175 = []; m = 175
    while m: steps175.append([f"{m} ÷ 8", m // 8, m % 8]); m //= 8
    hex3 = tt(["Digit", "3", "C (12)", "A (10)", "8"], [["Weight", "16³ = 4096", "16² = 256", "16¹ = 16", "16⁰ = 1"], ["Value", "3 × 4096 = 12288", "12 × 256 = 3072", "10 × 16 = 160", "8 × 1 = 8"]]) + '<p>12288 + 3072 + 160 + 8 = <b>15528</b>, so 3CA8₁₆ = 15528₁₀.</p>'
    w = tt(["Bit position", "7", "6", "5", "4", "3", "2", "1", "0"], [["Weight", 128, 64, 32, 16, 8, 4, 2, 1], ["10011010", 1, 0, 0, 1, 1, 0, 1, 0]], hi=[1])
    rem = 105; fit = []
    for wt in (128, 64, 32, 16, 8, 4, 2, 1):
        ok = wt <= rem; fit.append([wt, rem, "Yes" if ok else "No", 1 if ok else 0]); rem -= wt if ok else 0
    sh105 = tt(["Does it fit?", "Remainder before", "Fits", "Bit"], fit)
    asc = tt(["Char", "Decimal", "Hex", "Binary"], [[c, ord(c), format(ord(c), "X"), format(ord(c), "08b")] for c in "A", ] + [[c, ord(c), format(ord(c), "X"), format(ord(c), "08b")] for c in "Za0"] )
    rng = tt(["Bits", "Different values", "Unsigned range"], [[k, 2 ** k, f"0 to {2 ** k - 1}"] for k in (1, 2, 3, 4, 5, 6, 7, 8, 10, 16)])
    study = f'''
<div class="card"><h3>1 · Storing binary data</h3><ul><li><b>Bit</b> = 0 or 1. <b>Byte</b> = 8 bits, which gives 2⁸ = <b>256 patterns</b>.</li><li>One byte can hold a number between <b>0 and 255</b> (unsigned), a number between <b>−128 and +127</b> (signed), or a character such as 'A', 'w', '5', '?'.</li><li>A <b>word</b> is a group of bytes. Common word sizes are <b>16, 32, 64 or 128 bits</b>.</li><li>Memory is a series of storage locations. Each has a unique number, its <b>address</b>, and stores its data in number format. <b>What the data means depends on what is accessing that location.</b></li><li>Computers use binary because it is easy to communicate with electrical current: <b>0 = off, 1 = on</b>.</li></ul>
<div class="figs">{fig(P, 4, "Slide 4: data storage (I)")}{fig(P, 5, "Slide 5: data storage (II)")}</div></div>
<div class="card"><h3>2 · Number systems</h3><div class="two"><div class="mini"><h4>Binary (base 2)</h4><p>Symbols 0, 1. Each position is a power of 2.</p></div><div class="mini"><h4>Decimal (base 10)</h4><p>Symbols 0-9. Each position is a power of 10.</p></div><div class="mini"><h4>Octal (base 8)</h4><p>Symbols 0-7. Each position is a power of 8. One octal digit = <b>3 bits</b>.</p></div><div class="mini"><h4>Hexadecimal (base 16)</h4><p>Symbols 0-9 and A-F (A = 10 ... F = 15). One hex digit = <b>4 bits</b>.</p></div></div>
<p>The subscript shows the base: 1010₂, 25₈, 1978₁₀, 7BF1₁₆.</p>{num}{fig(P, 23, "Slide 23: decimal, octal, hex and binary side by side")}</div>
<div class="card"><h3>3 · Decimal to another base: the division method</h3><ol><li>Divide the decimal number by the base (2, 8 or 16).</li><li>The <b>remainder</b> is the lowest-order digit.</li><li>Repeat with the quotient until the quotient is 0.</li><li>Read the remainders <b>in reverse order</b> (last remainder first).</li></ol>
<p><b>Example: 123 to binary.</b></p>{tt(["Division", "Quotient", "Remainder"], steps123)}<p>Reading upward: <b>1111011₂</b>. Check: 64 + 32 + 16 + 8 + 2 + 1 = 123.</p>
<p><b>Example: 175 to octal.</b></p>{tt(["Division", "Quotient", "Remainder"], steps175)}<p>Reading upward: <b>257₈</b>.</p><div class="figs">{fig(P, 13, "Slide 13: 123 to binary")}{fig(P, 16, "Slide 16: 175 to octal")}</div></div>
<div class="card"><h3>4 · Any base to decimal: place values</h3><p><b>101₂:</b> 1×2² + 0×2¹ + 1×2⁰ = 4 + 0 + 1 = <b>5</b>.</p><p><b>3CA8₁₆</b> (worked on slide 20):</p>{hex3}{fig(P, 20, "Slide 20: hexadecimal to decimal")}</div>
<div class="card"><h3>5 · Binary, hex and octal by grouping</h3><ul><li>Binary to <b>hex</b>: group the bits in <b>fours</b> from the right.</li><li>Binary to <b>octal</b>: group the bits in <b>threes</b> from the right.</li><li><b>Pad with 0s on the left</b> if the last group is short (this avoids errors and does not change the value).</li></ul>
<p><b>101011010111₂</b> = 1010 1101 0111 = A D 7 = <b>AD7₁₆</b>.</p><p><b>101011110110011₂</b> (15 bits):</p><ul><li>Octal: 101 011 110 110 011 = 5 3 6 6 3 = <b>53663₈</b></li><li>Hex: pad to 0101 0111 1011 0011 = 5 7 B 3 = <b>57B3₁₆</b></li></ul><p><b>0011010100011011₂</b> = 0011 0101 0001 1011 = <b>351B₁₆</b>, and in octal = <b>32433₈</b>.</p>
<div class="figs">{fig(P, 21, "Slide 21: binary to hex")}{fig(P, 29, "Slide 29: binary to octal and hex")}</div></div>
<div class="card"><h3>6 · Shortcut with bit positions (unsigned binary)</h3><p>Write the weights 128, 64, 32, 16, 8, 4, 2, 1 above the bits.</p><p><b>Binary to decimal:</b> 10011010₂ = 128 + 16 + 8 + 2 = <b>154</b>.</p>{w}
<p><b>Decimal to binary:</b> for each weight from the left ask “does it fit in what is left?”. Example <b>105</b>:</p>{sh105}<p>So 105₁₀ = <b>01101001₂</b>.</p><div class="figs">{fig(P, 59, "Slide 59: 10011010 = 154")}{fig(P, 69, "Slide 69: 105 = 01101001")}</div></div>
<div class="card"><h3>7 · Character representation: ASCII</h3><ul><li><b>ASCII</b> = American Standard for Information Interchange. Computers store characters using <b>character codes</b>; the earliest systems used 6 bits.</li><li>7-bit ASCII gives <b>128</b> characters: <b>34 controls, 10 digits, 52 letters (upper and lower case) and 32 special characters</b> (like $ and @).</li><li>The 8th bit was used for <b>parity checking</b>. ASCII was based on <b>Telex</b> codes.</li></ul>{asc}
<div class="note"><b>Example (slide 36):</b> the Yen sign ¥ has code 9D in the extended table. 9₁₆ = 1001 and D₁₆ = 1101, so ¥ = <b>1001 1101</b>.</div><div class="note"><b>Decode (slide 42):</b> 66 97 104 114 97 105 110 = B a h r a i n = <b>Bahrain</b>.</div>
<div class="figs">{fig(P, 35, "Slide 35: the ASCII chart")}{fig(P, 38, "Slide 38: Activity 5 solution")}</div></div>
<div class="card"><h3>8 · Extended ASCII and Unicode</h3><ul><li>As computers became more reliable, the parity bit faded and <b>extended ASCII</b> used the values <b>128 to 255</b> for international characters.</li><li><b>ASCII</b> is built around the <b>Latin alphabet</b>, so it cannot represent non-Latin alphabets.</li><li><b>Unicode</b> is a <b>16-bit</b> code, so it can encode 2¹⁶ = <b>65,536</b> characters. Java and some operating systems use it by default.</li><li>The Unicode codespace is divided into <b>six parts</b>; the first part holds the Western alphabets (English, Greek, Russian). It is <b>downward compatible with ASCII and Latin-1</b>.</li><li>Example: ASCII A = 41₁₆; Unicode A = 00 41.</li></ul>{fig(P, 44, "Slide 44: Unicode character types")}</div>
<div class="card"><h3>9 · Unsigned integers</h3><p>With <b>n bits</b> you can store 2ⁿ values, from 0 to 2ⁿ − 1.</p>{rng}<p>The first binary numbers are 0000 = 0, 0001 = 1, 0010 = 2 ... 1111 = 15.</p></div>
<div class="card"><h3>Cheat sheet</h3><ul><li>Binary → hex: groups of 4. Binary → octal: groups of 3. Pad on the <b>left</b>.</li><li>Decimal → base b: divide by b, read remainders <b>upward</b>.</li><li>A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.</li><li>ASCII: 'A' = 65 = 41₁₆, 'a' = 97 = 61₁₆ (lower case is +32), '0' = 48 = 30₁₆.</li><li>n bits: 2ⁿ values, largest unsigned value 2ⁿ − 1.</li></ul></div>'''
    sqi = [
        dict(src="Slides 12-13 · Brainstorming", q="Convert the decimal number <b>123</b> to binary.", kind="text", answers=["1111011"], hint="binary number", sol="123 ÷ 2: remainders 1,1,0,1,1,1,1 read upward: <b>1111011₂</b>. Check: 64+32+16+8+2+1 = 123."),
        dict(src="Slide 14 · Brainstorming", q="Convert the binary number <b>101</b> into decimal.", kind="text", answers=["5"], hint="decimal number", sol="1×4 + 0×2 + 1×1 = <b>5</b>."),
        dict(src="Slides 16-17 · Example", q="Convert the decimal number <b>175</b> to octal.", kind="text", answers=["257"], hint="octal number", sol="175 ÷ 8 = 21 r 7; 21 ÷ 8 = 2 r 5; 2 ÷ 8 = 0 r 2. Read upward: <b>257₈</b>."),
        dict(src="Slide 20 · Hexadecimal to decimal", q="Convert <b>3CA8</b> (hexadecimal) to decimal.", kind="text", answers=["15528"], hint="decimal number", sol="3×4096 + 12×256 + 10×16 + 8 = 12288 + 3072 + 160 + 8 = <b>15528</b>."),
        dict(src="Slides 21-22 · Example", q="Convert the binary number <b>101011010111</b> to hexadecimal.", kind="text", answers=["AD7"], hint="hex number", sol="1010 | 1101 | 0111 = A | D | 7 = <b>AD7₁₆</b>."),
        dict(src="Slides 26-29 · Example (a)", q="Convert <b>101011110110011</b> to octal.", kind="text", answers=["53663"], hint="octal number", sol="101 011 110 110 011 = <b>53663₈</b>."),
        dict(src="Slides 26-29 · Example (b)", q="Convert <b>101011110110011</b> to hexadecimal. (Remember to pad on the left.)", kind="text", answers=["57B3"], hint="hex number", sol="Pad to 0101 0111 1011 0011 = 5 7 B 3 = <b>57B3₁₆</b>."),
        dict(src="Slide 27 · Binary to hexadecimal", q="Convert <b>0011010100011011</b> to hexadecimal.", kind="text", answers=["351B"], hint="hex number", sol="0011 | 0101 | 0001 | 1011 = 3 | 5 | 1 | B = <b>351B₁₆</b>."),
        dict(src="Slide 28 · Binary to octal", q="Convert <b>0011010100011011</b> to octal.", kind="text", answers=["32433", "032433"], hint="octal number", sol="Group in threes from the right: 0 011 010 100 011 011 = <b>32433₈</b>."),
        dict(src="Slide 36 · ASCII", q="You want to represent the Yen sign (¥). From the table its code is <b>9D</b> (hex). What is it in binary?", kind="text", answers=["10011101"], strict=True, hint="8 bits", sol="9₁₆ = 1001 and D₁₆ = 13 = 1101, so ¥ = <b>1001 1101</b>."),
        dict(src="Slides 37-39 · Activity 5", q="Convert <b>You &amp; I,</b> to hexadecimal using the ASCII table (include the spaces). Write the codes separated by spaces.", kind="text", answers=["59 6F 75 20 26 20 49 2C"], hint="e.g. 59 6F ...", sol="Y = 59, o = 6F, u = 75, space = 20, &amp; = 26, space = 20, I = 49, comma = 2C. In decimal: 89 111 117 32 38 32 73 44. In binary: 1011001 1101111 1110101 0100000 0100110 0100000 1001001 0101100."),
        dict(src="Slide 42 · ASCII", q="Decode the following ASCII (in decimal): <b>66 97 104 114 97 105 110</b>", kind="text", answers=["bahrain"], hint="a word", sol="66 = B, 97 = a, 104 = h, 114 = r, 97 = a, 105 = i, 110 = n: <b>Bahrain</b>."),
        dict(src="Slide 56 · Shortcut", q="Convert the unsigned binary number <b>10011010</b> to decimal.", kind="text", answers=["154"], hint="decimal number", sol="128 + 16 + 8 + 2 = <b>154</b>."),
        dict(src="Slide 60 · Shortcut", q="Convert the decimal number <b>105</b> to unsigned binary (8 bits).", kind="text", answers=["01101001"], strict=True, hint="8 bits", sol="64 + 32 + 8 + 1 = 105, so the bits are <b>01101001</b>."),
    ]
    body = f'''<section class="blk" id="study"><h2 class="sec">📘 Study notes</h2><p class="lead">Number systems, conversions and character codes, step by step.</p>{study}</section>
<section class="blk" id="sq"><h2 class="sec">✍️ Questions from your slides</h2><p class="lead">These are the examples and activities from the PowerPoint. Solve them yourself, check your answer, then open the solution.</p><div class="card">{slide_questions(sqi, P)}</div></section>
<section class="blk" id="quiz"><div class="card cta"><div><h3 style="margin:0 0 6px">🎯 100-question practice quiz</h3><p>Conversions, ASCII, Unicode and more, from easy to complex.</p></div><a class="btn" href="../term2quiz/index.html#9b">Start the quiz →</a></div></section>
{viewer(P, n)}'''
    html_ = shell("Data Representation · Term 2", body, eyebrow="Term 2 · Topic 02", h1='Data <span>Representation</span>', desc="Bits, bytes, number systems, conversions, ASCII and Unicode with every method from your slides.", pills=[("study", "Study notes"), ("sq", "Slide questions"), ("quiz", "Practice quiz"), ("slides", "Slides")], stats=[("70", "slides"), ("14", "slide questions"), ("100", "practice questions")])
    open(f"{REPO}/module9b/index.html", "w", encoding="utf-8").write(html_)
    return n

# ================================================================== QUIZ PAGE
QUIZ_JS = r"""
<script>
const SETS=__SETS__;const TIER={E:'Easy',T:'Tricky',C:'Complex'};const LET='ABCDEFGH';
let cur=SETS.find(s=>s.id===(location.hash||'').slice(1))||SETS[0],Q=cur.Q,CATS=cur.cats,view=[],ans=[],done=false,filt='all';
const $=id=>document.getElementById(id);
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function tname(t){return t==='mc'?'Multiple choice':t==='multi'?'Select all that apply':t==='tf'?'True / False':'Matching';}
function drawTabs(){$('settabs').innerHTML=SETS.map(s=>`<button class="settab${s===cur?' on':''}${s.soon?' soon':''}" onclick="pickSet('${s.id}')">${s.icon} ${esc(s.label)}${s.soon?' (soon)':''}</button>`).join('');}
function drawFilters(){const c={all:Q.length};['E','T','C'].forEach(t=>c[t]=Q.filter(q=>q.d===t).length);
 $('filters').innerHTML=[['all','All questions'],['E','Easy'],['T','Tricky'],['C','Complex']].map(([k,l])=>`<button class="fl${filt===k?' on':''}" onclick="setFilter('${k}')">${l} (${c[k]})</button>`).join('');}
function setFilter(f){if(!confirmLose())return;filt=f;drawFilters();start();}
function confirmLose(){return done||!view.some((_,n)=>isAnswered(n))||confirm('Your current answers will be lost. Continue?');}
function pickSet(id){const s=SETS.find(x=>x.id===id);if(!s||s===cur)return;if(s.soon){alert('This topic is not ready yet. It will be added soon.');return;}if(!confirmLose())return;
 cur=s;Q=s.Q;CATS=s.cats;filt='all';history.replaceState(null,'','#'+id);$('setTitle').textContent=s.title;$('setSub').textContent=s.sub;drawTabs();drawFilters();start();}
function start(){done=false;let idx=Q.map((_,i)=>i).filter(i=>filt==='all'||Q[i].d===filt);if($('shuf').checked)shuffle(idx);
 view=idx.map(i=>{const q=Q[i];if(q.t==='mc'||q.t==='multi'){const k=q.o.map((_,j)=>j);return{i,opts:q.fix?k:shuffle(k)};}if(q.t==='match')return{i,right:shuffle(q.p.map((_,k)=>k))};return{i};});
 ans=view.map(v=>Q[v.i].t==='match'?Array(Q[v.i].p.length).fill(-1):Q[v.i].t==='multi'?[]:null);
 $('results').innerHTML='';$('keyBody').innerHTML='';$('keyWrap').classList.add('hide');$('submitRow').classList.remove('hide');render();updateProg();}
function render(){$('qlist').innerHTML=view.map((v,n)=>{const q=Q[v.i];let b='';
 if(q.t==='mc'||q.t==='multi'){const f=q.t==='mc'?'pickMC':'pickMulti';b='<div class="opts">'+v.opts.map((k,p)=>`<button class="opt" data-k="${k}" onclick="${f}(${n},${k})"><b>${LET[p]}.</b> ${esc(q.o[k])}</button>`).join('')+'</div>';}
 else if(q.t==='tf'){b=`<div class="tfrow"><button class="opt" data-k="true" onclick="pickTF(${n},true)">True</button><button class="opt" data-k="false" onclick="pickTF(${n},false)">False</button></div>`;}
 else{b=q.p.map((pr,k)=>`<div class="mrow"><label for="s${n}_${k}">${esc(pr[0])}</label><select id="s${n}_${k}" onchange="pickMatch(${n},${k},this.value)"><option value="-1">Choose…</option>${v.right.map(r=>`<option value="${r}">${esc(q.p[r][1])}</option>`).join('')}</select></div>`).join('');}
 return `<div class="card qc" id="q${n}"><div class="qhead"><span class="qn">Q${n+1}</span><span class="chip tier-${q.d}">${TIER[q.d]}</span><span class="chip">${tname(q.t)}</span><span class="chip">${esc(CATS[q.c])}</span></div><p class="qq">${esc(q.q)}</p>${b}<div class="verdict hide" id="v${n}"></div></div>`;}).join('');}
function mark(n,fn){document.querySelectorAll(`#q${n} .opt`).forEach(b=>b.classList.toggle('sel',fn(b)));}
function pickMC(n,k){if(done)return;ans[n]=k;mark(n,b=>+b.dataset.k===k);updateProg();}
function pickTF(n,v){if(done)return;ans[n]=v;mark(n,b=>(b.dataset.k==='true')===v);updateProg();}
function pickMulti(n,k){if(done)return;const a=ans[n],i=a.indexOf(k);if(i>=0)a.splice(i,1);else a.push(k);mark(n,b=>a.includes(+b.dataset.k));updateProg();}
function pickMatch(n,k,v){if(done)return;ans[n][k]=+v;updateProg();}
function isAnswered(n){const q=Q[view[n].i];if(q.t==='match')return ans[n].every(x=>x>=0);if(q.t==='multi')return ans[n].length>0;return ans[n]!==null;}
function updateProg(){const N=view.length,c=view.filter((_,n)=>isAnswered(n)).length;$('prog').textContent=c+' of '+N+' answered';$('pb').style.width=(N?c/N*100:0)+'%';}
function ctext(q){if(q.t==='mc')return esc(q.o[q.a]);if(q.t==='multi')return '<ul>'+q.a.map(i=>`<li>${esc(q.o[i])}</li>`).join('')+'</ul>';if(q.t==='tf')return q.a?'True':'False';return '<ul>'+q.p.map(p=>`<li>${esc(p[0])} → ${esc(p[1])}</li>`).join('')+'</ul>';}
function submitQuiz(){const un=view.filter((_,n)=>!isAnswered(n)).length;if(un&&!confirm(un+' question(s) are not fully answered. Submit anyway?'))return;done=true;
 let score=0;const ps={},pt={};Object.keys(CATS).forEach(c=>ps[c]={c:0,t:0});['E','T','C'].forEach(t=>pt[t]={c:0,t:0});
 view.forEach((v,n)=>{const q=Q[v.i];let ok=false;if(q.t==='mc'||q.t==='tf')ok=ans[n]===q.a;else if(q.t==='multi')ok=ans[n].length===q.a.length&&q.a.every(i=>ans[n].includes(i));else ok=ans[n].every((x,k)=>x===k);
  const an=isAnswered(n);ps[q.c].t++;pt[q.d].t++;if(ok){score++;ps[q.c].c++;pt[q.d].c++;}
  const card=$('q'+n);card.classList.add(ok?'ok':(an?'bad':'skip'));
  card.querySelectorAll('.opt').forEach(b=>{b.disabled=true;b.classList.remove('sel');if(q.t==='multi'){const k=+b.dataset.k;if(q.a.includes(k))b.classList.add('correct');else if(ans[n].includes(k))b.classList.add('wrong');return;}
   const k=q.t==='mc'?+b.dataset.k:(b.dataset.k==='true');if(k===q.a)b.classList.add('correct');else if(ans[n]===k)b.classList.add('wrong');});
  if(q.t==='match')q.p.forEach((_,k)=>{const s=$(`s${n}_${k}`);s.disabled=true;s.classList.add(ans[n][k]===k?'good':'wrongsel');});
  const vd=$('v'+n);vd.classList.remove('hide');const lb=ok?'<b class="ok">✅ Correct</b>':(an?'<b class="bad">❌ Not quite</b>':'<b class="skip">⚪ Skipped</b>');
  vd.innerHTML=lb+((ok&&q.t!=='match'&&q.t!=='multi')?'':`<div>Correct answer: ${ctext(q)}</div>`)+(q.x?`<div style="margin-top:6px;color:#a8b5d0">${esc(q.x)}</div>`:'');});
 const N=view.length,pct=Math.round(score/N*100),msg=pct>=90?'Outstanding! You really know this topic.':pct>=75?'Great job. Review the red ones and you will be perfect.':pct>=60?'Solid start. Study the notes for the ones you missed, then retake it.':'Keep going. Check the sections below with the lowest scores, then retake it.';
 const bar=(l,o)=>o.t?`<div class="brow"><span>${l}</span><div class="bar"><i style="width:${o.c/o.t*100}%"></i></div><b>${o.c}/${o.t}</b></div>`:'';
 $('results').innerHTML=`<div class="card" id="resCard"><div class="score">${score} / ${N}</div><p style="text-align:center">${pct}% · ${esc(msg)}</p><h3>By difficulty</h3>${['E','T','C'].map(t=>bar(TIER[t],pt[t])).join('')}<h3 style="margin-top:14px">By section</h3>${Object.keys(CATS).map(c=>bar(esc(CATS[c]),ps[c])).join('')}
 <div class="acts"><button class="btn" onclick="showOnly('bad')">Show only my mistakes</button><button class="btn ghost" onclick="showOnly('all')">Show all</button><button class="btn ghost" onclick="start();window.scrollTo({top:0,behavior:'smooth'})">Retake (reshuffle)</button></div></div>`;
 buildKey();$('keyWrap').classList.remove('hide');$('submitRow').classList.add('hide');$('resCard').scrollIntoView({behavior:'smooth',block:'start'});}
function showOnly(m){document.querySelectorAll('.qc').forEach(c=>{const w=c.classList.contains('bad')||c.classList.contains('skip');c.classList.toggle('hide',m==='bad'&&!w);});$('quiz').scrollIntoView({behavior:'smooth'});}
function buildKey(){$('keyBody').innerHTML=view.map((v,n)=>{const q=Q[v.i];return `<tr><td><b>${n+1}</b></td><td>${TIER[q.d]}<br><span style="color:#a8b5d0">${esc(CATS[q.c])}</span></td><td>${esc(q.q)}<div style="margin-top:6px;color:#79e5cb"><b>Answer:</b> ${ctext(q)}</div></td></tr>`;}).join('');}
function revealKey(){buildKey();$('keyWrap').classList.remove('hide');$('keyWrap').scrollIntoView({behavior:'smooth'});}
$('setTitle').textContent=cur.title;$('setSub').textContent=cur.sub;drawTabs();drawFilters();start();
</script>"""

def build_quiz():
    live = [("9a", q9a, "1", "Digital Logic Gates", "🔀"), ("9b", q9b, "2", "Data Representation", "🧮")]
    SETS = []
    for key, mod, num, name, icon in live:
        from helpers2 import check
        check(mod.Q, mod.CATS, 100)
        SETS.append(dict(id=key, label=f"{num}. {name}", title=f"Topic {num}: {name}", icon=icon, sub="100 questions: easy, tricky and complex. Filter by difficulty if you want.", cats=mod.CATS, Q=mod.Q))
    for key, num, name, icon in [("10", "3", "OS Fundamentals", "🪟"), ("11", "4", "OS Installation", "💿"), ("12", "5", "OS Configuration", "🛠️"), ("13", "6", "Topic 6", "➕")]:
        SETS.append(dict(id=key, label=f"{num}. {name}", title=name, icon=icon, sub="", cats={}, Q=[], soon=True))
    body = '''<section class="blk" id="quiz"><h2 class="sec" id="setTitle"></h2><p class="lead" id="setSub"></p><div class="settabs" id="settabs"></div>
<div class="card"><p>Pick a topic, answer the questions, then press Submit to get your score, results by section and difficulty, and the answer key. Every question is tagged <span class="chip tier-E">Easy</span> <span class="chip tier-T">Tricky</span> or <span class="chip tier-C">Complex</span>. Answer choices are shuffled every attempt.</p>
<div class="filters" id="filters"></div><label style="font-size:14px;color:#c3cdea"><input type="checkbox" id="shuf" checked onchange="start()"> Shuffle the question order</label>
<div class="bar" style="margin-top:14px"><i id="pb" style="width:0%"></i></div><p class="lead" style="margin:8px 0 0" id="prog">0 answered</p></div>
<div id="qlist"></div><div class="acts" id="submitRow"><button class="btn" onclick="submitQuiz()">Submit and see my score</button><button class="btn ghost" onclick="revealKey()">Just show the answer key</button><button class="btn ghost" onclick="start()">Reshuffle</button></div></section>
<section class="blk" id="results"></section>
<section class="blk hide" id="keyWrap"><h2 class="sec">📋 Answer key</h2><p class="lead">All answers, in the order they appeared in your quiz.</p><div class="card wide"><table class="key"><tr><th>#</th><th>Level</th><th>Question and answer</th></tr><tbody id="keyBody"></tbody></table></div></section>'''
    html_ = shell("Term 2 Practice Quizzes", body, eyebrow="Term 2 · Practice", h1='Term 2 <span>practice quizzes</span>', desc="100 questions per topic, from easy to complex, with explanations and an answer key.", stats=[("2", "topics ready"), ("200", "questions so far"), ("3", "difficulty levels")], extra_js=QUIZ_JS.replace("__SETS__", json.dumps(SETS)))
    os.makedirs(f"{REPO}/term2quiz", exist_ok=True)
    open(f"{REPO}/term2quiz/index.html", "w", encoding="utf-8").write(html_)

# ================================================================== HOME PAGE: Term 1 | Term 2 switch
def update_hub():
    p = f"{REPO}/index.html"; h = open(p, encoding="utf-8").read()
    if 'id="term2"' in h: return "already updated"
    css = ".termswitch{display:inline-flex;gap:6px;margin:26px 0 4px;padding:5px;border:1px solid #354460;border-radius:999px;background:#141e33b8}.termswitch button{border:0;background:transparent;color:#c3cdea;font:inherit;font-size:14px;font-weight:800;border-radius:999px;padding:10px 24px;cursor:pointer}.termswitch button.on{background:linear-gradient(135deg,var(--accent),var(--violet));color:#10152b}.box.locked{opacity:.5;pointer-events:none;border-style:dashed}.box.locked .go{color:var(--muted)}.sw{text-align:center}"
    h = h.replace("</style>", css + "</style>", 1)
    def box(href, icon, num, title, text, live=True):
        if live: return f'<a class="box" href="{href}"><div class="box-top"><span class="icon" aria-hidden="true">{icon}</span><span class="num">{num}</span></div><h3>{title}</h3><p>{text}</p><span class="go">Open topic →</span></a>'
        return f'<div class="box locked"><div class="box-top"><span class="icon" aria-hidden="true">{icon}</span><span class="num">{num}</span></div><h3>{title}</h3><p>{text}</p><span class="go">Coming soon</span></div>'
    t2 = ('<main id="term2" hidden><section aria-labelledby="t2-heading"><div class="section-head"><h2 id="t2-heading">Term 2 topics</h2><p>Study notes, questions from your slides, practice quizzes and the original slides.</p></div><div class="grid">'
          + box("module9a/index.html", "🔀", "Topic 01", "Digital Logic Gates", "Boolean algebra, gates, truth tables and simplification.")
          + box("module9b/index.html", "🧮", "Topic 02", "Data Representation", "Bits, number systems, conversions, ASCII and Unicode.")
          + box("", "🪟", "Topic 03", "Operating System Fundamentals", "Coming soon.", False)
          + box("", "💿", "Topic 04", "Operating System Installation", "Coming soon.", False)
          + box("", "🛠️", "Topic 05", "Operating System Configuration", "Coming soon.", False)
          + box("", "➕", "Topic 06", "Topic 6", "Coming soon.", False)
          + '</div></section><section class="practice" aria-labelledby="t2p-heading"><div class="section-head"><h2 id="t2p-heading">Test your knowledge</h2><p>100 questions per topic, from easy to complex.</p></div><div class="grid">'
          + f'<a class="box" href="term2quiz/index.html"><div class="box-top"><span class="icon" aria-hidden="true">🎯</span><span class="num">Term 2 practice</span></div><h3>Term 2 Practice Quizzes</h3><p>A 100-question quiz for each topic with easy, tricky and complex questions, scores by section and an answer key.</p><span class="go">Start practice →</span></a>'
          + '</div></section></main>')
    sw = '<div class="sw"><div class="termswitch" role="tablist" aria-label="Choose term"><button id="b1" class="on" role="tab" onclick="showTerm(1)">Term 1</button><button id="b2" role="tab" onclick="showTerm(2)">Term 2</button></div></div>'
    assert "</header>" in h and "<main>" in h and "</main>" in h
    h = h.replace("</header>", "</header>" + sw, 1)
    h = h.replace("<main>", '<main id="term1">', 1)
    h = h.replace("</main>", "</main>" + t2, 1)
    js = '<script>function showTerm(n){document.getElementById("term1").hidden=n!==1;document.getElementById("term2").hidden=n!==2;document.getElementById("b1").classList.toggle("on",n===1);document.getElementById("b2").classList.toggle("on",n===2);try{history.replaceState(null,"",n===2?"#term2":location.pathname)}catch(e){}}if(location.hash==="#term2")showTerm(2);</script>'
    h = h.replace("</body>", js + "</body>", 1)
    open(p, "w", encoding="utf-8").write(h)
    return "hub updated"

if __name__ == "__main__":
    print("9a slides:", build_9a()); print("9b slides:", build_9b()); build_quiz(); print(update_hub())
