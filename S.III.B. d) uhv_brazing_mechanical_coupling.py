import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
plt.rcParams['mathtext.fontset'] = 'dejavusans'
plt.rcParams['savefig.dpi'] = 300

# ==============================================================================
# 1. REAL MANUSCRIPT PARAMETERS (mm)
# ==============================================================================
d_gap = 1.6315       # Inter-electrode gap separation (mm)
a_asym = 10.0        # Longitudinal scale of asymmetric Morin anode (10 mm = 1.0 cm)
L_rog = 15.0         # Longitudinal length of divergent Rogowski nozzle (15 mm = 1.5 cm)
r_ori = 0.2154       # Capillary micro-orifice radius (mm)
r_rod = 0.85         # Support rod radius (diameter = 1.70 mm)
r_fillet = 0.45      # Concave UHV brazing meniscus radius (mm)

# ==============================================================================
# 2. ELECTRODE & SUPPORT ROD GEOMETRIES
# ==============================================================================
# A) Divergent Rogowski Nozzle Cathode (-15.0 mm <= z <= 0 mm)
phi_vals = np.linspace(-1.5, 1.35, 300)
x_rog_raw = (phi_vals + np.exp(phi_vals))
# Scale longitudinal coordinate so nozzle spans exactly L_rog = 15.0 mm
x_rog_norm = (x_rog_raw - x_rog_raw[0]) / (x_rog_raw[-1] - x_rog_raw[0])
z_rog = -L_rog * x_rog_norm
# Throat radius at z=0 is r_base = 0.932 mm, flaring smoothly to rear outer radius ~ 3.45 mm
r_rog_raw = (np.pi / 2 + np.exp(phi_vals))
r_rog = 0.932 * (r_rog_raw / r_rog_raw[0])

z_rog_back = np.min(z_rog)  # -15.0 mm
r_rog_back = r_rog[-1]      # ~ 3.45 mm
z_rod_cat = np.linspace(-19.5, z_rog_back, 100)

# B) Asymmetric Hollow Morin Anode (d_gap <= z <= d_gap + 10.0 mm)
x_min_asym = 0.00215
x_asym = np.linspace(x_min_asym, a_asym, 800)
r_asym = np.sqrt(np.maximum(0, (a_asym**(4/3)) * (x_asym**(2/3)) - x_asym**2))
z_asym = x_asym + d_gap

# Exact intersection of eccentric upper support rod with Morin drop-off contour
r_rod_center = 2.65
r_top = r_rod_center + r_rod  # 3.50 mm
r_bot = r_rod_center - r_rod  # 1.80 mm

rear_mask = x_asym > 4.5
z_rear = z_asym[rear_mask]
r_rear = r_asym[rear_mask]

z_int_top = z_rear[np.argmin(np.abs(r_rear - r_top))]
z_int_bot = z_rear[np.argmin(np.abs(r_rear - r_bot))]

z_rod_top = np.linspace(z_int_top, 16.0, 50)
z_rod_bot = np.linspace(z_int_bot, 16.0, 50)

# ==============================================================================
# 3. RENDERING FIGURE S. III. 8
# ==============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(10.5, 5.4), dpi=100)

ax.axhline(0, color='#607d8b', linestyle='-.', linewidth=0.9, zorder=1,
           label='Longitudinal Symmetry Axis ($r = 0$)')

# Cathode body & coaxial rod
ax.fill_between(z_rog, -r_rog, r_rog, color='#cfd8dc', alpha=0.85, zorder=3)
ax.plot(z_rog, r_rog, color='#1d3557', lw=2.2, zorder=4, label='Tungsten Electrodes (W)')
ax.plot(z_rog, -r_rog, color='#1d3557', lw=2.2, zorder=4)
ax.plot([0, 0], [-r_rog[0], r_rog[0]], color='#1d3557', lw=1.8, zorder=4)
ax.plot([z_rog_back, z_rog_back], [-r_rog_back, r_rog_back], color='#1d3557', lw=1.8, zorder=4)

ax.fill_between(z_rod_cat, -r_rod, r_rod, color='#90a4ae', alpha=0.85, zorder=3)
ax.plot(z_rod_cat, np.full_like(z_rod_cat, r_rod), color='#263238', lw=1.6, zorder=4,
        label=r'UHV Feedthrough Stems ($\varnothing = 1.70\ \mathrm{mm}$)')
ax.plot(z_rod_cat, np.full_like(z_rod_cat, -r_rod), color='#263238', lw=1.6, zorder=4)

# Cathode UHV Brazing Fillets (flush against rear plane z = -15.0 mm)
ax.add_patch(patches.Wedge((z_rog_back, r_rod), r_fillet, 90, 180, color='#d84315', zorder=5,
                           label=r'UHV Brazing Meniscus ($r_{\mathrm{fillet}} = 0.45\ \mathrm{mm}$)'))
ax.add_patch(patches.Wedge((z_rog_back, -r_rod), r_fillet, 180, 270, color='#d84315', zorder=5))

# Anode shell & eccentric rear support rod
ax.plot(z_asym, r_asym, color='#1d3557', lw=2.4, zorder=4)
ax.plot(z_asym, -r_asym, color='#1d3557', lw=2.4, zorder=4)
ax.scatter([d_gap, d_gap], [r_ori, -r_ori], color='#6a1b9a', s=35, zorder=6)

rod_poly_z = [z_int_top, 16.0, 16.0, z_int_bot]
rod_poly_r = [r_top, r_top, r_bot, r_bot]
ax.fill(rod_poly_z, rod_poly_r, color='#90a4ae', alpha=0.85, zorder=3)
ax.plot(z_rod_top, np.full_like(z_rod_top, r_top), color='#263238', lw=1.6, zorder=4)
ax.plot(z_rod_bot, np.full_like(z_rod_bot, r_bot), color='#263238', lw=1.6, zorder=4)

# Anode UHV Brazing Fillets (seated flush at exact intersection coordinates)
ax.add_patch(patches.Wedge((z_int_top, r_top), r_fillet, 0, 125, color='#d84315', zorder=5))
ax.add_patch(patches.Wedge((z_int_bot, r_bot), r_fillet, 235, 360, color='#d84315', zorder=5))

# Clean Non-Overlapping Technical Annotations
ax.annotate('Coaxial Shielded\nBrazed Joint\n(0 V Grounded Cathode,\n$z = -15.0\\ \\mathrm{mm}$)',
            xy=(z_rog_back - 0.25, r_rod - 2.0), xytext=(-18.8, -7.0),
            arrowprops=dict(arrowstyle='->', color='#bf360c', lw=1.2),
            fontsize=9, fontweight='bold', color='#bf360c',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.85))

ax.annotate('Focal Apex $P$ ($r_{\\mathrm{ori}} = 0.215\\ \\mathrm{mm}$)\n$E_{\\mathrm{peak}} = 0.5\\ \\mathrm{TV/m}$ at $+50.0\\ \\mathrm{kV}$',
            xy=(d_gap - 0.1, r_ori + 0.05), xytext=(-6.1, 2.3),
            arrowprops=dict(arrowstyle='->', color='#6a1b9a', lw=1.2),
            fontsize=9, fontweight='bold', color='#6a1b9a',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.85))

ax.annotate('Eccentric Rear\nShoulder Joint (+50 kV)\nPreserves Axial Interior\nCavity Clearance',
            xy=(z_int_top + 0.1, r_top + 0.25), xytext=(9.6, 4.9),
            arrowprops=dict(arrowstyle='->', color='#bf360c', lw=1.2),
            fontsize=9, fontweight='bold', color='#bf360c',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.85))

ax.text(6.8, 0.0, 'Hollow Faraday Cavity\n(Unobstructed Interior)',
        fontsize=9, color='#37474f', style='italic', ha='center', va='center')

# Dimension markers (Nozzle = 15 mm, Gap = 1.6315 mm, Anode = 10 mm)
ax.annotate('', xy=(-15.0, -4.3), xytext=(0.0, -4.3),
            arrowprops=dict(arrowstyle='<->', color='#1d3557', lw=1.2))
ax.text(-7.5, -4.9, r'$L_{\mathrm{nozzle}} = 15.0\ \mathrm{mm}$ (1.5 cm)',
        fontsize=9, fontweight='bold', color='#1d3557', ha='center')

# Repositioned Gap dimension marker below nozzle/anode throat
ax.annotate('', xy=(0.0, -5.1), xytext=(d_gap, -5.1),
            arrowprops=dict(arrowstyle='<->', color='#111111', lw=1.2))
ax.text(d_gap / 2, -5.8, f'$d = {d_gap}\\ \\mathrm{{mm}}$',
        fontsize=9, fontweight='bold', ha='center')

ax.annotate('', xy=(d_gap, -6.5), xytext=(d_gap + a_asym, -6.5),
            arrowprops=dict(arrowstyle='<->', color='#1d3557', lw=1.2))
ax.text(d_gap + a_asym / 2, -7.1, r'$a_{\mathrm{anode}} = 10.0\ \mathrm{mm}$ (1.0 cm)',
        fontsize=9, fontweight='bold', color='#1d3557', ha='center')

ax.set_title('Mechanical Coupling Topology and UHV Brazing Geometry for External Feedthroughs',
             fontsize=11, fontweight='bold', pad=10)
ax.set_xlabel('Axial Coordinate $z$ (mm)', fontsize=10, fontweight='bold')
ax.set_ylabel('Radial Coordinate $r$ (mm)', fontsize=10, fontweight='bold')
ax.set_xlim(-19.5, 16.0)
ax.set_ylim(-7.6, 7.0)
ax.set_aspect('equal', adjustable='box') 
ax.grid(True, linestyle='--', alpha=0.5)

# Legend moved to upper-left
ax.legend(loc='upper left', bbox_to_anchor=(0.01, 0.98), fontsize=9.5, framealpha=0.95)

plt.tight_layout()
plt.show()
