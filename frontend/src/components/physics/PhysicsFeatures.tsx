'use client';

import { motion } from 'framer-motion';

const features = [
  {
    category: "Mechanics",
    icon: "⚙️",
    color: "from-blue-500 to-blue-700",
    topics: [
      { name: "Projectile Motion", description: "Trajectory, range, and velocity vectors" },
      { name: "Pendulum Motion", description: "Simple and compound pendulums with energy" },
      { name: "Collisions", description: "Elastic and inelastic collision simulations" },
      { name: "Rigid Body Dynamics", description: "Rotation, torque, and angular momentum" }
    ]
  },
  {
    category: "Waves & Oscillations",
    icon: "🌊",
    color: "from-purple-500 to-purple-700",
    topics: [
      { name: "Wave Interference", description: "Double-slit and multiple source patterns" },
      { name: "Standing Waves", description: "Resonance in strings and pipes" },
      { name: "Sound Waves", description: "Doppler effect and beat frequencies" },
      { name: "Wave Propagation", description: "2D ripple tank simulations" }
    ]
  },
  {
    category: "Electromagnetics",
    icon: "⚡",
    color: "from-yellow-500 to-orange-600",
    topics: [
      { name: "Electric Fields", description: "Field lines and equipotentials" },
      { name: "Magnetic Fields", description: "Moving charges and current loops" },
      { name: "Electromagnetic Waves", description: "Wave propagation and polarization" },
      { name: "Circuits", description: "RC, RL, and RLC circuit analysis" }
    ]
  },
  {
    category: "Thermodynamics",
    icon: "🔥",
    color: "from-red-500 to-red-700",
    topics: [
      { name: "Ideal Gas", description: "Kinetic theory and gas laws" },
      { name: "Heat Engines", description: "Carnot and other thermodynamic cycles" },
      { name: "Statistical Mechanics", description: "Maxwell-Boltzmann distributions" },
      { name: "Phase Transitions", description: "States of matter and critical points" }
    ]
  },
  {
    category: "Optics",
    icon: "🔍",
    color: "from-green-500 to-green-700",
    topics: [
      { name: "Ray Tracing", description: "Lenses, mirrors, and optical instruments" },
      { name: "Diffraction", description: "Single and double slit patterns" },
      { name: "Polarization", description: "Linear and circular polarization" },
      { name: "Interference", description: "Thin films and interferometry" }
    ]
  },
  {
    category: "Modern Physics",
    icon: "⚛️",
    color: "from-indigo-500 to-indigo-700",
    topics: [
      { name: "Quantum Mechanics", description: "Wave functions and probability" },
      { name: "Atomic Physics", description: "Electron orbitals and transitions" },
      { name: "Special Relativity", description: "Time dilation and length contraction" },
      { name: "Nuclear Physics", description: "Decay processes and binding energy" }
    ]
  }
];

export default function PhysicsFeatures() {
  return (
    <section id="features" className="py-20 relative">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-4">
            Comprehensive Physics Coverage
          </h2>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            From classical mechanics to quantum physics, explore interactive animations 
            for every major physics topic
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={feature.category}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
              viewport={{ once: true }}
              className="bg-white/10 backdrop-blur-sm rounded-xl p-6 hover:bg-white/20 transition-all duration-300"
            >
              <div className={`inline-flex items-center justify-center w-16 h-16 rounded-full bg-gradient-to-r ${feature.color} mb-4`}>
                <span className="text-3xl">{feature.icon}</span>
              </div>
              <h3 className="text-2xl font-bold text-white mb-4">{feature.category}</h3>
              <ul className="space-y-3">
                {feature.topics.map((topic) => (
                  <li key={topic.name}>
                    <h4 className="text-lg font-semibold text-white">{topic.name}</h4>
                    <p className="text-sm text-gray-300">{topic.description}</p>
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </div>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          viewport={{ once: true }}
          className="mt-16 text-center"
        >
          <h3 className="text-2xl font-bold text-white mb-4">
            Educational Features
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 max-w-4xl mx-auto">
            {[
              { icon: "🎯", title: "Precise Control", desc: "Adjust every parameter" },
              { icon: "📊", title: "Real-time Data", desc: "See calculations live" },
              { icon: "🎓", title: "Educational Focus", desc: "School to university level" },
              { icon: "💾", title: "Export Ready", desc: "Download animations" }
            ].map((item) => (
              <div key={item.title} className="bg-white/10 backdrop-blur-sm rounded-lg p-4">
                <div className="text-3xl mb-2">{item.icon}</div>
                <h4 className="font-semibold text-white">{item.title}</h4>
                <p className="text-sm text-gray-300">{item.desc}</p>
              </div>
            ))}
          </div>
        </motion.div>
      </div>
    </section>
  );
}