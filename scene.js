/* 3D scenes (three.js). Variant comes from <body data-scene>: orbit | nodes | rings */
(function () {
  var canvas = document.querySelector("canvas.scene");
  if (!canvas || typeof THREE === "undefined") return;
  var variant = document.body.dataset.scene || "rings";
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true }); }
  catch (e) { canvas.style.display = "none"; return; }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
  camera.position.set(0, 0, 9);
  scene.add(new THREE.AmbientLight(0xffffff, 0.55));
  var key = new THREE.DirectionalLight(0xffffff, 1.1); key.position.set(4, 5, 6); scene.add(key);
  var glow = new THREE.PointLight(0x4aa8ff, 2.2, 30); glow.position.set(-3, -2, 5); scene.add(glow);

  var BLUE = 0x1e7be8, SKY = 0x5bb6f5, NAVY = 0x14408a;
  var root = new THREE.Group(); scene.add(root);
  var spin = [], orbiters = [];

  function ellipseCurve(a, b) {
    var pts = [];
    for (var i = 0; i < 128; i++) { var t = i / 128 * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(t) * a, Math.sin(t) * b, 0)); }
    return new THREE.CatmullRomCurve3(pts, true);
  }

  /* particles shared by all variants */
  (function () {
    var n = 380, pos = new Float32Array(n * 3);
    for (var i = 0; i < n; i++) { pos[i*3] = (Math.random()-.5)*26; pos[i*3+1] = (Math.random()-.5)*14; pos[i*3+2] = (Math.random()-.5)*14 - 3; }
    var g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    var pts = new THREE.Points(g, new THREE.PointsMaterial({ color: 0x9cc8ff, size: 0.045, transparent: true, opacity: 0.75 }));
    scene.add(pts); spin.push({ o: pts, y: 0.015, x: 0 });
  })();

  if (variant === "orbit") {
    /* the brand V, extruded, inside a tilted orbit with a moving sphere */
    var s = new THREE.Shape();
    [[-1.35,1.3],[-.48,1.3],[0,.12],[.48,1.3],[1.35,1.3],[.38,-1.3],[-.38,-1.3]].forEach(function (p, i) { i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1]); });
    var vGeo = new THREE.ExtrudeGeometry(s, { depth: .55, bevelEnabled: true, bevelThickness: .08, bevelSize: .08, bevelSegments: 4 });
    vGeo.center();
    var v = new THREE.Mesh(vGeo, new THREE.MeshStandardMaterial({ color: NAVY, metalness: .55, roughness: .28 }));
    var vg = new THREE.Group(); vg.add(v); root.add(vg);
    var tilt = new THREE.Group(); tilt.rotation.set(1.05, 0, -.5); root.add(tilt);
    var curve = ellipseCurve(2.9, 1.5);
    tilt.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 200, .07, 12, true), new THREE.MeshStandardMaterial({ color: BLUE, emissive: 0x0a4aa8, emissiveIntensity: .8, metalness: .3, roughness: .3 })));
    var orb = new THREE.Mesh(new THREE.SphereGeometry(.26, 32, 32), new THREE.MeshStandardMaterial({ color: SKY, emissive: 0x2d8ee0, emissiveIntensity: 1, metalness: .2, roughness: .2 }));
    tilt.add(orb); orbiters.push({ o: orb, curve: curve, speed: .09, t: 0 });
    root.position.x = 2.7;
    root.userData.base = { x: 2.7, s: 1 };
    spin.push({ o: vg, y: .5, wobble: true });
    spin.push({ o: tilt, z: .05 });
  } else if (variant === "nodes") {
    var ico = new THREE.Mesh(new THREE.IcosahedronGeometry(1.7, 1), new THREE.MeshBasicMaterial({ color: SKY, wireframe: true, transparent: true, opacity: .55 }));
    var core = new THREE.Mesh(new THREE.IcosahedronGeometry(.9, 2), new THREE.MeshStandardMaterial({ color: NAVY, metalness: .5, roughness: .3, emissive: 0x0a2c66 }));
    root.add(ico, core); spin.push({ o: ico, y: .18, x: .06 }, { o: core, y: -.25 });
    for (var i = 0; i < 6; i++) {
      var r = 2.6 + (i % 2) * .5, g2 = new THREE.Group(); g2.rotation.set(i * .55, i * .9, i * .3);
      g2.add(new THREE.Mesh(new THREE.TorusGeometry(r, .012, 8, 120), new THREE.MeshBasicMaterial({ color: 0x4f8fd8, transparent: true, opacity: .45 })));
      var dot = new THREE.Mesh(new THREE.SphereGeometry(.14, 20, 20), new THREE.MeshStandardMaterial({ color: i % 2 ? SKY : 0xffffff, emissive: 0x2d8ee0, emissiveIntensity: .8 }));
      g2.add(dot); root.add(g2);
      orbiters.push({ o: dot, ring: r, speed: .25 + i * .05, t: i });
    }
    root.userData.base = { x: 3, s: 1 }; root.position.x = 3;
  } else {
    /* rings: concentric gyroscope */
    var cols = [BLUE, SKY, 0x7fa8e6, NAVY];
    for (var k = 0; k < 4; k++) {
      var ring = new THREE.Mesh(new THREE.TorusGeometry(1.2 + k * .6, .04 + (k === 0 ? .03 : 0), 16, 160), new THREE.MeshStandardMaterial({ color: cols[k], emissive: cols[k], emissiveIntensity: .35, metalness: .4, roughness: .35 }));
      ring.rotation.set(k * .6, k * .4, 0); root.add(ring);
      spin.push({ o: ring, x: .25 - k * .08, y: .15 + k * .06 });
    }
    var ball = new THREE.Mesh(new THREE.SphereGeometry(.55, 40, 40), new THREE.MeshStandardMaterial({ color: SKY, emissive: 0x2d8ee0, emissiveIntensity: .7, metalness: .3, roughness: .25 }));
    root.add(ball); spin.push({ o: ball, y: .4 });
    root.userData.base = { x: 3.2, s: 1 }; root.position.x = 3.2;
  }

  /* layout: shift the object to the right on wide screens, centre it on phones */
  function resize() {
    var w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
    var narrow = w < 820, b = root.userData.base || { x: 0, s: 1 };
    root.position.x = narrow ? 0 : b.x;
    root.scale.setScalar(narrow ? .75 : 1);
  }
  window.addEventListener("resize", resize); resize();

  var mx = 0, my = 0;
  window.addEventListener("pointermove", function (e) { mx = (e.clientX / innerWidth - .5); my = (e.clientY / innerHeight - .5); }, { passive: true });

  var clock = new THREE.Clock(), running = true, tiltX = 0, tiltY = 0;
  function frame() {
    var dt = Math.min(clock.getDelta(), .05), t = clock.elapsedTime;
    spin.forEach(function (s) {
      if (s.wobble) s.o.rotation.y = Math.sin(t * .6) * .55; else if (s.y) s.o.rotation.y += s.y * dt;
      if (s.x) s.o.rotation.x += s.x * dt;
      if (s.z) s.o.rotation.z += s.z * dt;
    });
    orbiters.forEach(function (o) {
      o.t += o.speed * dt;
      if (o.curve) { o.o.position.copy(o.curve.getPointAt(o.t % 1)); }
      else { var a = o.t * Math.PI * 2; o.o.position.set(Math.cos(a) * o.ring, Math.sin(a) * o.ring, 0); }
    });
    tiltX += (my * .35 - tiltX) * .05; tiltY += (mx * .5 - tiltY) * .05;
    root.rotation.x = tiltX; root.rotation.y = tiltY;
    renderer.render(scene, camera);
    if (running && !still) requestAnimationFrame(frame);
  }
  /* pause when the tab or the canvas is not visible */
  document.addEventListener("visibilitychange", function () { var was = running; running = !document.hidden; if (running && !was && !still) { clock.getDelta(); frame(); } });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (en) {
    var vis = en[0].isIntersecting, was = running; running = vis && !document.hidden;
    if (running && !was && !still) { clock.getDelta(); frame(); }
  }).observe(canvas);
  frame();
})();
