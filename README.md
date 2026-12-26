# Mechanical Coupling Topology and UHV Brazing Geometry

This component implements the geometric modeling and 2D cross-sectional visualization of the **mechanical coupling topology and ultra-high vacuum (UHV) brazing joints** for external feedthroughs. It evaluates coaxial cathode shielding, eccentric hollow Morin anode support mounting, concave brazing meniscus fillets, and interior Faraday cavity clearance under high-voltage conditions.

## 📊 Visual Output

The script renders a high-resolution (300 DPI) 2D cross-sectional technical schematic ($\_\Figure S. III. 8$) detailing the electrode assembly and feedthrough interfaces:
* **Divergent Rogowski Nozzle Cathode (0 V):** Profiles the longitudinal span ($L_{\mathrm{nozzle}} = 15.0\ \mathrm{mm}$) from the throat radius ($r = 0.932\ \mathrm{mm}$) to the rear plane ($z = -15.0\ \mathrm{mm}$), highlighting the coaxial shielded brazed joint.
* **Asymmetric Hollow Morin Anode (+50.0 kV):** Maps the variational contour ($a_{\mathrm{anode}} = 10.0\ \mathrm{mm}$) across the inter-electrode gap ($d = 1.6315\ \mathrm{mm}$), anchoring the focal apex $P$ ($r_{\mathrm{ori}} = 0.2154\ \mathrm{mm}$, $E_{\mathrm{peak}} = 0.5\ \mathrm{TV/m}$) and showing the eccentric rear shoulder joint that preserves an unobstructed Faraday cavity.
* **UHV Feedthrough Stems & Brazing Fillets:** Depicts the tungsten support rods ($\varnothing = 1.70\ \mathrm{mm}$) and concave brazing meniscus geometry ($r_{\mathrm{fillet}} = 0.45\ \mathrm{mm}$) seated flush at the exact joint intersections.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes the parametric Rogowski nozzle flare alongside the asymmetric Morin profile boundary via $r_{\mathrm{asym}} = \sqrt{a^{4/3} \cdot x^{2/3} - x^2}$, solving numerically for the exact radial intersections of the eccentric upper support stem ($r_{\mathrm{rod\_center}} = 2.65\ \mathrm{mm}$).
* **Core Dependencies:** `numpy`, `matplotlib` (utilizing `matplotlib.patches` for brazing meniscus wedges).
* **Execution Paradigm:** Generates a publication-ready vector-styled raster figure at 300 DPI using standard `matplotlib.pyplot` rendering.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```

2. Run the computational script:
   ```bash
   python uhv_brazing_mechanical_coupling.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
