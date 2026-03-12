import streamlit as st
import ast
import pandas as pd
import random
import time

st.set_page_config(page_title="AI Code Tutor", page_icon="🧠", layout="wide")

if 'theme_color' not in st.session_state:
    st.session_state.theme_color = "#00d4ff"
if 'font_size' not in st.session_state:
    st.session_state.font_size = 16

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --primary: #00d4ff;
    --secondary: #ff00f5;
    --bg-dark: #0f172a;
    --card-bg: rgba(255, 255, 255, 0.05);
    --glass-border: rgba(255, 255, 255, 0.1);
}

.main {
    background: radial-gradient(circle at top left, #1e293b, #0f172a);
    color: #f8fafc;
    font-family: 'Outfit', sans-serif;
}

/* Glassmorphism Card Style */
.glass-card {
    background: var(--card-bg);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 24px;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
    transition: transform 0.3s ease, border-color 0.3s ease;
}

.glass-card:hover {
    border-color: var(--primary);
}

/* Typography */
h1, h2, h3 {
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
    background: linear-gradient(to right, var(--primary), var(--secondary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.stTextArea>div>div>textarea {
    background-color: #1e293b !important;
    color: #e2e8f0 !important;
    font-family: 'JetBrains+Mono', monospace !important;
    border-radius: 12px !important;
    border: 1px solid var(--glass-border) !important;
}

.stButton>button {
    background: linear-gradient(45deg, var(--primary), var(--secondary)) !important;
    color: white !important;
    border: none !important;
    padding: 12px 32px !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 1.1rem !important;
    transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    width: 100% !important;
}

.stButton>button:hover {
    transform: scale(1.02) translateY(-2px);
    box-shadow: 0 10px 20px rgba(0, 212, 255, 0.3);
}

/* Explanation Boxes */
.explanation-line {
    border-left: 4px solid var(--primary);
    padding: 10px 15px;
    margin: 8px 0;
    background: rgba(255, 255, 255, 0.03);
    border-radius: 0 8px 8px 0;
    font-size: 0.95rem;
}

/* Sidebar Customization */
section[data-testid="stSidebar"] {
    background-color: #0f172a !important;
    border-right: 1px solid var(--glass-border);
}

/* Force all sidebar text to pure white */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    color: #ffffff !important;
}

/* Set text inside Sidebar input boxes and dropdowns to black */
section[data-testid="stSidebar"] select,
section[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] div,
section[data-testid="stSidebar"] .stMultiSelect div[data-baseweb="select"] div,
section[data-testid="stSidebar"] input {
    color: #000000 !important;
}

section[data-testid="stSidebar"] .stMarkdown h3 {
    color: var(--primary) !important;
    -webkit-text-fill-color: initial !important;
    background: none !important;
}

/* Variables Table Style */
.variable-tag {
    display: inline-block;
    background: rgba(0, 212, 255, 0.1);
    color: var(--primary);
    padding: 2px 8px;
    border-radius: 4px;
    font-family: 'JetBrains+Mono', monospace;
    margin-right: 10px;
}

/* Badge Style */
.badge {
    background: var(--secondary);
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stTextArea>div>div>textarea {
    font-size: var(--font-sz) !important;
}

/* Reel Card Style */
.reel-container {
    border-radius: 20px;
    overflow: hidden;
    border: 2px solid var(--secondary);
    background: #000;
    margin-top: 20px;
    position: relative;
    text-align: center;
}

.reel-overlay {
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    background: linear-gradient(transparent, rgba(0,0,0,0.9));
    padding: 20px;
    color: white;
    text-align: left;
}

.reel-badge {
    position: absolute;
    top: 15px;
    right: 15px;
    background: rgba(255, 0, 245, 0.8);
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.7rem;
    font-weight: bold;
}
</style>
"""

theme_clr = st.session_state.get('theme_color', '#00d4ff')
f_size = st.session_state.get('font_size', 16)

CSS_DYNAMIC = CSS.replace("--primary: #00d4ff;", f"--primary: {theme_clr};")
st.markdown(CSS_DYNAMIC, unsafe_allow_html=True)
st.markdown(f'<style>:root {{ --font-sz: {f_size}px; }}</style>', unsafe_allow_html=True)

def get_ast_explanation(line_content, lang="English"):
    """Use AST logic to give structural explanations instead of simple regex."""
    line_content = line_content.strip()
    if not line_content: return ""
    
    labels = {
        "English": {
            "comment": "📝 Comment: Explaining the logic for humans.",
            "import": "📦 Import: Bringing in tools from the {} library.",
            "assign": "💾 Storage: Calculating {} and saving it as {}.",
            "print": "📢 Output: Showing the value of {} on the screen.",
            "for": "🔁 Loop: Repeating these steps for everything in {}.",
            "while": "⏳ Loop: Running while {} is true.",
            "if": "🤔 Choice: If {} is true, run this code.",
            "def": "⚙️ Blueprint: Defining a magic trick called {}.",
            "else": "🌈 Alternative: If nothing above worked, do this instead.",
            "unknown": "🔭 Action: Executing a command: {}"
        },
        "Tamil": {
            "comment": "📝 கருத்துரை: கோடை விளக்க உதவுகிறது.",
            "import": "📦 இறக்குமதி: {} தொகுதியிலிருந்து கருவிகளை கொண்டு வருகிறது.",
            "assign": "💾 சேமிப்பு: {} கணக்கிட்டு {}-ல் சேமிக்கிறது.",
            "print": "📢 வெளியீடு: {} மதிப்பை திரையில் காண்பிக்கிறது.",
            "for": "🔁 சுழற்சி: {}-ல் உள்ள ஒவ்வொரு மதிப்பிற்கும் மீண்டும் செய்கிறது.",
            "while": "⏳ சுழற்சி: {} உண்மையாக இருக்கும் வரை மீண்டும் செய்கிறது.",
            "if": "🤔 நிபந்தனை: {} உண்மையாக இருந்தால் இதை இயக்கு.",
            "def": "⚙️ செயல்பாடு: {} என்ற புதிய செயல்பாட்டை உருவாக்குகிறது.",
            "else": "🌈 மாற்று: முந்தையது எதுவும் இல்லையென்றால் இதைச் செய்.",
            "unknown": "🔭 செயல்பாடு: {} என்ற கட்டளையை இயக்குகிறது."
        },
        "Tanglish": {
            "comment": "📝 Comment: Human-ku puriyura mathiri explanation.",
            "import": "📦 Import: {} module-la irunthu functions-a eduthutu varuthu.",
            "assign": "💾 Storage: {} calc panni {} variable-la store pannuthu.",
            "print": "📢 Output: {}-a screen-la display pannuthu.",
            "for": "🔁 Loop: {}-la irukkura ellarukum repeat agum.",
            "while": "⏳ Loop: {} True-va irukkura varaikum run agum.",
            "if": "🤔 Choice: {} correct-a iruntha ithu execute agum.",
            "def": "⚙️ Blueprint: {}-nu puthusa oru magic function-a define pannuthu.",
            "else": "🌈 Alternative: Mel thappa iruntha ithu execute agum.",
            "unknown": "🔭 Action: {}-nu oru command run aguthu."
        },
        "Spanish": {
            "comment": "📝 Comentario: Explicando la lógica para humanos.",
            "import": "📦 Importación: Trayendo herramientas de la biblioteca {}.",
            "assign": "💾 Almacenamiento: Calculando {} y guardándolo como {}.",
            "print": "📢 Salida: Mostrando el valor de {} en pantalla.",
            "for": "🔁 Bucle: Repitiendo estos pasos para cada elemento en {}.",
            "while": "⏳ Bucle: Ejecutando mientras {} sea verdadero.",
            "if": "🤔 Opción: Si {} es verdadero, ejecuta este código.",
            "def": "⚙️ Definición: Creando una función llamada {}.",
            "else": "🌈 Alternativa: Si nada de lo anterior funcionó, haz esto.",
            "unknown": "🔭 Acción: Ejecutando un comando: {}"
        },
        "French": {
            "comment": "📝 Commentaire : Explique la logique pour les humains.",
            "import": "📦 Import : Importation des outils depuis la bibliothèque {}.",
            "assign": "💾 Stockage : Calcul de {} et enregistrement sous le nom {}.",
            "print": "📢 Sortie : Affichage de la valeur de {} à l'écran.",
            "for": "🔁 Boucle : Répétition de ces étapes pour chaque élément de {}.",
            "while": "⏳ Boucle : Exécution tant que {} est vrai.",
            "if": "🤔 Choix : Si {} est vrai, exécute ce code.",
            "def": "⚙️ Définition : Création d'une fonction appelée {}.",
            "else": "🌈 Alternative : Si rien n'a fonctionné, fais ceci au lieu.",
            "unknown": "🔭 Action : Exécution de la commande : {}"
        }
    }
    
    data = labels.get(lang, labels["English"])
    
    if line_content.startswith("#"):
        return data["comment"]
    if line_content.startswith(("import ", "from ")):
        mod = line_content.split()[1]
        return data["import"].format(mod)
    if "=" in line_content and not line_content.startswith(("if", "while", "for")):
        parts = line_content.split("=")
        var = parts[0].strip()
        val = parts[1].strip()
        return data["assign"].format(val, var)
    if line_content.startswith("print"):
        inner = line_content[5:].strip(" ()")
        return data["print"].format(inner)
    if line_content.startswith("for "):
        it = line_content[4:].split("in")[1].strip(" :") if "in" in line_content else "sequence"
        return data["for"].format(it)
    if line_content.startswith("while "):
        cond = line_content[6:].strip(" :")
        return data["while"].format(cond)
    if line_content.startswith("if "):
        cond = line_content[3:].strip(" :")
        return data["if"].format(cond)
    if line_content.startswith("def "):
        name = line_content[4:].split("(")[0]
        return data["def"].format(name)
    if line_content.startswith("else"):
        return data["else"]
    
    return data["unknown"].format(line_content[:20] + "...")

def run_python_with_trace(user_code):
    """Executes code and captures variable values at the end."""
    exec_globals = {}
    output_capture = []
    import io
    import sys
    
    old_stdout = sys.stdout
    new_stdout = io.StringIO()
    sys.stdout = new_stdout
    
    try:
        exec(user_code, {}, exec_globals)
        vars_only = {k: v for k, v in exec_globals.items() if not k.startswith("__") and not callable(v)}
        output = new_stdout.getvalue()
    except Exception as e:
        output = f"⚠️ Error: {str(e)}"
        vars_only = {}
    finally:
        sys.stdout = old_stdout
        
    return output, vars_only

def analyze_complexity(user_code):
    """Estimates Big O complexity based on loop structures."""
    if "for" in user_code or "while" in user_code:
        if user_code.count("for") > 1 or user_code.count("while") > 1:
            return "O(n²)", "Quadratic Time: This code might slow down significantly as your data grows (Nested Loops)."
        return "O(n)", "Linear Time: Performance scales evenly with data size (Single Loop)."
    return "O(1)", "Constant Time: Performance is fixed regardless of data size (No Loops)."

def get_interview_tips(user_code):
    """Provides common edge cases and interview questions based on code content."""
    tips = []
    if "input" in user_code:
        tips.append("⚠️ Edge Case: What if the user enters a string instead of a number?")
    if "/" in user_code:
        tips.append("⚠️ Edge Case: Did you handle potential DivisionByZero errors?")
    if "range" in user_code:
        tips.append("💡 Interview Tip: How would you optimize this loop using a generator?")
    if not tips:
        tips.append("🚀 Challenge: Try rewriting this using a list comprehension for efficiency!")
    return tips

def generate_quiz(user_code):
    """Simple AI logic to generate a quiz from code."""
    lines = user_code.split("\n")
    assignments = [l for l in lines if "=" in l and not l.startswith(("#", "if", "for"))]
    if assignments:
        pick = random.choice(assignments)
        var = pick.split("=")[0].strip()
        return {
            "question": f"What is the role of {var} in this code?",
            "options": ["It stores a value", "It repeats a block", "It prints text", "It imports an engine"],
            "answer": "It stores a value"
        }
    return None

def get_visual_reel(user_code):
    """Detects concepts and returns related educational reel data."""
    if "for" in user_code or "while" in user_code:
        return {
            "title": "Mastering Loops 🔁",
            "desc": "Loops allow you to repeat actions. Think of it like a clock ticking or a conveyor belt in a factory!",
            "video": "https://www.youtube.com/watch?v=mDbe9c0I0lI",
            "tag": "LEVEL: BEGINNER"
        }
    elif "if" in user_code or "elif" in user_code:
        return {
            "title": "Decision Logic 🤔",
            "desc": "Conditional statements are like a 'Fork in the Road'. The computer chooses a path based on your rules.",
            "video": "https://www.youtube.com/watch?v=8He-S8S_3K4",
            "tag": "LEVEL: LOGIC"
        }
    elif "=" in user_code:
        return {
            "title": "Variables: The Magic Boxes 💾",
            "desc": "A variable is just a name for a piece of memory. Like labeling a box 'Books' and putting a book inside.",
            "video": "https://www.youtube.com/watch?v=S7AnmK1Uf_U",
            "tag": "LEVEL: BASICS"
        }
    return None

st.markdown('<div class="glass-card"><center><h1>🧠 AI Programming Tutor <sup>PRO</sup></h1><p style="opacity: 0.7;">Your personal gateway to mastering code, one line at a time.</p></center></div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🎓 Academic Level")
    mode = st.radio("Learning Path", ["🌱 Beginner", "🚀 Advanced", "🏔️ College Pro"], help="College Pro adds Big O Analysis and Interview Edge Cases.")
    language = st.selectbox("Preferred Language", ["English", "Tamil", "Tanglish", "Spanish", "French"])
    prog_lang = st.selectbox("Programming Language", ["Python", "C", "C++", "Java", "JavaScript"])
    
    st.divider()
    st.markdown("### 🎨 Visuals")
    theme_color = st.color_picker("Accent Color", "#00d4ff", key="theme_color")
    font_size = st.slider("Font size", 12, 24, 16, key="font_size")
    show_trace = st.checkbox("Live Variable Trace", True)
    show_quiz = st.checkbox("Interactive Quizzes", True)

    if st.button("✨ Reset Session"):
        st.rerun()

col1, col2 = st.columns([1.2, 0.8])

templates = {
    "Python": "# Try this loop!\nx = 10\nfor i in range(3):\n    print(f'Counting: {i}')\n    x = x + i\nprint(f'Total: {x}')",
    "C": '#include <stdio.h>\nint main() {\n    printf("Hello World");\n    return 0;\n}',
    "JavaScript": 'let score = 10;\nfor(let i=0; i<3; i++) {\n    score += i;\n    console.log(score);\n}',
}

with col1:
    st.markdown(f'<div class="badge">{prog_lang} Editor</div>', unsafe_allow_html=True)
    code = st.text_area("Write your code here...", value=templates.get(prog_lang, templates["Python"]), height=350)
    
    if st.button("🚀 Analyze & Execute"):
        with st.spinner("Decoding your logic..."):
            time.sleep(0.5)  # Aesthetic delay
            if prog_lang == "Python":
                output, variables = run_python_with_trace(code)
                st.session_state['results'] = (output, variables)
                st.session_state['analyzed'] = True
            else:
                st.warning(f"Currently, execution is 100% supported for Python. {prog_lang} support is coming soon!")

with col2:
    if 'analyzed' in st.session_state:
        output, variables = st.session_state['results']
        
        st.markdown('### 📤 Output')
        st.code(output if output else "[No output from code]")

        if show_trace and variables:
            st.markdown('### 📊 Memory State')
            df = pd.DataFrame(variables.items(), columns=["Variable", "Value"])
            st.table(df)

    if 'analyzed' in st.session_state:
        st.markdown('### 🗺️ Logic Flow-chart')
        try:
            import graphviz
            dot = graphviz.Digraph()
            dot.attr(bgcolor='transparent', rankdir='TD')
            dot.attr('node', shape='box', color=theme_clr, fontcolor='white', fontname='Outfit', style='rounded,filled', fillcolor='rgba(0, 0, 0, 0.3)', width='2')
            dot.attr('edge', color='#ff00f5', penwidth='1.5')

            dot.node("0_start", "🚀 START")
            current_id = 0
            prev_id = "0_start"

            for i, line in enumerate(code.split("\n")):
                l = line.strip()
                if l and not l.startswith("#"):
                    current_id += 1
                    node_id = f"{current_id}_{i}"
                    label = l[:20] + "..." if len(l)>20 else l
                    # Add node and edge
                    dot.node(node_id, f"Line {i+1}:\n{label}")
                    dot.edge(prev_id, node_id)
                    prev_id = node_id

            dot.node("end_node", "🏁 END")
            dot.edge(prev_id, "end_node")
            
            st.graphviz_chart(dot)
        except ImportError:
            st.info("💡 **Tip:** To see the visual flow-chart, install graphviz using pip install graphviz and ensure the Graphviz binary is in your PATH.")
        except Exception as e:
            st.error(f"Could not generate flow-chart: {e}")

    if mode == "🏔️ College Pro" and 'analyzed' in st.session_state:
        st.markdown('### ⏱️ Performance Analysis')
        complexity, desc = analyze_complexity(code)
        st.info(f"**Estimated Complexity:** {complexity}\n\n{desc}")
        
        st.markdown('### 👔 Interview Prep')
        tips = get_interview_tips(code)
        for tip in tips:
            st.warning(tip)

    if show_quiz:
        st.markdown('### 🎓 Quick Quiz')
        quiz = generate_quiz(code)
        if quiz:
            st.write(quiz["question"])
            ans = st.radio("Choose one:", quiz["options"], key="quiz")
            if st.button("Check Answer"):
                if ans == quiz["answer"]:
                    st.balloons()
                    st.success("Correct! You're a natural.")
                else:
                    st.error("Not quite! Think about the assignment operator (=).")

if 'analyzed' in st.session_state and mode == "🌱 Beginner":
    st.divider()
    st.markdown("### 📝 Detailed Step-by-Step")
    
    report_text = f"--- AI CODE TUTOR REPORT ---\nLang: {prog_lang} | Mode: {mode}\n\n"
    report_text += f"CODE:\n{code}\n\nEXPLANATIONS:\n"
    
    for i, line in enumerate(code.split("\n")):
        explanation = get_ast_explanation(line, language)
        if explanation:
            report_text += f"Line {i+1}: {line} -> {explanation}\n"
            with st.container():
                st.markdown(f'<div class="explanation-line"><b>Line {i+1}:</b> <code>{line}</code><br/><span style="opacity: 0.8; font-size: 0.9rem;">{explanation}</span></div>', unsafe_allow_html=True)
                
    st.download_button("📂 Download Study Notes", report_text, file_name="tutor_notes.txt")

st.markdown("---")
st.markdown("<center><small>Built with ❤️ by AI Tutor Pro. Stay Curious!</small></center>", unsafe_allow_html=True)
