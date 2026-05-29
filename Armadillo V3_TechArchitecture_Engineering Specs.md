# Project Armadillo V3: Master Technical Architecture & Engineering Specifications
**Document Status:** Approved / Authoritative Source of Truth
**Target Standards:** CPSC 16 CFR 1203, EN 1078, ASTM F1492 Oblique Impact Criteria
**Target Unit Cost Baseline (COGS):** < $44.00 (70%+ Gross Margin Target)

---

## 1. Exoskeleton & Carapace Geometry
The outer shell utilizes an open-face, high-coverage urban skate profile providing a completely unobstructed peripheral field of view of $\ge 105^\circ$ relative to the midsagittal plane. Protection geometry features an array of overlapping, tapered polycarbonate (PC) scales engineered for a concentric cylindrical rolling mechanism on a single lateral transverse axis ($X$-axis).

### 1.1 Overlap Parameterization
* **Overlap Zone Ratio:** Exactly 30% of the trailing edge of each crown segment tucks beneath the leading edge of the subsequent rear segment.
* **Dimensional Depth:** For a baseline mid-crown scale depth of 45 mm, the physical structural overlap is precisely 13.5 mm. 
* **Kinetic State-Change:** Under non-impact conditions, segments slide smoothly to facilitate retraction down to a stowed compact cylindrical form factor (62% volume recoil). Upon dynamic impact, the overlapping edges lock structurally through mechanical interference, converting the flexible assembly into a rigid, load-distributing arch dome.

---

## 2. Debris-Tolerant Track Architecture & Mechanical Tolerances
To mitigate risk of environmental jamming from urban particulate contamination ($0.2\text{ mm}$ silica sand, grit, moisture), the sliding tracks abandon flat-on-flat plane contact in favor of a dual-regime suspension system.

### 2.1 Track Profile & Egress Design
* **Primary Interface:** Extruded inverted-V (chevron) rails interacting with raised longitudinal ribs on the scale underside, reducing mechanical surface-to-surface contact area by approximately 80%.
* **Self-Locking Jamming Angle ($\theta$):** The top 2 mm of the chevron rail apex transitions to a taper angle of $\theta \le 8.5^\circ$, satisfying the lubrication boundary friction coefficient rule ($\theta \le \tan^{-1}(\mu)$) where $\mu = 0.15$ under worst-case contaminated/sweat conditions.
* **Debris Trenches:** Flanking the rail apex are continuous negative-space relief channels cut $1.0\text{ mm}$ deeper than the sliding plane, allowing particles to fall out of the load line and dump through gravity-fed rear egress slots.

### 2.2 Tolerancing & Suspension Regime
* **Macro-Clearance Gap:** Nominal sliding clearance between carapace segments and tracking rails is set to $0.5\text{ mm} \pm 0.05\text{ mm}$.
* **Suspension Elements:** Co-molded elastomeric Leaf Springs (95A TPU) maintain structural centering and prevent rattle under normal riding and vibrational loads.
* **Impact Transition:** Under dynamic loading ($>60\text{ G}$), the elastomeric leaf springs buckle completely, collapsing the $0.5\text{ mm}$ macro-clearance to zero and engaging the rigid mechanical locking teeth.
* **Active Wiper Seals:** Leading and trailing edges of each carapace segment feature a co-molded, sharp high-durometer TPU lip that actively sweeps dust and water out of the tracking channels during every contraction cycle.

---

## 3. Cantilever Snap-Fit Retention Array
Polycarbonate scales are securely linked to the tracking system using an easily replaceable, high-retention $2 \times 2$ matrix array of snap-fit joints to facilitate sustainable, modular tile replacement business models.

### 3.1 Spatial Arrangement
* **Track Gauge Width:** Parallel track runners are spaced exactly 70 mm apart, center-to-center, mirroring the sagittal midline of the skull.
* **Leading Edge Snaps (Anchors):** Positioned 6 mm behind the scale leading edge, spaced 70 mm apart. Retention faces drafted at exactly $90^\circ$ facing forward to serve as the primary mechanical barrier against front-impact peeling forces.
* **Trailing Edge Snaps (Release Points):** Positioned 35 mm behind the leading edge ($10\text{ mm}$ ahead of the physical trailing edge), spaced 70 mm apart. Retention faces drafted at $90^\circ$ facing inward to manage lateral and rotational shearing loads.

### 3.2 Tool-Actuated Cam-Release
* **Recessed Slot Geometry:** A $2.5\text{ mm}$ deep hidden removal slot is placed directly adjacent to the trailing edge snaps, fully protected and concealed by the 30% scale overlap when the helmet is deployed.
* **Extraction Kinematics:** When the helmet is partially unrolled, the slot is exposed. Inserting a flat tool (e.g., a standard coin) and applying a torsional twist deflects the underlying TPU undercut horizontally by $1.5\text{ mm}$, releasing the $90^\circ$ hook without fatiguing or shearing the polycarbonate tabs.

---

## 4. Kinematic Spline Routing & Core Integration
The internal shock-absorbing structure entirely replaces traditional single-density EPS foam with a 3D-printed, functionally graded auxetic metamaterial core displaying a negative Poisson's ratio ($\nu = -0.42$).

### 4.1 Synclastic Curvature Routing
* **Axis Coupling:** Because the auxetic lattice core contracts side-to-side when compressed front-to-back, the track routing path is not fixed. 
* **Kinematic Spline Anchoring:** The base of the 12 mm wide TPU tracks is anchored directly to the individual parametric vertices of the underlying auxetic mesh nodes. 
* **Dynamic Transition:** During rolling/stowing, the 70 mm track gauge dynamically narrows in CAD simulation and physical execution, preventing mechanical binding, scale clashing, or artificial stress build-up during conversion.

---

## 5. Lateral Enclosure & Unibody Retention
Protection and tension are structurally integrated across the sides and jawline to prevent localized point failures under the mandatory $275\text{ G}$ regulatory threshold.

### 5.1 Temporal (Side) Armor Plates
* **Radial Telescoping Array:** The flat-to-convex side regions of the cranium are protected by a system of three overlapping polycarbonate blades on each side of the head.
* **Pivot Kinematics:** Blades fan out from a unified, reinforced pivot hub located above the acoustic clearance zone. They rotate downward into a nested, stacked configuration when stowed.
* **Box-Beam Structural Bridge:** Upon full deployment, the top edge of the upper temporal blade automatically snaps horizontally into the receiving undercut of the 70 mm crown track using our $90^\circ$ retention profile. This locks the side plates to the top arch, turning lateral side impact forces into a distributed load spread across the entire crown architecture.

### 5.2 Unibody Chin-Strap Integration
* **Continuous Additive Manufacturing:** Bypassing all traditional rivets and glued anchor points, the tracking system, internal shock-absorbing lattice, and chin-strap base are printed as a single, seamless component via Carbon Digital Light Synthesis (DLS) utilizing bio-based Elastomeric EPU 45.
* **Gradient Densification Matrix:** Voxel-by-voxel programming dictates material property mapping:
  * *Tracks & Hubs:* High-density, maximum durometer solid formulation.
  * *Y-Yoke Transition:* Split configuration transforming from solid to a high-tensile cellular web beneath the ear.
  * *Jaw Strap:* Low-density, open auxetic mesh optimizing breathability and absolute tensile structural continuity.
* **Thermal Buckle Encapsulation:** Magnetic Fidlock buckle hardware is inserted into negative-space strap terminal pockets during post-processing. The elastomer is thermally cured to permanently encapsulate the hardware without adhesive dependency.