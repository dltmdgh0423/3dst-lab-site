"""Public-facing lab content, adapted from the official 3DST website."""

RESEARCH = [
    {
        "id": "stellarator",
        "title": "Stellarator Optimization & Analysis",
        "summary": "Optimize three-dimensional magnetic configurations and coils, then test how well they confine plasma.",
        "description": (
            "We design stellarators that can access multiple optimized equilibria, allowing direct comparisons "
            "between different magnetic configurations. Our work connects boundary and coil optimization with "
            "stability analysis, nonlinear magnetohydrodynamics (MHD), neoclassical transport, and 3D beam tracing."
        ),
        "topics": ["Quasi-symmetry", "3D equilibrium", "Coil optimization", "Neoclassical transport"],
        "source": "https://3dst.snu.ac.kr/research/stellarator/",
    },
    {
        "id": "3d-physics",
        "title": "3D Plasma Physics",
        "summary": "Investigate how non-axisymmetric fields change plasma equilibrium, stability, and transport.",
        "description": (
            "We combine modeling and experimental analysis to diagnose intrinsic error fields and study "
            "the plasma response to applied magnetic perturbations. We use tools such as M3D-C1 to examine "
            "field penetration and magnetic island formation, and optimize 3D coils for controlling MHD activity."
        ),
        "topics": ["Error fields", "Resonant magnetic perturbations", "Magnetic islands", "3D MHD"],
        "source": "https://3dst.snu.ac.kr/3d-physics/",
    },
    {
        "id": "reactor-design",
        "title": "Fusion Reactor Design",
        "summary": "Connect plasma physics with engineering design through integrated modeling and experimental data.",
        "description": (
            "We develop automated analysis for the Versatile Experiment Spherical Torus (VEST) and use "
            "free-boundary equilibrium calculations to study compact tokamaks. We also apply system-level "
            "modeling, including FUSE, to inform the design of future fusion devices such as K-DEMO."
        ),
        "topics": ["Integrated modeling", "Spherical tokamaks", "VEST", "K-DEMO"],
        "source": "https://3dst.snu.ac.kr/fusion-reactor-design/",
    },
    {
        "id": "tokamak",
        "title": "Tokamak Stability & Disruption",
        "summary": "Study the instabilities that limit tokamak operation and the physics that can inform disruption mitigation.",
        "description": (
            "We examine ideal MHD, tearing modes, and kinetic stabilization in plasmas with positive and "
            "negative triangularity. We also model runaway electrons, vertical displacement events, "
            "and their interaction with 3D resonant magnetic fields."
        ),
        "topics": ["MHD stability", "Runaway electrons", "Vertical displacement", "Disruption mitigation"],
        "source": "https://3dst.snu.ac.kr/tokamak_stability_disruption/",
    },
]

PROFESSOR = {
    "name": "Jong-Kyu Park",
    "affiliation": "Department of Nuclear Engineering, Seoul National University",
    "bio": (
        "Jong-Kyu Park studies magnetic confinement fusion, with a focus on three-dimensional plasma physics, "
        "neoclassical transport, and the optimization of tokamaks and stellarators. His work develops theory "
        "and computational models for understanding how 3D magnetic fields shape plasma behavior. "
        "He earned his Ph.D. in Astrophysical Sciences from Princeton University and worked at "
        "Princeton Plasma Physics Laboratory before joining Seoul National University."
    ),
    "education": [
        ("Ph.D. in Astrophysical Sciences", "Princeton University", "2009"),
        ("M.S. in Nuclear Engineering", "Seoul National University", "2002"),
        ("B.S. in Nuclear Engineering", "Seoul National University", "2000"),
    ],
    "email": "jkpark@snu.ac.kr",
    "source": "https://3dst.snu.ac.kr/professor/",
}

# Group labels follow the public lab roster. A member or alumnus may add a photo filename.
PEOPLE_GROUPS = [
    {
        "title": "Postdoctoral researchers",
        "people": [
            {"name": "Yeongsun Lee", "interest": "Runaway electrons and resonant layer response"},
        ],
    },
    {
        "title": "Ph.D. program",
        "people": [
            {"name": "Hong-Sik Yun", "interest": "3D MHD, IMAS, and spherical tokamaks"},
            {"name": "Seahyun Jo", "interest": "MHD and computational physics"},
            {"name": "Sungjun Han", "interest": "Transport in KSTAR with 3D field perturbations"},
            {"name": "Jaebeom Cho", "interest": "Tokamak equilibrium and reactor design"},
            {"name": "Junyoung Jang", "interest": "3D plasma instabilities"},
            {"name": "Seungho Lee", "interest": "Stellarator neoclassical transport"},
        ],
    },
    {
        "title": "M.S. program",
        "people": [
            {"name": "Gwang-Geun Seo", "interest": "3D MHD, error field correction, and commercial fusion"},
            {"name": "Jaemyoung Lee", "interest": "Resistive instabilities"},
            {"name": "Hyun-Su Kim", "interest": "Vertical displacement and runaway current during disruptions"},
            {"name": "Jungbien Moon", "interest": "Plasma guiding-center simulation"},
            {"name": "Tchanou Park", "interest": "3D beam tracing and wave–particle interactions"},
            {"name": "Jonghyeon Ko", "interest": "Flexible stellarator configurations and coil design"},
        ],
    },
    {
        "title": "Undergraduate researchers",
        "people": [
            {"name": "Gwangmin Koh", "interest": "Stellarator–tokamak hybrids and coil optimization"},
            {"name": "Jaehyun Kwak", "interest": "Tearing mode instabilities"},
            {"name": "Yeram Kwon", "interest": "Computational plasma physics and stellarator optimization"},
            {"name": "Dokyung Kim", "interest": "MHD and computational physics"},
        ],
    },
]

ALUMNI = [
    {
        "name": "Taegeun Jeong",
        "role": "M.S., 2026 · Ph.D. student at the University of Wisconsin–Madison",
        "interest": "M.S. thesis on a flexible stellarator with multiple optimized equilibria",
    },
]

NEWS = [
    {
        "date": "2025-09-26",
        "title": "Seungho Lee wins a Best Poster Award at AAPPS-DPP",
        "summary": "The award was presented at the AAPPS-DPP conference in Fukuoka, Japan.",
        "source": "https://3dst.snu.ac.kr/news/",
    },
    {
        "date": "2025-09-22",
        "title": "Yeongsun Lee receives the Kunioki Mima U30 Award",
        "summary": "AAPPS-DPP recognized Dr. Lee in the magnetic fusion category in Fukuoka, Japan.",
        "source": "https://3dst.snu.ac.kr/news/",
    },
    {
        "date": "2025-07-04",
        "title": "Hong-Sik Yun wins Best Poster Award at the ITER School",
        "summary": "The poster was recognized at the 2025 ITER School.",
        "source": "https://3dst.snu.ac.kr/news/",
    },
    {
        "date": "2025-06-13",
        "title": "Seungho Lee wins a Best Poster Award at IFPC",
        "summary": "The fourth International Fusion and Plasma Conference was held in Daejeon, South Korea.",
        "source": "https://3dst.snu.ac.kr/news/",
    },
    {
        "date": "2025-06-10",
        "title": "Jong-Kyu Park receives an Award of Appreciation at IFPC",
        "summary": "Professor Park was recognized at the fourth IFPC in Daejeon, South Korea.",
        "source": "https://3dst.snu.ac.kr/news/",
    },
]

PUBLICATIONS = [
    {
        "title": "Revised error field assessment in KSTAR with profile diagnostics of resonant field penetration",
        "authors": "Gwang-Geun Seo, Seongjun Han, J. Kim, Yeongsun Lee, S. M. Yang, J. W. Juhn, and Jong-Kyu Park",
        "year": "2026",
        "journal": "Nuclear Fusion",
        "source": "https://doi.org/10.1088/1741-4326/aeac69",
    },
    {
        "title": "Robustness of quasi-symmetry along parametric boundary variation",
        "authors": "T. Jeong, J. Jang, D. Panici, R. Gaur, H. Liu, R. Conlin, C. Zhu, E. Kolemen, and J.-K. Park",
        "year": "2025",
        "journal": "Plasma Physics and Controlled Fusion",
        "source": "https://doi.org/10.1088/1361-6587/adf6e1",
    },
    {
        "title": "Developing an IMAS-compatible platform for the university-scale tokamak VEST and its application to operating characteristics analysis",
        "authors": (
            "Hong-Sik Yun, Sunjae Lee, Laurent Jung, Jae-Myoung Lee, Gunwoo Nam, Gwang-Geun Seo, "
            "Jongmin Lee, Y. S. Hwang, Jong-Kyu Park, and the VEST Team"
        ),
        "year": "2025",
        "journal": "Plasma Physics and Controlled Fusion",
        "source": "https://doi.org/10.1088/1361-6587/ae1b6a",
    },
    {
        "title": "Investigation of resonant layer response in electron viscosity regime",
        "authors": "Yeongsun Lee, Jace Waybright, and Jong-Kyu Park",
        "year": "2025",
        "journal": "Physics of Plasmas",
        "source": "https://pubs.aip.org/aip/pop/article/32/9/094501/3363941/Investigation-of-resonant-layer-response-in",
    },
]
