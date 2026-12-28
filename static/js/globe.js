import * as THREE from "./vendor/three.module.js";

const mount = document.getElementById("logisticsGlobe");
const fallback = document.getElementById("globeFallback");
const hoverLabel = document.getElementById("globeHoverLabel");
const motionToggle = document.getElementById("globeMotionToggle");
const labelLayer = document.getElementById("countryLabelLayer");

const PALETTE = { ocean: 0x1f3b60, oceanLight: 0x34638c, land: 0x879b7d, boundary: 0xffc24f, cream: 0xf5ead8, navy: 0x1f3b60 };

if (mount) {
  (async function initGlobe() {
    try {
      const response = await fetch("/static/data/countries-110m.geojson");
      if (!response.ok) throw new Error(`Geographic asset failed: ${response.status}`);
      const geojson = await response.json();
      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
      camera.position.set(0, 0.25, 5.15);
      const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: "high-performance" });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.7));
      renderer.setClearColor(PALETTE.navy, 1);
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.05;
      mount.appendChild(renderer.domElement);

      scene.add(new THREE.HemisphereLight(PALETTE.cream, PALETTE.navy, 1.45));
      const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(-4, 4, 5); scene.add(key);
      const fill = new THREE.PointLight(PALETTE.boundary, 5, 10); fill.position.set(2, 1.5, 3); scene.add(fill);

      const world = new THREE.Group(); world.rotation.set(0.18, -0.35, 0); scene.add(world);
      const radius = 1.52;
      const toPoint = (lat, lon, r = radius) => { const phi = (90 - lat) * Math.PI / 180; const theta = (lon + 180) * Math.PI / 180; return new THREE.Vector3(-r * Math.sin(phi) * Math.cos(theta), r * Math.cos(phi), r * Math.sin(phi) * Math.sin(theta)); };
      const toLatLon = (point) => { const n = point.clone().normalize(); return { lat: Math.asin(n.y) * 180 / Math.PI, lon: Math.atan2(n.z, -n.x) * 180 / Math.PI - 180 }; };

      function eachRing(feature, callback) {
        const polygons = feature.geometry.type === "Polygon" ? [feature.geometry.coordinates] : feature.geometry.coordinates;
        polygons.forEach((polygon) => polygon.forEach((ring) => callback(ring)));
      }

      function buildEarthMap() {
        const canvas = document.createElement("canvas"); canvas.width = 2048; canvas.height = 1024;
        const ctx = canvas.getContext("2d");
        const gradient = ctx.createLinearGradient(0, 0, 0, canvas.height); gradient.addColorStop(0, "#264a72"); gradient.addColorStop(.5, "#1f3b60"); gradient.addColorStop(1, "#17304f"); ctx.fillStyle = gradient; ctx.fillRect(0, 0, canvas.width, canvas.height);
        const xy = ([lon, lat]) => [(lon + 180) / 360 * canvas.width, (90 - lat) / 180 * canvas.height];
        geojson.features.forEach((feature) => eachRing(feature, (ring) => { ctx.beginPath(); ring.forEach((point, index) => { const [x, y] = xy(point); index ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.closePath(); ctx.fillStyle = "#879b7d"; ctx.fill(); ctx.strokeStyle = "rgba(255,194,79,.82)"; ctx.lineWidth = 1.15; ctx.stroke(); }));
        return new THREE.CanvasTexture(canvas);
      }

      const earth = new THREE.Mesh(new THREE.SphereGeometry(radius, 72, 48), new THREE.MeshStandardMaterial({ map: buildEarthMap(), roughness: .86, metalness: .08 }));
      world.add(earth);
      const atmosphere = new THREE.Mesh(new THREE.SphereGeometry(radius * 1.065, 48, 32), new THREE.MeshBasicMaterial({ color: PALETTE.boundary, transparent: true, opacity: .14, side: THREE.BackSide })); world.add(atmosphere);
      const grid = new THREE.Mesh(new THREE.SphereGeometry(radius * 1.006, 24, 16), new THREE.MeshBasicMaterial({ color: PALETTE.cream, transparent: true, opacity: .12, wireframe: true })); world.add(grid);

      const countryRecords = geojson.features.map((feature) => ({ feature, name: feature.properties.name, centroid: feature.properties.centroid, lines: [], label: null, size: JSON.stringify(feature.geometry).length }));
      const boundaryMaterial = new THREE.LineBasicMaterial({ color: PALETTE.boundary, transparent: true, opacity: .64 });
      countryRecords.forEach((record) => { eachRing(record.feature, (ring) => { const points = ring.map(([lon, lat]) => toPoint(lat, lon, radius * 1.009)); const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(points), boundaryMaterial.clone()); line.userData.country = record; world.add(line); record.lines.push(line); }); });

      const labels = countryRecords.slice().sort((a, b) => b.size - a.size).slice(0, 48);
      labels.forEach((record) => { if (!labelLayer) return; const el = document.createElement("span"); el.className = "country-label"; el.textContent = record.name; el.title = record.name; labelLayer.appendChild(el); record.label = el; });

      const hubs = [{ name: "Rotterdam", lat: 51.9, lon: 4.5 }, { name: "Casablanca", lat: 33.6, lon: -7.6 }, { name: "New York", lat: 40.7, lon: -74 }, { name: "Dubai", lat: 25.2, lon: 55.3 }, { name: "Singapore", lat: 1.3, lon: 103.8 }, { name: "Shanghai", lat: 31.2, lon: 121.5 }];
      const hubMeshes = hubs.map((hub) => { const mesh = new THREE.Mesh(new THREE.SphereGeometry(.035, 12, 8), new THREE.MeshBasicMaterial({ color: PALETTE.boundary })); mesh.position.copy(toPoint(hub.lat, hub.lon, radius * 1.025)); mesh.userData = hub; world.add(mesh); return mesh; });
      const routePairs = [[0, 3], [3, 4], [4, 5], [1, 0], [2, 0]];
      const routes = routePairs.map(([a, b], index) => { const start = toPoint(hubs[a].lat, hubs[a].lon, radius * 1.024); const end = toPoint(hubs[b].lat, hubs[b].lon, radius * 1.024); const control = start.clone().add(end).normalize().multiplyScalar(radius + .34 + start.distanceTo(end) * .24); const curve = new THREE.QuadraticBezierCurve3(start, control, end); world.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 48, index === 0 ? .011 : .006, 6), new THREE.MeshBasicMaterial({ color: index === 0 ? PALETTE.boundary : PALETTE.cream, transparent: true, opacity: index === 0 ? .92 : .38 }))); return curve; });

      function buildAircraft() {
        const aircraft = new THREE.Group();
        const body = new THREE.MeshStandardMaterial({ color: PALETTE.cream, roughness: .3, metalness: .2 });
        const dark = new THREE.MeshStandardMaterial({ color: PALETTE.oceanLight, roughness: .4, metalness: .28 });
        const gold = new THREE.MeshStandardMaterial({ color: PALETTE.boundary, roughness: .3, metalness: .18 });
        const fuselage = new THREE.Mesh(new THREE.CapsuleGeometry(.075, .42, 10, 18), body); fuselage.rotation.x = Math.PI / 2; aircraft.add(fuselage);
        const stripe = new THREE.Mesh(new THREE.CylinderGeometry(.078, .078, .07, 18), gold); stripe.rotation.x = Math.PI / 2; stripe.position.z = -.08; aircraft.add(stripe);
        aircraft.add(new THREE.Mesh(new THREE.BoxGeometry(.74, .026, .14), body));
        aircraft.add(new THREE.Mesh(new THREE.BoxGeometry(.3, .022, .08), body)).position.z = -.23;
        const tail = new THREE.Mesh(new THREE.BoxGeometry(.028, .2, .09), body); tail.position.set(0, .1, -.22); tail.rotation.z = -.12; aircraft.add(tail);
        const cockpit = new THREE.Mesh(new THREE.SphereGeometry(.074, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), dark); cockpit.position.z = .215; cockpit.rotation.x = -Math.PI / 2; aircraft.add(cockpit);
        [-.2, .2].forEach((x) => { const engine = new THREE.Mesh(new THREE.CylinderGeometry(.038, .048, .14, 16), dark); engine.rotation.z = Math.PI / 2; engine.position.set(x, -.045, .015); aircraft.add(engine); });
        aircraft.scale.setScalar(1.05); return aircraft;
      }
      const aircraft = buildAircraft(); world.add(aircraft);

      const pointer = new THREE.Vector2(); const raycaster = new THREE.Raycaster(); let dragging = false; let moved = false; let lastX = 0; let lastY = 0; let selected = null;
      const setCountryState = (record, active, chosen = false) => record?.lines.forEach((line) => { line.material.color.setHex(active || chosen ? PALETTE.boundary : PALETTE.boundary); line.material.opacity = active || chosen ? 1 : .64; });
      const countryAtPoint = (point) => { const { lat, lon } = toLatLon(point); return countryRecords.find((record) => { let hit = false; eachRing(record.feature, (ring) => { if (!hit && ringContains(ring, lon, lat)) hit = true; }); return hit; }); };
      const ringContains = (ring, lon, lat) => { let inside = false; for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) { const [xi, yi] = ring[i], [xj, yj] = ring[j]; const intersect = ((yi > lat) !== (yj > lat)) && (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi); if (intersect) inside = !inside; } return inside; };
      const pickCountry = (event) => { const rect = mount.getBoundingClientRect(); pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1; pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1; raycaster.setFromCamera(pointer, camera); const hit = raycaster.intersectObject(earth)[0]; return hit ? countryAtPoint(world.worldToLocal(hit.point.clone())) : null; };
      mount.addEventListener("pointerdown", (event) => { dragging = true; moved = false; lastX = event.clientX; lastY = event.clientY; mount.setPointerCapture(event.pointerId); });
      mount.addEventListener("pointermove", (event) => { if (dragging) { const dx = event.clientX - lastX; const dy = event.clientY - lastY; moved ||= Math.abs(dx) + Math.abs(dy) > 3; world.rotation.y += dx * .007; world.rotation.x = Math.max(-.65, Math.min(.8, world.rotation.x + dy * .005)); lastX = event.clientX; lastY = event.clientY; } const record = pickCountry(event); if (record && record !== selected) setCountryState(selected, false); if (record) setCountryState(record, true); if (hoverLabel) { hoverLabel.textContent = record ? record.name : ""; hoverLabel.classList.toggle("is-visible", Boolean(record)); } });
      mount.addEventListener("pointerup", (event) => { const record = !moved ? pickCountry(event) : null; if (record) { setCountryState(selected, false); selected = record; setCountryState(selected, false, true); if (hoverLabel) { hoverLabel.textContent = `${record.name} · selected`; hoverLabel.classList.add("is-visible"); } } dragging = false; });
      mount.addEventListener("pointerleave", () => { dragging = false; if (hoverLabel) hoverLabel.classList.remove("is-visible"); });
      mount.addEventListener("wheel", (event) => { event.preventDefault(); camera.position.z = Math.max(3.7, Math.min(7.2, camera.position.z + event.deltaY * .002)); }, { passive: false });
      mount.addEventListener("keydown", (event) => { if (event.key === "ArrowLeft") world.rotation.y -= .08; if (event.key === "ArrowRight") world.rotation.y += .08; if (event.key === "ArrowUp") world.rotation.x = Math.max(-.65, world.rotation.x - .06); if (event.key === "ArrowDown") world.rotation.x = Math.min(.8, world.rotation.x + .06); if (event.key === "Escape" && selected) { setCountryState(selected, false); selected = null; if (hoverLabel) hoverLabel.classList.remove("is-visible"); } });

      const reducedMotion = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches; let paused = reducedMotion; const syncMotion = () => { if (!motionToggle) return; motionToggle.setAttribute("aria-pressed", String(paused)); motionToggle.textContent = paused ? "Resume motion" : "Pause motion"; }; syncMotion(); motionToggle?.addEventListener("click", () => { paused = !paused; syncMotion(); });
      const updateLabels = () => { if (!labelLayer) return; const rect = mount.getBoundingClientRect(); labels.forEach((record) => { const local = toPoint(record.centroid[1], record.centroid[0], radius * 1.025); const worldPoint = world.localToWorld(local.clone()); const normal = worldPoint.clone().normalize(); const view = camera.position.clone().sub(worldPoint).normalize(); const visible = normal.dot(view) > .08; const projected = worldPoint.project(camera); if (record.label && visible) { record.label.style.transform = `translate(${(projected.x * .5 + .5) * rect.width}px, ${(-projected.y * .5 + .5) * rect.height}px)`; } if (record.label) record.label.classList.toggle("is-visible", visible); }); };
      const clock = new THREE.Clock(); let elapsed = 2.8; let labelTick = 0; const resize = () => { const width = mount.clientWidth || 640; const height = mount.clientHeight || 360; renderer.setSize(width, height, false); camera.aspect = width / height; camera.updateProjectionMatrix(); }; if (window.ResizeObserver) new ResizeObserver(resize).observe(mount); window.addEventListener("resize", resize); resize();
      const animate = () => { const dt = clock.getDelta(); if (!paused) { elapsed += dt; if (!dragging) world.rotation.y += dt * .055; const route = routes[Math.floor(elapsed / 9) % routes.length]; const t = (elapsed % 9) / 9; const pos = route.getPoint(t); const next = route.getPoint(Math.min(1, t + .01)); aircraft.position.copy(pos); aircraft.quaternion.setFromRotationMatrix(new THREE.Matrix4().lookAt(next, pos, pos.clone().normalize())); aircraft.rotateZ(Math.sin(t * Math.PI * 2) * .07); } if (++labelTick % 3 === 0) updateLabels(); renderer.render(scene, camera); requestAnimationFrame(animate); }; animate();
    } catch (error) { console.error("Logistics globe unavailable", error); fallback?.classList.add("is-visible"); }
  })();
}
