import React, { useState, useRef, useEffect } from 'react';
import * as THREE from 'three';

const HelmetSimulator = () => {
  // Mechanical Parameter States matching Armadillo V3 Specs
  const [rangeOfMotion, setRangeOfMotion] = useState(0); // 0% (Fully Deployed) to 100% (Retracted)
  const [impactGForce, setImpactGForce] = useState(0);
  const [isImpactTesting, setIsImpactTesting] = useState(false);
  const [currentStyle, setCurrentStyle] = useState('blueprint'); // blueprint, carbon, biometric

  const mountRef = useRef(null);
  const simulationRef = useRef({ rangeOfMotion: 0, impactGForce: 0 });

  // Update refs to pass real-time state changes smoothly into the high-frequency WebGL loop
  useEffect(() => {
    simulationRef.current = { rangeOfMotion, impactGForce };
  }, [rangeOfMotion, impactGForce]);

  useEffect(() => {
    // --- 1. WebGL Initial Setup Setup ---
    const width = mountRef.current.clientWidth;
    const height = mountRef.current.clientHeight;

    const scene = THREE.Scene();
    scene.background = new THREE.Color(currentStyle === 'blueprint' ? 0x0a1128 : 0x111111);

    const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 1000);
    camera.position.set(0, 5, 12);

    const renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(width, height);
    renderer.shadowMap.enabled = true;
    mountRef.current.appendChild(renderer.domElement);

    // --- 2. Lighting Rig Matrix ---
    const ambientLight = new THREE.AmbientLight(0xffffff, currentStyle === 'blueprint' ? 0.6 : 0.3);
    scene.add(ambientLight);

    const dirLight = new THREE.DirectionalLight(0x00f2fe, 1.5);
    dirLight.position.set(5, 10, 7);
    scene.add(dirLight);

    // --- 3. Procedural Mock Geometry (Crown Scales & Track Array) ---
    const group = new THREE.Group();
    scene.add(group);

    // Simulated 70mm Track Gauge Geometry
    const trackGeometry = new THREE.BoxGeometry(0.12, 0.05, 4);
    const trackMaterial = new THREE.MeshStandardMaterial({ 
      color: 0x00f2fe, 
      wireframe: currentStyle === 'blueprint'
    });
    
    const leftTrack = new THREE.Mesh(trackGeometry, trackMaterial);
    leftTrack.position.set(-0.7, 1.8, 0); // Spaced 70mm apart at scale
    const rightTrack = new THREE.Mesh(trackGeometry, trackMaterial);
    rightTrack.position.set(0.7, 1.8, 0);
    group.add(leftTrack, rightTrack);

    // Create 5 Segmented Overlapping Crown Scales (30% Target Overlap)
    const scales = [];
    const scaleCount = 5;
    for (let i = 0; i < scaleCount; i++) {
      const scaleGeo = new THREE.BoxGeometry(2, 0.1, 0.95); // 45mm baseline scale representation
      const scaleMat = new THREE.MeshStandardMaterial({
        color: currentStyle === 'carbon' ? 0x222222 : 0x3a4f7c,
        roughness: 0.2,
        metalness: 0.8,
        wireframe: currentStyle === 'blueprint'
      });
      const scaleMesh = new THREE.Mesh(scaleGeo, scaleMat);
      // Anchor pivot offset to facilitate proper non-linear cylindrical rolling mechanics
      scaleMesh.position.set(0, 2.0, (i - scaleCount / 2) * 0.65); // Mapped to 30% overlap zone bounds
      group.add(scaleMesh);
      scales.push(scaleMesh);
    }

    camera.lookAt(0, 1.5, 0);

    // --- 4. Kinematic Animation & Core Deformation Loop ---
    let animationFrameId;
    const animate = () => {
      animationFrameId = requestAnimationFrame(animate);

      const rom = simulationRef.current.rangeOfMotion / 100;
      const force = simulationRef.current.impactGForce;

      // 4.1 Symmetrical Concentric Cylindrical Retraction Axis (X-Axis Rolling)
      scales.forEach((scale, index) => {
        const targetRadius = 1.8 - (index * 0.05); // Parallel nested packing offsets
        const baseAngle = (index - scaleCount / 2) * 0.4;
        
        // As ROM increases, scales wrap tightly around the transverse center axis
        const currentAngle = baseAngle + (rom * (Math.PI * 0.5 - baseAngle));
        
        scale.position.z = Math.sin(currentAngle) * targetRadius;
        scale.position.y = Math.cos(currentAngle) * targetRadius + 0.5;
        scale.rotation.x = -currentAngle;
      });

      // 4.2 Synclastic Curvature Simulation (Track Gauge Narrows dynamically during stowing)
      const dynamicGauge = 0.7 * (1.0 - (rom * 0.4)); // v = -0.42 auxetic contraction mapping
      leftTrack.position.x = -dynamicGauge;
      rightTrack.position.x = dynamicGauge;

      // 4.3 Localized Lattice Force Deformation Response
      if (force > 0) {
        group.position.y = (rom * 0.5) - (Math.sin(Date.now() * 0.05) * (force / 300) * 0.08);
      } else {
        group.position.y = 0;
      }

      // Gentle auto-rotation matrix for product showcase display feel
      if (force === 0) {
        group.rotation.y = Math.sin(Date.now() * 0.0005) * 0.3;
      }

      renderer.render(scene, camera);
    };

    animate();

    // --- 5. Clean Window Event Handlers ---
    const handleResize = () => {
      const w = mountRef.current.clientWidth;
      const h = mountRef.current.clientHeight;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };
    window.addEventListener('resize', handleResize);

    return () => {
      cancelAnimationFrame(animationFrameId);
      window.removeEventListener('resize', handleResize);
      if (mountRef.current) {
        mountRef.current.removeChild(renderer.domElement);
      }
    };
  }, [currentStyle]);

  // --- 6. 3-Stage Destructive Drop Test Trigger ---
  const triggerImpactTest = () => {
    if (isImpactTesting) return;
    setIsImpactTesting(true);
    setImpactGForce(0);

    let currentG = 0;
    const peakG = 275; // Explicit 2026 Regulatory Moat threshold
    const interval = setInterval(() => {
      if (currentG < peakG) {
        currentG += 25;
        setImpactGForce(currentG);
      } else {
        clearInterval(interval);
        // Fade velocity recovery
        setTimeout(() => {
          setImpactGForce(0);
          setIsImpactTesting(false);
        }, 600);
      }
    }, 15);
  };

  return (
    <div className="flex flex-col lg:flex-row w-full h-full min-h-screen bg-[#030712] text-slate-100 font-sans antialiased">
      {/* Interactive Control Sidebar */}
      <div className="w-full lg:w-[400px] bg-[#0b0f19] border-b lg:border-b-0 lg:border-r border-slate-800 p-6 flex flex-col justify-between">
        <div>
          <div className="flex items-center space-x-2 mb-1">
            <span className="px-2 py-0.5 text-[10px] uppercase tracking-wider font-mono bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 rounded">
              Specification V3
            </span>
          </div>
          <h1 className="text-2xl font-bold tracking-tight bg-gradient-to-r from-white to-slate-400 bg-clip-text text-transparent">
            Project Armadillo V2
          </h1>
          <p className="text-xs text-slate-400 mt-1 mb-6">
            Biomimetic Symmetrical Cylindrical Retraction Environment
          </p>

          <hr className="border-slate-800 my-4" />

          {/* Control Interface Parameters */}
          <div className="space-y-6">
            <div>
              <div className="flex justify-between text-xs mb-2 font-mono">
                <span className="text-slate-400">RANGE OF MOTION (RETRACTION)</span>
                <span className="text-cyan-400 font-bold">{rangeOfMotion}%</span>
              </div>
              <input 
                type="range" 
                min="0" 
                max="100" 
                value={rangeOfMotion}
                onChange={(e) => setRangeOfMotion(Number(e.target.value))}
                className="w-full h-1 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-cyan-400"
              />
            </div>

            <div>
              <label className="block text-xs font-mono text-slate-400 mb-2">MATERIAL STYLE MODEL</label>
              <div className="grid grid-cols-3 gap-2">
                {['blueprint', 'carbon', 'biometric'].map((style) => (
                  <button
                    key={style}
                    onClick={() => setCurrentStyle(style)}
                    className={`py-2 px-3 text-xs font-mono uppercase tracking-wider rounded border transition-all ${
                      currentStyle === style 
                        ? 'bg-cyan-500/10 border-cyan-400 text-cyan-400 font-bold' 
                        : 'bg-slate-900 border-slate-800 text-slate-400 hover:border-slate-700'
                    }`}
                  >
                    {style}
                  </button>
                ))}
              </div>
            </div>

            <button
              onClick={triggerImpactTest}
              disabled={isImpactTesting || rangeOfMotion > 10}
              className={`w-full py-3 px-4 text-xs font-mono uppercase tracking-wider rounded border font-bold transition-all ${
                rangeOfMotion > 10
                  ? 'bg-slate-900 border-slate-800 text-slate-600 cursor-not-allowed'
                  : 'bg-red-500/10 border-red-500/30 text-red-400 hover:bg-red-500/20 hover:border-red-500/50'
              }`}
            >
              {rangeOfMotion > 10 ? 'Expand Helmet to Test' : 'Simulate 275G Oblique Impact'}
            </button>
          </div>
        </div>

        {/* Real-time Telemetry Readout */}
        <div className="mt-8 bg-slate-950/50 border border-slate-800/60 rounded-lg p-4 font-mono text-xs space-y-2.5">
          <div className="text-[10px] text-slate-500 tracking-wider">LIVE TELEMETRY COMPLIANCE PANEL</div>
          <div className="flex justify-between">
            <span className="text-slate-400">TRACK GAUGE WIDTH:</span>
            <span className="text-slate-200">{(70 * (1.0 - (rangeOfMotion/100) * 0.4)).toFixed(2)} mm</span>
          </div>
          <div className="flex justify-between">
            <span className="text-slate-400">OVERLAP STATUS:</span>
            <span className="text-slate-200">{rangeOfMotion > 0 ? 'SLIDING TRANSITION' : '30% STATIC ARMED'}</span>
          </div>
          <div className="flex justify-between">
            <span className="text-slate-400">KINETIC REGIME:</span>
            <span className={`font-bold ${impactGForce > 60 ? 'text-red-400' : impactGForce > 0 ? 'text-amber-400' : 'text-green-400'}`}>
              {impactGForce > 60 ? 'GEOMETRIC JAMMED STATE' : impactGForce > 0 ? 'MICRO-SLIP ENGAGEMENT' : 'FLOATING SUSPENSION'}
            </span>
          </div>
          <div className="flex justify-between items-center pt-1 border-t border-slate-800">
            <span className="text-slate-400">PEAK ACCELERATION:</span>
            <span className={`text-sm font-bold ${impactGForce >= 275 ? 'text-red-400 animate-pulse' : 'text-slate-200'}`}>
              {impactGForce} G
            </span>
          </div>
        </div>
      </div>

      {/* Primary Simulation Viewport Canvas */}
      <div className="flex-1 relative bg-slate-950 w-full h-[500px] lg:h-auto">
        <div ref={mountRef} className="w-full h-full" />
        <div className="absolute top-4 right-4 bg-slate-900/80 backdrop-blur border border-slate-800 px-3 py-1.5 rounded text-[10px] font-mono text-slate-400 pointer-events-none">
          CAM TARGET AXIS: GEN_LATERAL_TRANSVERSE_X
        </div>
      </div>
    </div>
  );
};

export default HelmetSimulator;