import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="Optimal Loading Fallacy",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Data Store from Sources ---
# This dictionary contains the summarised information from the provided sources and our conversation history.
TISSUE_DATA = {
    "Muscle (Maximal Strength)": {
        "optimal": """
        - **Intensity:** Heavy loads, typically **>80-85% of 1-Repetition Maximum (1RM)** [1-4].
        - **Repetitions:** Low repetition range, **1–5 repetitions per set** [1, 3, 4].
        - **Key Driver:** Primarily driven by neural adaptations, such as improved motor unit recruitment and firing rates, which are highly specific to the task of lifting heavy loads [5-8].
        - **Rest:** Longer rest intervals (≥2 minutes) are generally more effective for trained individuals to maximise performance between sets [9].
        """,
        "interference": {
            "Muscle (Hypertrophy)": "This protocol is **sub-optimal for maximising muscle growth** compared to moderate-load, higher-volume training due to lower total work and metabolic stress [2, 10, 11].",
            "Tendon": "While high-magnitude strain is beneficial, the low total volume and time-under-tension may not provide a sufficient stimulus for optimal tendon remodelling and stiffness adaptation [10, 12].",
            "Bone": "Effective for bone, provided the exercises are **weight-bearing** (e.g., squats, deadlifts) which load the axial skeleton. Machine-based strength training would be less effective [13, 14].",
            "MTJ": "Places the MTJ under high tensile forces, but the low volume may be insufficient for optimal adaptation, creating a risk if volume is increased without allowing for tissue recovery [15]."
        }
    },
    "Muscle (Hypertrophy)": {
        "optimal": """
        - **Intensity:** A wide spectrum of loads can be effective, from as low as **30% 1RM upwards** [16-18].
        - **Repetitions:** Can range from low (~6) to very high (30+). The key is the **level of effort** [1, 17].
        - **Key Driver:** Training with a high degree of effort, bringing sets **close to momentary muscular failure** (e.g., low Repetitions in Reserve [RIR]), appears more critical than the specific load used [17, 19-21].
        - **Volume:** There is a dose-response relationship between training volume (sets x reps x load) and hypertrophy [7, 22].
        """,
        "interference": {
            "Muscle (Maximal Strength)": "This approach is **sub-optimal for maximising 1RM strength** compared to training with heavier loads, due to a lack of neural specificity [1, 10, 23].",
            "Tendon": "Creates a **high risk of a muscle-tendon imbalance**. Muscle strength and size can increase much faster than tendon stiffness, leading to excessive tendon strain and increased injury risk [24-27].",
            "Bone": "Often provides a **sub-optimal stimulus for bone density**, especially if the training is machine-based, low-impact, or non-weight-bearing [28-30].",
            "MTJ": "The MTJ is highly vulnerable as it becomes the 'weak link' when rapid muscle growth outpaces the slower adaptation of connective tissues, increasing strain injury risk [15, 31]."
        }
    },
    "Tendon": {
        "optimal": """
        - **Intensity:** High magnitude loads (e.g., **~90% of Maximal Voluntary Contraction**) that generate a tendon strain of **4.5–6.5%** [32-34].
        - **Time/Tempo:** Requires **longer duration contractions** (e.g., ~3 seconds per repetition) to maximise the adaptive stimulus [12, 32].
        - **Type:** **Heavy Slow Resistance (HSR)**, **eccentric exercise**, and **long-duration isometrics** are highly effective modalities for increasing tendon stiffness and promoting remodelling [12, 32, 35, 36].
        - **Key Driver:** Tendons respond primarily to strain magnitude and duration, not just peak force [12, 32].
        """,
        "interference": {
            "Muscle (Maximal Strength)": "This type of training is generally sub-optimal for developing maximal strength due to slower movement speeds and potentially lower loads compared to 1RM-focused training [25].",
            "Muscle (Hypertrophy)": "Induces **slower gains in muscle size** compared to traditional hypertrophy programmes that focus on higher volume and metabolic stress [15, 25].",
            "Bone": "Often **lacks the high-impact component** necessary for optimal bone mineral density adaptation, as movements are slow and controlled [29].",
            "MTJ": "This protocol is beneficial for the MTJ, strengthening the junction. However, the trade-off is the slower rate of muscle adaptation [15, 31]."
        }
    },
    "Bone": {
        "optimal": """
        - **Type:** **High-impact, dynamic, and cyclical loading** is the most effective stimulus. Static loading is not effective for bone adaptation [14, 37-40].
        - **Rate/Speed:** Loads must be applied at a **high rate (rapidly)** to generate the necessary strain rate for an osteogenic response [41].
        - **Variety:** **Odd-impact and multidirectional activities** (e.g., football, tennis) are superior to repetitive, unidirectional movements [13, 42].
        - **Dose:** Very few load cycles are needed if the overload principle is met. **~50 impacts per session, on ≥3 days/week**, is a sufficient stimulus [43, 44].
        - **Key Driver:** Governed by **Wolff's Law**, bone adapts to the specific loads placed upon it through mechanotransduction [45, 46].
        """,
        "interference": {
            "Muscle (Maximal Strength)": "While beneficial for power, this type of loading is **sub-optimal for developing maximal, absolute strength** compared to heavy resistance training.",
            "Muscle (Hypertrophy)": "Provides a **sub-optimal stimulus for muscle hypertrophy** due to lower mechanical tension and shorter time-under-tension compared to traditional resistance training [29].",
            "Tendon": "While plyometrics can increase tendon stiffness, the very short load duration may be **less optimal for deep tendon remodelling** compared to HSR. High impact can also expose an under-prepared tendon to injury [29, 47, 48].",
            "MTJ": "High-impact forces create significant strain at the MTJ. If the junction is not sufficiently adapted, this type of training increases the risk of acute strain injuries [15]."
        }
    },
    "MTJ (Muscle-Tendon Junction)": {
        "optimal": """
        - **Type:** Responds best to tensile forces from **heavy eccentric and resistance training**, which are similar to protocols for tendon health [31, 49].
        - **Intensity:** Moderate-to-high intensity loading is required to stimulate adaptation [47, 50].
        - **Key Driver:** The MTJ adapts to increased tension by enlarging its contact area and reinforcing its structure to improve force transmission and resist strain [51].
        - **Goal:** To ensure the MTJ adapts in sync with the muscle to prevent it from becoming the point of failure.
        """,
        "interference": {
            "Muscle (Maximal Strength)": "Protocols that are optimal for the MTJ (e.g., heavy slow resistance) are **less effective for developing maximal strength** and neural efficiency compared to very heavy, low-rep training [15].",
            "Muscle (Hypertrophy)": "The primary interference is the **risk created by rapid hypertrophy**. An MTJ-focused programme prioritises tissue resilience over maximal muscle growth, leading to slower hypertrophy gains [15].",
            "Tendon": "Loading for the MTJ is highly compatible with loading for the tendon itself. There are minimal interference effects between these two targets.",
            "Bone": "Similar to tendon-focused training, MTJ protocols are often slow and controlled, and therefore **may lack the high-impact stimulus** needed for optimal bone adaptation [29]."
        }
    }
}

# --- App Logic ---
categories = list(TISSUE_DATA.keys())


def get_interference_message(primary_focus, tissue):
    """Return the interference message for a given primary focus and tissue.

    This handles the MTJ naming mismatch between the full category label and the
    abbreviated key used in the underlying data.
    """
    interference = TISSUE_DATA[primary_focus]["interference"]

    if tissue in interference:
        return interference[tissue]

    aliases = {
        "MTJ (Muscle-Tendon Junction)": "MTJ",
        "MTJ": "MTJ (Muscle-Tendon Junction)",
    }
    alias = aliases.get(tissue)
    if alias and alias in interference:
        return interference[alias]

    return "No interference information available for this tissue."


def initialize_state():
    """Initializes session state if it doesn't exist."""
    if 'initialized' not in st.session_state:
        st.session_state.initialized = True
        # Distribute 100% evenly among categories
        initial_value = 100 // len(categories)
        remainder = 100 % len(categories)
        
        for i, cat in enumerate(categories):
            value = initial_value + 1 if i < remainder else initial_value
            st.session_state[cat] = value
            st.session_state[f'old_{cat}'] = value

def adjust_sliders(changed_key):
    """Callback function to adjust other sliders when one is moved."""
    old_value = st.session_state[f'old_{changed_key}']
    new_value = st.session_state[changed_key]
    delta = new_value - old_value

    # Identify other keys and their total value
    other_keys = [k for k in categories if k != changed_key]
    
    # Distribute the delta among the other sliders
    # We will distribute the change needed to bring the total back to 100
    current_total = sum(st.session_state[cat] for cat in categories)
    adjustment_needed = 100 - current_total
    
    # Filter for sliders that can be adjusted
    adjustable_sliders = [k for k in other_keys if (adjustment_needed > 0 and st.session_state[k] < 100) or (adjustment_needed < 0 and st.session_state[k] > 0)]
    
    if not adjustable_sliders: # If no sliders can be adjusted, force normalization later
        pass
    else:
        # Distribute adjustment proportionally
        total_adjustable_value = sum(st.session_state[k] for k in adjustable_sliders)
        
        for key in adjustable_sliders:
            if total_adjustable_value > 0:
                proportion = st.session_state[key] / total_adjustable_value
                adjustment = adjustment_needed * proportion
            else: # If all other sliders are 0, distribute evenly
                adjustment = adjustment_needed / len(adjustable_sliders)
                
            st.session_state[key] += adjustment

    # Final normalization step to correct for floating point errors and clamping
    total_sum = sum(st.session_state[cat] for cat in categories)
    if total_sum != 100:
        error = 100 - total_sum
        # Distribute error to the slider that was just changed, if possible
        if 0 <= st.session_state[changed_key] + error <= 100:
            st.session_state[changed_key] += error
        else: # Otherwise, distribute across all
            for key in categories:
                st.session_state[key] *= 100 / total_sum

    # Clamp all values and update 'old' state for next run
    for key in categories:
        st.session_state[key] = max(0, min(100, round(st.session_state[key])))
        st.session_state[f'old_{key}'] = st.session_state[key]
    
    # Final check to ensure sum is exactly 100 after rounding
    final_sum = sum(st.session_state[cat] for cat in categories)
    if final_sum != 100:
        diff = 100 - final_sum
        st.session_state[changed_key] += diff
        st.session_state[changed_key] = max(0, min(100, st.session_state[changed_key]))
        st.session_state[f'old_{changed_key}'] = st.session_state[changed_key]

# --- Main App UI ---

# Initialize the session state
initialize_state()

st.title("Choosing is Losing: The Fallacy of Optimal Loading")
st.markdown("""
This interactive tool demonstrates the trade-offs in resistance training based on the principle that **optimising for one tissue's adaptation can lead to sub-optimal outcomes in others**. 
The total training focus must always sum to 100%. Adjust one slider to see how it impacts the potential focus on other tissues. 

Below the sliders, you'll find a summary of the optimal loading parameters for your **primary focus** and the associated **interference effects** on other tissues, based on the provided scientific literature.
""")

st.divider()

st.subheader("Adjust Training Focus (%)")

cols = st.columns(len(categories))

for i, cat in enumerate(categories):
    with cols[i]:
        st.slider(
            cat,
            min_value=0,
            max_value=100,
            key=cat,
            on_change=adjust_sliders,
            args=(cat,)
        )
        # Display the current percentage below the slider
        st.markdown(f"<h3 style='text-align: center;'>{st.session_state[cat]}%</h3>", unsafe_allow_html=True)


st.divider()

# --- Display Results Based on Sliders ---

# Find the category with the highest value to determine the primary focus
slider_values = {cat: st.session_state[cat] for cat in categories}
primary_focus = max(slider_values, key=slider_values.get)

st.header(f"Primary Focus: {primary_focus}")

with st.expander("**Optimal Loading Parameters for This Focus**", expanded=True):
    st.markdown(TISSUE_DATA[primary_focus]["optimal"])

st.subheader("Interference Effects (The 'Losses') on Other Tissues")

# Get other tissues and create columns for them
other_tissues = [t for t in categories if t != primary_focus]
interference_cols = st.columns(len(other_tissues))

for i, tissue in enumerate(other_tissues):
    with interference_cols[i]:
        st.markdown(f"<h5>On: {tissue}</h5>", unsafe_allow_html=True)
        st.info(get_interference_message(primary_focus, tissue))

st.divider()
st.caption("Disclaimer: This tool is for educational purposes only and is based on a synthesis of the provided source materials. It is not a substitute for professional medical or coaching advice. Always consult with a qualified professional before beginning any new exercise programme.")
