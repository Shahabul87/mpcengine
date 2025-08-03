from manim import *
import numpy as np


class ElectronOrbitalVisualization(Scene):
    """Visualizes electron orbitals and quantum mechanics concepts"""
    
    def __init__(self, orbital_type="s", n=1, l=0, m=0, show_probability=True, 
                 rotation_speed=0.5, color_scheme="default", **kwargs):
        self.orbital_type = orbital_type
        self.n = n  # Principal quantum number
        self.l = l  # Azimuthal quantum number
        self.m = m  # Magnetic quantum number
        self.show_probability = show_probability
        self.rotation_speed = rotation_speed
        self.color_scheme = color_scheme
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"{self.n}{self.orbital_type} Orbital", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create orbital visualization
        if self.orbital_type == "s":
            orbital = self.create_s_orbital()
        elif self.orbital_type == "p":
            orbital = self.create_p_orbital()
        elif self.orbital_type == "d":
            orbital = self.create_d_orbital()
        else:
            orbital = self.create_s_orbital()  # Default
        
        self.play(Create(orbital))
        
        # Add quantum numbers display
        quantum_info = VGroup(
            Text(f"n = {self.n}", font_size=24),
            Text(f"l = {self.l}", font_size=24),
            Text(f"m = {self.m}", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT)
        quantum_info.to_corner(UL).shift(DOWN)
        self.play(Write(quantum_info))
        
        # Rotation animation
        self.play(Rotate(orbital, angle=2*PI, axis=UP, rate_func=linear, 
                        run_time=4/self.rotation_speed))
        
        if self.show_probability:
            self.show_probability_density(orbital)
        
        self.wait(2)
    
    def create_s_orbital(self):
        """Create spherical s-orbital"""
        colors = self.get_colors()
        
        # Create spherical surface
        sphere = Sphere(radius=2, resolution=(20, 20))
        sphere.set_color_by_gradient(*colors)
        sphere.set_opacity(0.7)
        
        # Add nucleus
        nucleus = Dot3D(point=ORIGIN, radius=0.1, color=RED)
        
        return VGroup(sphere, nucleus)
    
    def create_p_orbital(self):
        """Create dumbbell-shaped p-orbital"""
        colors = self.get_colors()
        
        # Create two lobes
        lobe1 = Sphere(radius=1.5, resolution=(15, 15))
        lobe1.shift(UP * 1.5)
        lobe1.set_color(colors[0])
        lobe1.set_opacity(0.7)
        
        lobe2 = Sphere(radius=1.5, resolution=(15, 15))
        lobe2.shift(DOWN * 1.5)
        lobe2.set_color(colors[1] if len(colors) > 1 else colors[0])
        lobe2.set_opacity(0.7)
        
        # Add nucleus
        nucleus = Dot3D(point=ORIGIN, radius=0.1, color=RED)
        
        return VGroup(lobe1, lobe2, nucleus)
    
    def create_d_orbital(self):
        """Create d-orbital (cloverleaf shape)"""
        colors = self.get_colors()
        
        # Create four lobes
        lobes = VGroup()
        positions = [UR, UL, DR, DL]
        
        for i, pos in enumerate(positions):
            lobe = Sphere(radius=1, resolution=(10, 10))
            lobe.shift(pos * 1.5)
            lobe.set_color(colors[i % len(colors)])
            lobe.set_opacity(0.7)
            lobes.add(lobe)
        
        # Add nucleus
        nucleus = Dot3D(point=ORIGIN, radius=0.1, color=RED)
        
        return VGroup(lobes, nucleus)
    
    def get_colors(self):
        """Get color scheme for orbitals"""
        if self.color_scheme == "phase":
            return [BLUE, ORANGE]
        elif self.color_scheme == "gradient":
            return [BLUE, PURPLE, PINK]
        else:
            return [BLUE, TEAL]
    
    def show_probability_density(self, orbital):
        """Show electron probability density"""
        prob_text = Text("Electron Probability Density", font_size=20)
        prob_text.to_corner(UR)
        self.play(Write(prob_text))
        
        # Create probability cloud
        dots = VGroup()
        for _ in range(200):
            if self.orbital_type == "s":
                # Spherical distribution
                r = np.random.exponential(1)
                theta = np.random.uniform(0, 2*PI)
                phi = np.random.uniform(0, PI)
                x = r * np.sin(phi) * np.cos(theta)
                y = r * np.sin(phi) * np.sin(theta)
                z = r * np.cos(phi)
            else:
                # Other distributions
                x = np.random.normal(0, 1)
                y = np.random.normal(0, 1)
                z = np.random.normal(0, 1)
            
            dot = Dot3D(point=[x, y, z], radius=0.02, color=YELLOW)
            dot.set_opacity(0.5)
            dots.add(dot)
        
        self.play(Create(dots), run_time=2)
        self.wait(1)


class BohrModel(Scene):
    """Animated Bohr model of the atom"""
    
    def __init__(self, element="hydrogen", num_electrons=1, show_transitions=True,
                 orbit_speed=1.0, show_energy_levels=True, **kwargs):
        self.element = element
        self.num_electrons = min(num_electrons, 18)  # Limit to first 3 shells
        self.show_transitions = show_transitions
        self.orbit_speed = orbit_speed
        self.show_energy_levels = show_energy_levels
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Bohr Model: {self.element.capitalize()}", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create nucleus
        nucleus = self.create_nucleus()
        self.play(Create(nucleus))
        
        # Create electron shells
        shells, electrons = self.create_shells_and_electrons()
        self.play(Create(shells))
        self.play(Create(electrons))
        
        # Animate electron orbits
        self.animate_orbits(electrons)
        
        if self.show_energy_levels:
            self.display_energy_levels()
        
        if self.show_transitions and self.num_electrons > 0:
            self.animate_transitions(electrons[0])
        
        self.wait(2)
    
    def create_nucleus(self):
        """Create atomic nucleus"""
        nucleus = VGroup()
        
        # Protons (red)
        proton_positions = [
            ORIGIN,
            RIGHT * 0.2, LEFT * 0.2,
            UP * 0.2, DOWN * 0.2
        ]
        
        for i in range(min(self.get_atomic_number(), 5)):
            proton = Dot(proton_positions[i], radius=0.15, color=RED)
            nucleus.add(proton)
        
        # Add label
        label = Text(self.get_element_symbol(), font_size=20, color=WHITE)
        label.move_to(nucleus)
        
        return VGroup(nucleus, label)
    
    def create_shells_and_electrons(self):
        """Create electron shells and place electrons"""
        shells = VGroup()
        electrons = VGroup()
        
        # Shell radii
        shell_radii = [1.5, 2.5, 3.5]
        max_electrons = [2, 8, 8]  # Simplified for first 3 shells
        
        electron_count = 0
        for shell_idx, (radius, max_e) in enumerate(zip(shell_radii, max_electrons)):
            if electron_count >= self.num_electrons:
                break
            
            # Create shell circle
            shell = Circle(radius=radius, color=GRAY, stroke_width=1)
            shells.add(shell)
            
            # Place electrons in this shell
            electrons_in_shell = min(max_e, self.num_electrons - electron_count)
            angle_step = 2 * PI / electrons_in_shell
            
            for i in range(electrons_in_shell):
                angle = i * angle_step
                electron_pos = radius * np.array([np.cos(angle), np.sin(angle), 0])
                electron = Dot(electron_pos, radius=0.08, color=BLUE)
                electron.shell_radius = radius
                electron.initial_angle = angle
                electrons.add(electron)
                electron_count += 1
        
        return shells, electrons
    
    def animate_orbits(self, electrons):
        """Animate electrons orbiting"""
        orbit_animations = []
        
        for electron in electrons:
            # Create circular path
            path = Circle(radius=electron.shell_radius)
            path.rotate(electron.initial_angle, about_point=ORIGIN)
            
            # Different speeds for different shells
            speed_factor = 1.0 / (electron.shell_radius / 1.5)
            
            orbit_animations.append(
                MoveAlongPath(electron, path, rate_func=linear, 
                            run_time=4/(self.orbit_speed * speed_factor))
            )
        
        self.play(*orbit_animations)
    
    def display_energy_levels(self):
        """Show energy level diagram"""
        diagram = VGroup()
        
        # Energy levels
        levels = VGroup()
        level_positions = [DOWN * 2, DOWN * 1, ORIGIN]
        level_labels = ["n=1", "n=2", "n=3"]
        energies = ["-13.6 eV", "-3.4 eV", "-1.5 eV"]
        
        for pos, label, energy in zip(level_positions, level_labels, energies):
            line = Line(LEFT * 2, RIGHT * 2, color=GREEN)
            line.shift(pos + RIGHT * 4)
            
            label_text = Text(label, font_size=16)
            label_text.next_to(line, LEFT)
            
            energy_text = Text(energy, font_size=14, color=YELLOW)
            energy_text.next_to(line, RIGHT)
            
            levels.add(VGroup(line, label_text, energy_text))
        
        diagram.add(levels)
        
        # Title
        title = Text("Energy Levels", font_size=20)
        title.next_to(diagram, UP)
        diagram.add(title)
        
        self.play(Create(diagram))
    
    def animate_transitions(self, electron):
        """Animate electron transitions between energy levels"""
        # Create photon
        photon = self.create_photon()
        
        # Excitation
        self.play(
            electron.animate.shift(OUT),
            Create(photon),
            rate_func=there_and_back,
            run_time=2
        )
        
        # Emission
        self.play(
            photon.animate.shift(RIGHT * 5),
            rate_func=linear,
            run_time=1
        )
        
        self.play(FadeOut(photon))
    
    def create_photon(self):
        """Create photon representation"""
        photon = VGroup()
        
        # Wavy line
        wave = ParametricFunction(
            lambda t: np.array([t, 0.2 * np.sin(4 * PI * t), 0]),
            t_range=[0, 1],
            color=YELLOW
        )
        
        # Arrow
        arrow = Arrow(ORIGIN, RIGHT * 0.5, color=YELLOW)
        arrow.next_to(wave, RIGHT, buff=0)
        
        photon.add(wave, arrow)
        photon.scale(0.5)
        photon.shift(RIGHT * 2)
        
        return photon
    
    def get_atomic_number(self):
        """Get atomic number for element"""
        elements = {
            "hydrogen": 1, "helium": 2, "lithium": 3,
            "beryllium": 4, "boron": 5, "carbon": 6,
            "nitrogen": 7, "oxygen": 8, "fluorine": 9,
            "neon": 10
        }
        return elements.get(self.element.lower(), 1)
    
    def get_element_symbol(self):
        """Get element symbol"""
        symbols = {
            "hydrogen": "H", "helium": "He", "lithium": "Li",
            "beryllium": "Be", "boron": "B", "carbon": "C",
            "nitrogen": "N", "oxygen": "O", "fluorine": "F",
            "neon": "Ne"
        }
        return symbols.get(self.element.lower(), "H")


class QuantumNumbers(Scene):
    """Explains quantum numbers and electron configuration"""
    
    def __init__(self, show_aufbau=True, show_hund=True, show_pauli=True,
                 element="oxygen", **kwargs):
        self.show_aufbau = show_aufbau
        self.show_hund = show_hund
        self.show_pauli = show_pauli
        self.element = element
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Quantum Numbers and Electron Configuration", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Explain quantum numbers
        self.explain_quantum_numbers()
        
        # Show orbital filling
        self.show_orbital_filling()
        
        if self.show_aufbau:
            self.demonstrate_aufbau_principle()
        
        if self.show_hund:
            self.demonstrate_hunds_rule()
        
        if self.show_pauli:
            self.demonstrate_pauli_exclusion()
        
        self.wait(2)
    
    def explain_quantum_numbers(self):
        """Explain the four quantum numbers"""
        quantum_table = VGroup()
        
        headers = ["Quantum Number", "Symbol", "Values", "Description"]
        data = [
            ["Principal", "n", "1, 2, 3, ...", "Energy level"],
            ["Azimuthal", "l", "0 to n-1", "Orbital shape"],
            ["Magnetic", "m", "-l to +l", "Orbital orientation"],
            ["Spin", "s", "+1/2, -1/2", "Electron spin"]
        ]
        
        # Create table
        for i, row in enumerate([headers] + data):
            row_group = VGroup()
            for j, cell in enumerate(row):
                cell_text = Text(cell, font_size=16)
                if i == 0:
                    cell_text.set_color(YELLOW)
                cell_text.move_to(3 * LEFT + j * 2 * RIGHT + (i - 2) * 0.5 * DOWN)
                row_group.add(cell_text)
            quantum_table.add(row_group)
        
        quantum_table.shift(UP)
        self.play(Write(quantum_table))
        self.wait(3)
        self.play(FadeOut(quantum_table))
    
    def show_orbital_filling(self):
        """Show orbital filling diagram"""
        # Create orbital boxes
        orbitals = self.create_orbital_diagram()
        self.play(Create(orbitals))
        
        # Fill electrons for the specified element
        self.fill_electrons(orbitals)
        
        self.wait(2)
    
    def create_orbital_diagram(self):
        """Create empty orbital diagram"""
        diagram = VGroup()
        
        # Energy levels and subshells
        levels = [
            ("1s", 1),
            ("2s", 1), ("2p", 3),
            ("3s", 1), ("3p", 3),
            ("4s", 1), ("3d", 5), ("4p", 3)
        ]
        
        y_offset = 2
        x_start = -4
        
        for sublevel, num_orbitals in levels:
            # Label
            label = Text(sublevel, font_size=20)
            label.move_to([x_start - 1, y_offset, 0])
            
            # Orbital boxes
            boxes = VGroup()
            for i in range(num_orbitals):
                box = Square(side_length=0.5, color=WHITE)
                box.move_to([x_start + i * 0.7, y_offset, 0])
                boxes.add(box)
            
            diagram.add(VGroup(label, boxes))
            
            # Adjust position for next sublevel
            if sublevel.endswith("s"):
                x_start += 1
            elif sublevel.endswith("p"):
                x_start += 3
                y_offset -= 0.8
            elif sublevel.endswith("d"):
                x_start = -4
                y_offset -= 0.8
        
        return diagram
    
    def fill_electrons(self, orbitals):
        """Fill electrons according to rules"""
        # Get electron configuration
        num_electrons = self.get_atomic_number()
        
        # Aufbau order
        filling_order = [
            (0, 0, 1),  # 1s
            (1, 0, 1),  # 2s
            (1, 1, 3),  # 2p
            (2, 0, 1),  # 3s
            (2, 1, 3),  # 3p
            (3, 0, 1),  # 4s
            (4, 0, 5),  # 3d
            (3, 1, 3),  # 4p
        ]
        
        electrons_added = 0
        
        for group_idx, (level_idx, sublevel_idx, max_electrons) in enumerate(filling_order):
            if electrons_added >= num_electrons:
                break
            
            orbital_group = orbitals[group_idx]
            boxes = orbital_group[1]
            
            # Fill this sublevel
            electrons_in_sublevel = min(max_electrons * 2, num_electrons - electrons_added)
            
            # Apply Hund's rule
            # First, add one electron to each orbital
            for i in range(min(electrons_in_sublevel, max_electrons)):
                arrow_up = Arrow(
                    boxes[i].get_bottom() + 0.1 * UP,
                    boxes[i].get_center() + 0.1 * UP,
                    color=BLUE
                )
                self.play(Create(arrow_up), run_time=0.3)
            
            # Then, pair electrons
            if electrons_in_sublevel > max_electrons:
                for i in range(electrons_in_sublevel - max_electrons):
                    arrow_down = Arrow(
                        boxes[i].get_center() + 0.1 * DOWN,
                        boxes[i].get_bottom() + 0.1 * DOWN,
                        color=RED
                    )
                    self.play(Create(arrow_down), run_time=0.3)
            
            electrons_added += electrons_in_sublevel
    
    def demonstrate_aufbau_principle(self):
        """Demonstrate Aufbau principle"""
        principle_text = Text("Aufbau Principle: Fill lowest energy orbitals first", 
                            font_size=24, color=GREEN)
        principle_text.to_edge(DOWN)
        self.play(Write(principle_text))
        self.wait(2)
        self.play(FadeOut(principle_text))
    
    def demonstrate_hunds_rule(self):
        """Demonstrate Hund's rule"""
        rule_text = Text("Hund's Rule: Maximize unpaired electrons", 
                        font_size=24, color=BLUE)
        rule_text.to_edge(DOWN)
        self.play(Write(rule_text))
        self.wait(2)
        self.play(FadeOut(rule_text))
    
    def demonstrate_pauli_exclusion(self):
        """Demonstrate Pauli exclusion principle"""
        principle_text = Text("Pauli Exclusion: No two electrons can have same quantum numbers", 
                            font_size=20, color=ORANGE)
        principle_text.to_edge(DOWN)
        self.play(Write(principle_text))
        self.wait(2)
        self.play(FadeOut(principle_text))
    
    def get_atomic_number(self):
        """Get atomic number for element"""
        elements = {
            "hydrogen": 1, "helium": 2, "lithium": 3, "beryllium": 4,
            "boron": 5, "carbon": 6, "nitrogen": 7, "oxygen": 8,
            "fluorine": 9, "neon": 10, "sodium": 11, "magnesium": 12,
            "aluminum": 13, "silicon": 14, "phosphorus": 15, "sulfur": 16,
            "chlorine": 17, "argon": 18
        }
        return elements.get(self.element.lower(), 8)