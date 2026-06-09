import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="CircleForge",
    page_icon="♻️",
    layout="wide"
)

# =========================
# Circular Lifecycle Engine
# =========================

class DesignCircular:
    def analyze(self, recyclability, modularity, recycled_content):
        score = (
            recyclability * 0.4 +
            modularity * 0.35 +
            recycled_content * 0.25
        )

        recommendations = []

        if recyclability < 70:
            recommendations.append(
                "Increase mono-material components and simplify material separation."
            )

        if modularity < 70:
            recommendations.append(
                "Improve modular architecture for easier repair and upgrades."
            )

        if recycled_content < 50:
            recommendations.append(
                "Increase secondary raw material usage."
            )

        return score, recommendations


class ProdOptimizer:
    def analyze(self, waste_rate, renewable_energy):
        efficiency = (
            (100 - waste_rate) * 0.6 +
            renewable_energy * 0.4
        )

        recommendations = []

        if waste_rate > 15:
            recommendations.append(
                "Reduce scrap generation through process optimization."
            )

        if renewable_energy < 50:
            recommendations.append(
                "Increase renewable electricity sourcing."
            )

        return efficiency, recommendations


class UsageMonitor:
    def analyze(self, service_life, repairability):
        usage_score = (
            service_life * 0.5 +
            repairability * 0.5
        )

        eol_probability = max(
            0,
            min(
                100,
                100 - ((service_life + repairability) / 2)
            )
        )

        return usage_score, eol_probability


class RegenCoordinator:
    def analyze(self, takeback_rate, remanufacturing_rate):
        recovery_score = (
            takeback_rate * 0.45 +
            remanufacturing_rate * 0.55
        )

        return recovery_score


class CircleForge:

    def __init__(self):
        self.design = DesignCircular()
        self.production = ProdOptimizer()
        self.usage = UsageMonitor()
        self.regen = RegenCoordinator()

    def close_loop(
        self,
        product_name,
        recyclability,
        modularity,
        recycled_content,
        waste_rate,
        renewable_energy,
        service_life,
        repairability,
        takeback_rate,
        remanufacturing_rate
    ):

        design_score, design_actions = self.design.analyze(
            recyclability,
            modularity,
            recycled_content
        )

        prod_score, prod_actions = self.production.analyze(
            waste_rate,
            renewable_energy
        )

        usage_score, eol_risk = self.usage.analyze(
            service_life,
            repairability
        )

        regen_score = self.regen.analyze(
            takeback_rate,
            remanufacturing_rate
        )

        circularity_index = (
            design_score * 0.30 +
            prod_score * 0.20 +
            usage_score * 0.20 +
            regen_score * 0.30
        )

        narrative = f"""
### Lifecycle Narrative — {product_name}

**DesignCircular**
- Design optimized for recyclability and modularity.
- Circular design score: {design_score:.1f}

**ProdOptimizer**
- Manufacturing assessed for waste reduction and renewable energy usage.
- Production score: {prod_score:.1f}

**UsageMonitor**
- Product tracked through service life and repairability metrics.
- Usage score: {usage_score:.1f}
- Predicted end-of-life probability: {eol_risk:.1f}%

**RegenCoordinator**
- Recovery pathways evaluated.
- Regeneration score: {regen_score:.1f}

**Circular Outcome**
- Circularity Index: {circularity_index:.1f}/100
- Goal: Near-zero waste and maximum value recovery.
"""

        actions = design_actions + prod_actions

        return {
            "product": product_name,
            "design_score": design_score,
            "production_score": prod_score,
            "usage_score": usage_score,
            "recovery_score": regen_score,
            "eol_risk": eol_risk,
            "circularity_index": circularity_index,
            "actions": actions,
            "narrative": narrative
        }


# =========================
# UI
# =========================

st.title("♻️ CircleForge")
st.subheader(
    "Autonomous Circular Lifecycle Agent for Industrial Products"
)

st.markdown("""
**Mission:** Achieve regenerative manufacturing with near-zero waste,
maximized material reuse, and dynamic value recovery.
""")

with st.sidebar:

    st.header("Product Inputs")

    product_name = st.text_input(
        "Product Family",
        "Industrial Pump Series"
    )

    recyclability = st.slider(
        "Recyclability %",
        0,
        100,
        75
    )

    modularity = st.slider(
        "Modularity %",
        0,
        100,
        70
    )

    recycled_content = st.slider(
        "Recycled Content %",
        0,
        100,
        40
    )

    waste_rate = st.slider(
        "Production Waste %",
        0,
        50,
        12
    )

    renewable_energy = st.slider(
        "Renewable Energy %",
        0,
        100,
        55
    )

    service_life = st.slider(
        "Service Life Score",
        0,
        100,
        80
    )

    repairability = st.slider(
        "Repairability Score",
        0,
        100,
        75
    )

    takeback_rate = st.slider(
        "Take-back Rate %",
        0,
        100,
        60
    )

    remanufacturing_rate = st.slider(
        "Remanufacturing Rate %",
        0,
        100,
        65
    )

run = st.button("Close Loop for Product Family")

if run:

    agent = CircleForge()

    result = agent.close_loop(
        product_name,
        recyclability,
        modularity,
        recycled_content,
        waste_rate,
        renewable_energy,
        service_life,
        repairability,
        takeback_rate,
        remanufacturing_rate
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Circularity Index",
        f"{result['circularity_index']:.1f}"
    )

    col2.metric(
        "EOL Risk",
        f"{result['eol_risk']:.1f}%"
    )

    col3.metric(
        "Recovery Score",
        f"{result['recovery_score']:.1f}"
    )

    col4.metric(
        "Design Score",
        f"{result['design_score']:.1f}"
    )

    st.markdown("---")

    st.markdown(result["narrative"])

    st.markdown("### Recommended Actions")

    if result["actions"]:
        for action in result["actions"]:
            st.write("•", action)
    else:
        st.success(
            "No critical improvements detected."
        )

    chart_df = pd.DataFrame({
        "Category": [
            "Design",
            "Production",
            "Usage",
            "Recovery"
        ],
        "Score": [
            result["design_score"],
            result["production_score"],
            result["usage_score"],
            result["recovery_score"]
        ]
    })

    fig = px.bar(
        chart_df,
        x="Category",
        y="Score",
        title="Circular Lifecycle Performance"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("### Digital Product Passport")

    passport = pd.DataFrame({
        "Attribute": [
            "Product Family",
            "Circularity Index",
            "EOL Risk",
            "Take-back Rate",
            "Remanufacturing Rate"
        ],
        "Value": [
            product_name,
            round(result["circularity_index"], 1),
            round(result["eol_risk"], 1),
            takeback_rate,
            remanufacturing_rate
        ]
    })

    st.dataframe(
        passport,
        use_container_width=True
    )

else:
    st.info(
        "Enter product lifecycle parameters and click 'Close Loop for Product Family'."
    )