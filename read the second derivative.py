import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import random

# إعدادات الصفحة
st.set_page_config(layout="wide", page_title="Calculus Quiz: Concavity & Inflection")

# --- تنسيق CSS لدعم العربية والإنجليزية والمعادلات ---
st.markdown("""
<style>
    .big-font { font-size: 20px !important; }
    .rtl { direction: rtl; text-align: right; font-family: 'Arial'; font-size: 18px; margin-bottom: 10px;}
    .ltr { direction: ltr; text-align: left; font-family: 'Arial'; font-size: 18px; margin-bottom: 10px;}
    .stRadio label { font-size: 18px !important; font-weight: bold; }
    div[data-testid="stMarkdownContainer"] p { font-size: 18px; }
</style>
""", unsafe_allow_html=True)

# --- مولد الأسئلة الجبرية (معادلات) ---
def generate_algebraic_question():
    x = sp.symbols('x')
    
    # نختار جذوراً بسيطة للمشتقة الثانية (نقاط الانقلاب)
    # لضمان سهولة الحل ذهنياً أو بالورقة والقلم
    r1 = random.randint(-3, 3)
    r2 = r1 + random.choice([-2, -1, 1, 2]) # نضمن اختلاف الجذرين
    
    # f''(x) = k * (x - r1) * (x - r2)
    k = random.choice([-3, -1, 1, 3]) # معامل للتنوع (موجب/سالب)
    f_double_prime = k * (x - r1) * (x - r2)
    
    # f'(x) بالتكامل
    f_prime = sp.integrate(f_double_prime, x)
    # نضيف ثابتاً عشوائياً للمشتقة (لا يؤثر على التقعر)
    f_prime = f_prime + random.randint(-5, 5)
    
    # تحويل المعادلة لصيغة LaTeX
    latex_eq = sp.latex(f_prime)
    
    # إعداد السؤال: نعطي f'(x) ونسأل عن نقاط الانقلاب
    # نقاط الانقلاب هي أصفار f''(x)
    correct_roots = sorted([r1, r2])
    
    # النصوص
    q_en = r"Given the derivative function above, determine the $x$-coordinates of the **inflection points** of $f$."
    q_ar = r"بالاعتماد على دالة المشتقة الموضحة أعلاه، حدد الإحداثيات السينية لجميع **نقاط الانقلاب** للدالة $f$."
    
    # الإجابة الصحيحة
    ans_correct = f"$x = {correct_roots[0]}, x = {correct_roots[1]}$"
    
    # مشتتات
    # 1. عكس الإشارة
    w1 = f"$x = {-correct_roots[0]}, x = {-correct_roots[1]}$"
    # 2. خطأ في الحساب (إزاحة)
    w2 = f"$x = {correct_roots[0]-1}, x = {correct_roots[1]+1}$"
    # 3. فترات (لإرباك الطالب)
    w3 = f"$({correct_roots[0]}, {correct_roots[1]})$"
    
    return "algebraic", latex_eq, q_ar, q_en, ans_correct, [w1, w2, w3]

# --- مولد الأسئلة البيانية (رسومات) ---
def generate_graph_question():
    # تنويع نوع الدالة المرسومة: هل هي f' (درجة 3) أم f'' (درجة 2)؟
    graph_type = random.choice(['f_prime', 'f_double_prime'])
    
    if graph_type == 'f_prime':
        # رسم f'(x) والسؤال عن نقاط الانقلاب (القمم والقيعان)
        # نختار مواقع القمم (x) بدقة
        peak1 = random.choice([-2, -1.5, -1, -0.5])
        peak2 = random.choice([0.5, 1, 1.5, 2])
        coefficient = random.choice([1, -1]) # قلب الرسمة
        
        # بناء الدالة عددياً
        # f'(x) تكامل لـ (x-p1)(x-p2)
        def func(x_val):
            return coefficient * ((x_val**3)/3 - (peak1+peak2)*(x_val**2)/2 + peak1*peak2*x_val)
        
        x_vals = np.linspace(-3.2, 3.2, 400)
        y_vals = func(x_vals)
        label = "f'(x)"
        
        correct_ans = sorted([peak1, peak2])
        ans_str = f"$x = {correct_ans[0]}, x = {correct_ans[1]}$"
        
        # نصوص السؤال
        q_en = r"Use the graph of $y = f'(x)$ to determine the $x$-coordinates of the **inflection points** of $f$."
        q_ar = r"استخدم الرسم البياني للدالة $y = f'(x)$ لتحديد الإحداثيات السينية **لنقاط الانقلاب** للدالة $f$."
        
        # مشتتات
        w1 = f"$x = {-correct_ans[0]}, x = {-correct_ans[1]}$" # عكس الإشارة
        w2 = f"$x = {correct_ans[0]}, x = {correct_ans[1]+1}$" # خطأ جزئي
        w3 = f"$( {correct_ans[0]}, {correct_ans[1]} )$" # فترة
        
    else:
        # رسم f''(x) والسؤال عن فترات التقعر
        root1 = random.choice([-2, -1])
        root2 = random.choice([1, 2])
        a = random.choice([0.5, -0.5]) # فتحة للأعلى أو الأسفل (تنوع الشكل)
        
        def func(x_val):
            return a * (x_val - root1) * (x_val - root2)
            
        x_vals = np.linspace(-3.2, 3.2, 400)
        y_vals = func(x_vals)
        label = "f''(x)"
        
        # السؤال عن التقعر لأعلى أو لأسفل عشوائياً
        ask_up = random.choice([True, False])
        
        if ask_up:
            q_en = r"Use the graph of $y = f''(x)$ to determine the intervals where $f$ is **Concave Up**."
            q_ar = r"استخدم الرسم البياني للدالة $y = f''(x)$ لتحديد الفترات التي تكون فيها الدالة $f$ **مقعرة لأعلى**."
            # مقعرة لأعلى = f'' موجبة
            if a > 0: # مفتوح لأعلى (الموجب في الأطراف)
                ans_str = f"$(-\\infty, {root1}) \cup ({root2}, \\infty)$"
                w_main = f"$({root1}, {root2})$"
            else: # مفتوح لأسفل (الموجب في المنتصف)
                ans_str = f"$({root1}, {root2})$"
                w_main = f"$(-\\infty, {root1}) \cup ({root2}, \\infty)$"
        else:
            q_en = r"Use the graph of $y = f''(x)$ to determine the intervals where $f$ is **Concave Down**."
            q_ar = r"استخدم الرسم البياني للدالة $y = f''(x)$ لتحديد الفترات التي تكون فيها الدالة $f$ **مقعرة لأسفل**."
            # مقعرة لأسفل = f'' سالبة
            if a > 0: # مفتوح لأعلى (السالب في المنتصف)
                ans_str = f"$({root1}, {root2})$"
                w_main = f"$(-\\infty, {root1}) \cup ({root2}, \\infty)$"
            else: # مفتوح لأسفل (السالب في الأطراف)
                ans_str = f"$(-\\infty, {root1}) \cup ({root2}, \\infty)$"
                w_main = f"$({root1}, {root2})$"

        w1 = w_main
        w2 = f"$(-\\infty, {root1})$"
        w3 = f"$({root2}, \\infty)$"

    return "graph", (x_vals, y_vals, label), q_ar, q_en, ans_str, [w1, w2, w3]

# --- دالة الرسم النظيف ---
def plot_graph(x, y, label):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, y, color='#1f77b4', linewidth=2.5, label=f"${label}$")
    
    # محاور في المنتصف
    ax.spines['left'].set_position('zero')
    ax.spines['bottom'].set_position('zero')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)
    
    # الشبكة
    ax.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.6)
    ax.xaxis.set_major_locator(plt.MultipleLocator(1))
    ax.yaxis.set_major_locator(plt.MultipleLocator(1))
    
    ax.set_xlabel('$x$', loc='right', fontsize=12)
    ax.set_ylabel('$y$', loc='top', rotation=0, fontsize=12)
    
    # كتابة اسم الدالة في زاوية واضحة
    ax.legend(loc='upper right', fontsize=12, frameon=False)
    
    return fig

# --- واجهة التطبيق ---

st.title("Calculus Quiz Generator | Mr. Ibrahim Eldabour")

if 'q_data' not in st.session_state:
    # نبدأ بسؤال عشوائي
    if random.random() > 0.5:
        st.session_state['q_data'] = generate_graph_question()
    else:
        st.session_state['q_data'] = generate_algebraic_question()

# أزرار التحكم
col_nav1, col_nav2 = st.columns([1, 1])
with col_nav1:
    if st.button("New Graphical Question / سؤال بياني جديد"):
        st.session_state['q_data'] = generate_graph_question()
        st.rerun()
with col_nav2:
    if st.button("New Algebraic Question / سؤال جبري جديد"):
        st.session_state['q_data'] = generate_algebraic_question()
        st.rerun()

# استخراج البيانات
q_type, data, q_ar, q_en, ans_correct, wrongs = st.session_state['q_data']

# --- عرض السؤال ---
st.markdown("---")

# 1. رأس السؤال (نصوص)
col_en, col_ar = st.columns(2)
with col_en:
    st.markdown(f'<div class="ltr"><b>Question:</b><br>{q_en}</div>', unsafe_allow_html=True)
with col_ar:
    st.markdown(f'<div class="rtl"><b>السؤال:</b><br>{q_ar}</div>', unsafe_allow_html=True)

# 2. العنصر المرئي (رسمة أو معادلة)
st.write("") # مسافة
if q_type == "graph":
    # عرض الرسم
    x_val, y_val, lbl = data
    fig = plot_graph(x_val, y_val, lbl)
    st.pyplot(fig, use_container_width=False) # عرض مركزي
elif q_type == "algebraic":
    # عرض المعادلة بصيغة MathJax كبيرة وواضحة
    st.markdown("##### Consider the derivative function:")
    st.latex(r"f'(x) = " + data)

# 3. الاختيارات
st.markdown("---")
st.subheader("Choose the correct answer / اختر الإجابة الصحيحة:")

options = [ans_correct] + wrongs
random.shuffle(options)

# استخدام فورم لمنع إعادة التحميل المباشر
with st.form("quiz_form"):
    choice = st.radio("", options, index=None)
    submitted = st.form_submit_button("Submit Answer / تحقق من الحل")
    
    if submitted:
        if choice == ans_correct:
            st.success("✅ Correct! إجابة صحيحة")
            st.balloons()
        elif choice:
            st.error("❌ Incorrect. حاول مرة أخرى")
            # يمكن إضافة شرح هنا إذا أردت
        else:
            st.warning("Please choose an answer.")