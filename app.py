
import streamlit as st

st.set_page_config(
    page_title="Technical Textile Explore & Selector",
    page_icon="🧵",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #183b58);
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background: #00bfa6;
    color: white;
    border-radius: 10px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

materials = {
    "Geotextiles": {
        "Uses": "Road construction, soil stabilization, drainage",
        "Properties": "High strength, filtration, separation",
        "Materials": "Polypropylene, Polyester"
    },
    "Medical Textiles": {
        "Uses": "Surgical gowns, bandages, masks",
        "Properties": "Hygiene, protection, absorbency",
        "Materials": "Cotton, Polyester, Nonwoven"
    },
    "Agro Textiles": {
        "Uses": "Crop covers, shade nets, weed control",
        "Properties": "UV resistance, lightweight",
        "Materials": "Polyethylene, Polypropylene"
    },
    "Protective Textiles": {
        "Uses": "Firefighter suits, safety clothing",
        "Properties": "Heat resistance, flame protection",
        "Materials": "Aramid, FR Cotton"
    },
    "Automotive Textiles": {
        "Uses": "Car seats, airbags, carpets",
        "Properties": "Durability, abrasion resistance",
        "Materials": "Polyester, Nylon"
    },
    "Industrial Textiles": {
        "Uses": "Filters, conveyor belts, ropes",
        "Properties": "Strength, chemical resistance",
        "Materials": "Nylon, Polyester, Glass Fiber"
    },
    "Smart Textiles": {
        "Uses": "Wearable sensors, smart clothing",
        "Properties": "Sensing, conductivity, flexibility",
        "Materials": "Conductive fibers, Smart yarns"
    }
}

st.title("Technical Textile Explore & Selector")
st.subheader("Explore Materials | Compare Fabrics | Smart Selection")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Explore Textiles",
        "Material Selector",
        "Compare Materials",
        "About Project"
    ]
)

if page == "Home":
    st.header("Welcome to Technical Textile Explorer")
    st.write(
        "Discover technical textile categories, their properties "
        "and industrial applications."
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Textile Categories", len(materials))
    col2.metric("Material Explorer", "Available")
    col3.metric("Material Selector", "Available")

    st.subheader("Main Applications")
    st.info("Medical and Healthcare Textiles")
    st.info("Automotive Textiles")
    st.info("Agricultural Textiles")
    st.info("Geotextiles")
    st.info("Protective Textiles")
    st.info("Industrial Textiles")

elif page == "Explore Textiles":
    st.header("Explore Technical Textiles")

    category = st.selectbox(
        "Select Textile Category",
        list(materials.keys())
    )

    data = materials[category]

    st.subheader(category)
    st.write("Applications:", data["Uses"])
    st.write("Properties:", data["Properties"])
    st.write("Common Materials:", data["Materials"])

elif page == "Material Selector":
    st.header("Smart Material Selector")

    applications = {
        "Road Construction": "Geotextiles",
        "Medical Use": "Medical Textiles",
        "Agriculture": "Agro Textiles",
        "Fire Protection": "Protective Textiles",
        "Automotive": "Automotive Textiles",
        "Industrial Filtration": "Industrial Textiles",
        "Wearable Technology": "Smart Textiles"
    }

    application = st.selectbox(
        "Choose Your Application",
        list(applications.keys())
    )

    if st.button("Find Suitable Material"):
        result = applications[application]
        data = materials[result]

        st.success("Recommended Category: " + result)
        st.write("Applications:", data["Uses"])
        st.write("Properties:", data["Properties"])
        st.write("Materials:", data["Materials"])

        st.caption(
            "Educational rule-based recommendation. "
            "Verify engineering requirements before final selection."
        )

elif page == "Compare Materials":
    st.header("Compare Textile Categories")

    col1, col2 = st.columns(2)

    with col1:
        first = st.selectbox(
            "First Category",
            list(materials.keys())
        )

    with col2:
        second = st.selectbox(
            "Second Category",
            list(materials.keys()),
            index=1
        )

    if st.button("Compare Now"):
        col1, col2 = st.columns(2)

        for col, name in [(col1, first), (col2, second)]:
            with col:
                st.subheader(name)
                st.write("Applications:", materials[name]["Uses"])
                st.write("Properties:", materials[name]["Properties"])
                st.write("Materials:", materials[name]["Materials"])

elif page == "About Project":
    st.header("About This Project")

    st.write("""
    Technical Textile Explore & Selector is an educational platform.

    It helps students, researchers and textile professionals
    explore technical textile categories, properties,
    materials and industrial applications.

    The platform includes a rule-based material recommendation
    system and a textile comparison feature.
    """)

st.divider()
st.caption("Technical Textile Explore & Selector | Educational Project")

