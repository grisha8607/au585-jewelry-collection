# Piece 03 • Au585 baguette huggie earrings

Two compact hoop halves, approximately 12.30 mm high, with a 10.56 mm mean diameter and about 8.62 mm clear diameter in the plain area. The front carries a low integral full bezel for a nominal 4.00 × 2.00 mm green baguette; the separate hardware and stone objects are visual envelopes, not included in the STL exports.

- **03-huggies.blend:** closed assembly and open 34° assembly, with separate pin, post, catch, and stone proxies. Millimetre units. Render from the saved camera.
- **03-front-housing-mm.stl** and **03-rear-housing-mm.stl:** one of each per earring, or two of each for the pair. STL has no unit metadata; import at 1 unit = 1 mm. Sprues, process supports and casting compensation have not been added.
- **03-section.svg:** schematic cross-section; geometry is authoritative, not the illustration.
- **mesh-check.json / verify_stl.py:** cast volume and calculated mesh integrity. Blender bevels / Boolean results baked into geometry.

### At the bench
1. Measure the actual stone, especially girdle, diagonal and pavilion depth. Trial bezel recess approx. 4.11 × 2.11 mm; pavilion relief approx. 3.54 × 1.53 mm. The resulting straight bearing ledges are nominally 0.285–0.290 mm per side before finishing. The outer bezel block is approximately 4.90 × 2.95 mm; measure all corners after finishing. Finish-cut the bearing, protect stone ends, confirm sufficient burnishable upper walls, and adjust as needed instead of pressing the stone into the printed recess.
2. Trial fit the lower 3-knuckle joint; the centre lug is 0.91 mm wide, outer ears are nominally 0.64 mm each, and y-axis clearance is 0.125 mm per side before casting/process variation. Open geometry is a depiction of the pivot, not a loaded hinge validation. Finish ream all Ø0.60 holes coaxially and choose a removable or riveted pin after actual measurement. The parts omit the pin to avoid casting the hinge fixed together.
3. **The upper click lock is not mechanically resolved.** Front Ø0.50 pilot and rear blind catch pocket (about 1.06 × 1.12 mm cross-section) are provisional; the scene has a Ø0.65 post envelope, but no validated snap force, elastic finger, final receiver profile or release behavior. Select a jeweler's matching Au585 post/catch and adapt the housing before production. Finish-drill, bench fit and join parts using the procedure appropriate to the chosen hardware; verify latch retention, release, repeat cycling, play, edge comfort and pin security in a sample. If a hardware supplier needs a larger receiver, revise the housing first rather than thinning these walls in the shop.
4. Choose casting tree/orientation with the caster. Check resin/metal compensation, allowances at bearing and bore, and physical fit in an inexpensive test. No shrinkage factor is assumed.

### Checks and weight
Housing mesh: one connected shell per export, no boundary/non-manifold edges, positive enclosed volume. The Blender housings had no volumetric intersection at 0°, 5°, 10°, 15°, 20°, 25°, 30° and 34° when tested about the pin axis; sampled housing only, not a claim about hardware, intermediate tolerances or physical operation.

At **13.4 g/cm³** nominal Au585 density, the two housings total **1.698 g per earring**, **3.396 g per pair**, excluding stones, closure hardware, sprues, finishing losses, and any dimensional revision. Actual alloy density and cast mass vary.
