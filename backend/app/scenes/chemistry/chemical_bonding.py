from manim import *
import numpy as np


class IonicBonding(Scene):
    """Visualizes ionic bonding with electron transfer"""
    
    def __init__(self, metal="sodium", nonmetal="chlorine", show_lattice=True,
                 show_energy=True, animation_speed=1.0, **kwargs):
        self.metal = metal
        self.nonmetal = nonmetal
        self.show_lattice = show_lattice
        self.show_energy = show_energy
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Ionic Bonding: {self.metal.title()} + {self.nonmetal.title()}", 
                    font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create atoms
        metal_atom, nonmetal_atom = self.create_atoms()
        
        # Show electron transfer
        self.animate_electron_transfer(metal_atom, nonmetal_atom)
        
        # Show ion formation
        self.show_ion_formation(metal_atom, nonmetal_atom)
        
        if self.show_energy:
            self.display_energy_changes()
        
        if self.show_lattice:
            self.show_ionic_lattice()
        
        self.wait(2)
    
    def create_atoms(self):
        """Create metal and nonmetal atoms"""
        # Metal atom (e.g., Na)
        metal_atom = VGroup()
        
        # Nucleus
        metal_nucleus = Circle(radius=0.4, color=RED, fill_opacity=1)
        metal_label = Text(self.get_element_symbol(self.metal), font_size=20, color=WHITE)
        metal_label.move_to(metal_nucleus)
        
        # Electron shells
        metal_shells = self.create_electron_configuration(self.metal)
        
        metal_atom.add(metal_nucleus, metal_label, metal_shells)
        metal_atom.shift(LEFT * 3)
        
        # Nonmetal atom (e.g., Cl)
        nonmetal_atom = VGroup()
        
        # Nucleus
        nonmetal_nucleus = Circle(radius=0.4, color=BLUE, fill_opacity=1)
        nonmetal_label = Text(self.get_element_symbol(self.nonmetal), font_size=20, color=WHITE)
        nonmetal_label.move_to(nonmetal_nucleus)
        
        # Electron shells
        nonmetal_shells = self.create_electron_configuration(self.nonmetal)
        
        nonmetal_atom.add(nonmetal_nucleus, nonmetal_label, nonmetal_shells)
        nonmetal_atom.shift(RIGHT * 3)
        
        self.play(Create(metal_atom), Create(nonmetal_atom))
        
        return metal_atom, nonmetal_atom
    
    def create_electron_configuration(self, element):
        """Create electron shells for an element"""
        shells = VGroup()
        
        # Get electron count
        electrons = self.get_electron_count(element)
        shell_config = self.get_shell_configuration(electrons)
        
        radius = 0.7
        for shell_electrons in shell_config:
            # Shell circle
            shell = Circle(radius=radius, color=GRAY, stroke_width=1)
            shells.add(shell)
            
            # Electrons
            angle_step = 2 * PI / shell_electrons
            for i in range(shell_electrons):
                angle = i * angle_step
                electron_pos = radius * np.array([np.cos(angle), np.sin(angle), 0])
                electron = Dot(electron_pos, radius=0.06, color=YELLOW)
                electron.shell_index = len(shells) - 1
                shells.add(electron)
            
            radius += 0.4
        
        return shells
    
    def animate_electron_transfer(self, metal_atom, nonmetal_atom):
        """Animate electron transfer from metal to nonmetal"""
        # Find valence electron(s) to transfer
        metal_shells = metal_atom[2]
        valence_electrons = []
        
        for mob in metal_shells:
            if isinstance(mob, Dot) and hasattr(mob, 'shell_index'):
                if mob.shell_index == self.get_valence_shell_index(self.metal):
                    valence_electrons.append(mob)
        
        if not valence_electrons:
            return
        
        # Transfer electron
        transfer_electron = valence_electrons[0]
        
        # Create path
        start_pos = transfer_electron.get_center()
        end_pos = nonmetal_atom.get_center() + RIGHT * 0.9
        
        path = ArcBetweenPoints(start_pos, end_pos, angle=PI/4)
        
        # Animate transfer
        self.play(
            MoveAlongPath(transfer_electron, path),
            run_time=2/self.animation_speed
        )
        
        # Add electron to nonmetal outer shell
        self.play(
            transfer_electron.animate.move_to(end_pos),
            run_time=0.5/self.animation_speed
        )
    
    def show_ion_formation(self, metal_atom, nonmetal_atom):
        """Show ion charges after electron transfer"""
        # Metal becomes positive ion
        metal_charge = Text("+", font_size=30, color=RED)
        metal_charge.next_to(metal_atom, UR)
        
        # Nonmetal becomes negative ion
        nonmetal_charge = Text("-", font_size=30, color=BLUE)
        nonmetal_charge.next_to(nonmetal_atom, UR)
        
        self.play(Write(metal_charge), Write(nonmetal_charge))
        
        # Show ion names
        metal_ion_name = Text(f"{self.metal.title()}⁺ ion", font_size=20)
        metal_ion_name.next_to(metal_atom, DOWN)
        
        nonmetal_ion_name = Text(f"{self.nonmetal.title()}⁻ ion", font_size=20)
        nonmetal_ion_name.next_to(nonmetal_atom, DOWN)
        
        self.play(Write(metal_ion_name), Write(nonmetal_ion_name))
        
        # Show electrostatic attraction
        attraction_arrow1 = Arrow(
            metal_atom.get_right() + 0.2 * RIGHT,
            nonmetal_atom.get_left() - 0.2 * LEFT,
            color=GREEN
        )
        attraction_arrow2 = Arrow(
            nonmetal_atom.get_left() - 0.2 * LEFT,
            metal_atom.get_right() + 0.2 * RIGHT,
            color=GREEN
        )
        
        attraction_label = Text("Electrostatic Attraction", font_size=16, color=GREEN)
        attraction_label.move_to((metal_atom.get_center() + nonmetal_atom.get_center()) / 2)
        attraction_label.shift(DOWN * 1.5)
        
        self.play(
            Create(attraction_arrow1),
            Create(attraction_arrow2),
            Write(attraction_label)
        )
    
    def display_energy_changes(self):
        """Show energy diagram for ionic bond formation"""
        # Create energy level diagram
        diagram = VGroup()
        
        # Initial state
        initial_line = Line(LEFT * 2, RIGHT * 2, color=WHITE)
        initial_line.shift(UP * 2)
        initial_label = Text("Separate atoms", font_size=14)
        initial_label.next_to(initial_line, RIGHT)
        
        # Ionization energy
        ionization_arrow = Arrow(
            initial_line.get_center(),
            initial_line.get_center() + UP * 1.5,
            color=RED
        )
        ionization_label = Text("Ionization\nEnergy", font_size=12, color=RED)
        ionization_label.next_to(ionization_arrow, LEFT)
        
        # Electron affinity
        affinity_arrow = Arrow(
            initial_line.get_center() + UP * 1.5,
            initial_line.get_center() + DOWN * 0.5,
            color=BLUE
        )
        affinity_label = Text("Electron\nAffinity", font_size=12, color=BLUE)
        affinity_label.next_to(affinity_arrow, RIGHT)
        
        # Final state
        final_line = Line(LEFT * 2, RIGHT * 2, color=GREEN)
        final_line.shift(DOWN * 0.5)
        final_label = Text("Ionic compound", font_size=14, color=GREEN)
        final_label.next_to(final_line, RIGHT)
        
        diagram.add(
            initial_line, initial_label,
            ionization_arrow, ionization_label,
            affinity_arrow, affinity_label,
            final_line, final_label
        )
        
        diagram.scale(0.7).to_edge(RIGHT).shift(UP)
        
        self.play(Create(diagram))
    
    def show_ionic_lattice(self):
        """Show ionic crystal lattice structure"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        lattice_title = Text("Ionic Crystal Lattice", font_size=28)
        lattice_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(lattice_title))
        
        # Create NaCl-type lattice
        lattice = VGroup()
        
        # Create 3x3x3 lattice
        positions = []
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if (i + j + k) % 2 == 0:
                        # Metal ion
                        ion = Sphere(radius=0.2, color=RED)
                        ion.move_to([i - 1, j - 1, k - 1])
                        ion.set_opacity(0.8)
                        lattice.add(ion)
                    else:
                        # Nonmetal ion
                        ion = Sphere(radius=0.25, color=BLUE)
                        ion.move_to([i - 1, j - 1, k - 1])
                        ion.set_opacity(0.8)
                        lattice.add(ion)
        
        lattice.scale(0.8)
        self.play(Create(lattice), run_time=3/self.animation_speed)
        
        # Rotate to show 3D structure
        self.play(
            Rotate(lattice, angle=PI/2, axis=UP),
            run_time=4/self.animation_speed
        )
        
        # Show coordination
        coord_text = Text("Coordination Number: 6", font_size=20)
        coord_text.to_corner(UR)
        self.play(Write(coord_text))
    
    def get_element_symbol(self, element):
        """Get element symbol"""
        symbols = {
            "sodium": "Na", "chlorine": "Cl", "potassium": "K",
            "fluorine": "F", "lithium": "Li", "bromine": "Br",
            "magnesium": "Mg", "oxygen": "O", "calcium": "Ca"
        }
        return symbols.get(element.lower(), "X")
    
    def get_electron_count(self, element):
        """Get electron count for element"""
        counts = {
            "sodium": 11, "chlorine": 17, "potassium": 19,
            "fluorine": 9, "lithium": 3, "bromine": 35,
            "magnesium": 12, "oxygen": 8, "calcium": 20
        }
        return counts.get(element.lower(), 1)
    
    def get_shell_configuration(self, electron_count):
        """Get electron shell configuration"""
        shells = []
        remaining = electron_count
        max_per_shell = [2, 8, 8, 18, 18, 32]
        
        for max_e in max_per_shell:
            if remaining <= 0:
                break
            electrons_in_shell = min(remaining, max_e)
            shells.append(electrons_in_shell)
            remaining -= electrons_in_shell
        
        return shells
    
    def get_valence_shell_index(self, element):
        """Get index of valence shell"""
        electrons = self.get_electron_count(element)
        config = self.get_shell_configuration(electrons)
        return len(config) - 1


class CovalentBonding(Scene):
    """Visualizes covalent bonding with electron sharing"""
    
    def __init__(self, molecule="water", show_orbitals=True, show_polarity=True,
                 bond_type="single", animation_speed=1.0, **kwargs):
        self.molecule = molecule
        self.show_orbitals = show_orbitals
        self.show_polarity = show_polarity
        self.bond_type = bond_type
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Covalent Bonding: {self.molecule.title()}", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create and animate based on molecule type
        if self.molecule == "water":
            self.create_water_molecule()
        elif self.molecule == "methane":
            self.create_methane_molecule()
        elif self.molecule == "oxygen":
            self.create_oxygen_molecule()
        elif self.molecule == "nitrogen":
            self.create_nitrogen_molecule()
        else:
            self.create_generic_molecule()
        
        if self.show_polarity and self.molecule in ["water", "ammonia", "hydrogen_chloride"]:
            self.show_molecular_polarity()
        
        self.wait(2)
    
    def create_water_molecule(self):
        """Create H2O molecule formation"""
        # Create atoms
        oxygen = self.create_atom("O", BLUE, position=ORIGIN)
        hydrogen1 = self.create_atom("H", WHITE, position=LEFT * 2 + UP)
        hydrogen2 = self.create_atom("H", WHITE, position=RIGHT * 2 + UP)
        
        self.play(Create(oxygen), Create(hydrogen1), Create(hydrogen2))
        
        # Move atoms together
        self.play(
            hydrogen1.animate.move_to(LEFT * 1.2 + UP * 0.5),
            hydrogen2.animate.move_to(RIGHT * 1.2 + UP * 0.5),
            run_time=1.5/self.animation_speed
        )
        
        # Show electron sharing
        self.show_electron_sharing(oxygen, [hydrogen1, hydrogen2])
        
        # Show bond angles
        angle_arc = Arc(
            start_angle=PI - 0.911,  # 104.5 degrees
            angle=0.911 * 2,
            radius=0.5,
            color=YELLOW
        )
        angle_label = Text("104.5°", font_size=16, color=YELLOW)
        angle_label.next_to(angle_arc, DOWN)
        
        self.play(Create(angle_arc), Write(angle_label))
        
        if self.show_orbitals:
            self.show_orbital_overlap(oxygen, [hydrogen1, hydrogen2])
    
    def create_methane_molecule(self):
        """Create CH4 molecule formation"""
        # Create atoms
        carbon = self.create_atom("C", BLACK, position=ORIGIN, text_color=WHITE)
        
        # Tetrahedral positions
        h_positions = [
            UP + RIGHT * 0.5,
            UP + LEFT * 0.5,
            DOWN + RIGHT * 0.5,
            DOWN + LEFT * 0.5
        ]
        
        hydrogens = []
        for i, pos in enumerate(h_positions):
            h = self.create_atom("H", WHITE, position=pos * 2)
            hydrogens.append(h)
        
        self.play(Create(carbon), *[Create(h) for h in hydrogens])
        
        # Move to tetrahedral arrangement
        self.play(*[h.animate.move_to(pos * 1.2) for h, pos in zip(hydrogens, h_positions)],
                 run_time=1.5/self.animation_speed)
        
        # Show bonds
        self.show_electron_sharing(carbon, hydrogens)
        
        # Show 3D rotation
        molecule = VGroup(carbon, *hydrogens)
        self.play(Rotate(molecule, angle=2*PI, axis=UP, run_time=3/self.animation_speed))
        
        # Show bond angles
        angle_label = Text("109.5° (Tetrahedral)", font_size=20, color=GREEN)
        angle_label.to_corner(UR)
        self.play(Write(angle_label))
    
    def create_oxygen_molecule(self):
        """Create O2 molecule with double bond"""
        # Create atoms
        oxygen1 = self.create_atom("O", BLUE, position=LEFT * 2)
        oxygen2 = self.create_atom("O", BLUE, position=RIGHT * 2)
        
        self.play(Create(oxygen1), Create(oxygen2))
        
        # Move together
        self.play(
            oxygen1.animate.move_to(LEFT * 0.8),
            oxygen2.animate.move_to(RIGHT * 0.8),
            run_time=1.5/self.animation_speed
        )
        
        # Show double bond
        self.show_double_bond(oxygen1, oxygen2)
        
        # Show molecular orbital diagram if requested
        if self.show_orbitals:
            self.show_mo_diagram()
    
    def create_nitrogen_molecule(self):
        """Create N2 molecule with triple bond"""
        # Create atoms
        nitrogen1 = self.create_atom("N", GREEN, position=LEFT * 2)
        nitrogen2 = self.create_atom("N", GREEN, position=RIGHT * 2)
        
        self.play(Create(nitrogen1), Create(nitrogen2))
        
        # Move together
        self.play(
            nitrogen1.animate.move_to(LEFT * 0.7),
            nitrogen2.animate.move_to(RIGHT * 0.7),
            run_time=1.5/self.animation_speed
        )
        
        # Show triple bond
        self.show_triple_bond(nitrogen1, nitrogen2)
        
        # Label bond strength
        bond_label = Text("Triple Bond\n(Very Strong)", font_size=16, color=PURPLE)
        bond_label.to_corner(UR)
        self.play(Write(bond_label))
    
    def create_atom(self, symbol, color, position, text_color=BLACK):
        """Create an atom representation"""
        atom = VGroup()
        
        # Nucleus
        nucleus = Circle(radius=0.3, color=color, fill_opacity=1)
        nucleus.move_to(position)
        
        # Symbol
        symbol_text = Text(symbol, font_size=20, color=text_color)
        symbol_text.move_to(nucleus)
        
        atom.add(nucleus, symbol_text)
        return atom
    
    def show_electron_sharing(self, central_atom, bonded_atoms):
        """Show shared electron pairs"""
        for bonded_atom in bonded_atoms:
            # Create shared electron pair
            midpoint = (central_atom.get_center() + bonded_atom.get_center()) / 2
            
            electron_pair = VGroup()
            e1 = Dot(midpoint + UP * 0.1, radius=0.05, color=YELLOW)
            e2 = Dot(midpoint + DOWN * 0.1, radius=0.05, color=YELLOW)
            electron_pair.add(e1, e2)
            
            # Create bond line
            bond = Line(
                central_atom.get_center(),
                bonded_atom.get_center(),
                stroke_width=3,
                color=GRAY
            )
            
            self.play(Create(bond), Create(electron_pair), run_time=0.5/self.animation_speed)
    
    def show_double_bond(self, atom1, atom2):
        """Show double bond between atoms"""
        # Two parallel lines
        offset = 0.1
        bond1 = Line(
            atom1.get_center() + UP * offset,
            atom2.get_center() + UP * offset,
            stroke_width=3,
            color=GRAY
        )
        bond2 = Line(
            atom1.get_center() + DOWN * offset,
            atom2.get_center() + DOWN * offset,
            stroke_width=3,
            color=GRAY
        )
        
        # Electron pairs
        midpoint = (atom1.get_center() + atom2.get_center()) / 2
        electrons = VGroup()
        for i in range(4):
            angle = i * PI / 2
            e = Dot(midpoint + 0.15 * np.array([np.cos(angle), np.sin(angle), 0]),
                   radius=0.04, color=YELLOW)
            electrons.add(e)
        
        self.play(Create(bond1), Create(bond2), Create(electrons),
                 run_time=1/self.animation_speed)
        
        # Label
        label = Text("Double Bond", font_size=16)
        label.next_to(VGroup(bond1, bond2), DOWN)
        self.play(Write(label))
    
    def show_triple_bond(self, atom1, atom2):
        """Show triple bond between atoms"""
        # Three parallel lines
        bonds = VGroup()
        offsets = [-0.12, 0, 0.12]
        
        for offset in offsets:
            bond = Line(
                atom1.get_center() + UP * offset,
                atom2.get_center() + UP * offset,
                stroke_width=2.5,
                color=GRAY
            )
            bonds.add(bond)
        
        # Electron pairs (6 electrons)
        midpoint = (atom1.get_center() + atom2.get_center()) / 2
        electrons = VGroup()
        for i in range(6):
            angle = i * PI / 3
            e = Dot(midpoint + 0.2 * np.array([np.cos(angle), np.sin(angle), 0]),
                   radius=0.03, color=YELLOW)
            electrons.add(e)
        
        self.play(Create(bonds), Create(electrons), run_time=1/self.animation_speed)
    
    def show_orbital_overlap(self, central_atom, bonded_atoms):
        """Show orbital overlap visualization"""
        overlap_title = Text("Orbital Overlap", font_size=20, color=PURPLE)
        overlap_title.to_corner(DL)
        self.play(Write(overlap_title))
        
        for bonded_atom in bonded_atoms:
            # Create overlapping circles to represent orbitals
            orbital1 = Circle(radius=0.4, color=BLUE, fill_opacity=0.3)
            orbital1.move_to(central_atom.get_center())
            
            orbital2 = Circle(radius=0.3, color=RED, fill_opacity=0.3)
            orbital2.move_to(bonded_atom.get_center())
            
            self.play(Create(orbital1), Create(orbital2), run_time=0.5/self.animation_speed)
            
            # Show overlap region
            overlap_region = Intersection(orbital1, orbital2, color=PURPLE, fill_opacity=0.5)
            self.play(Create(overlap_region))
    
    def show_molecular_polarity(self):
        """Show molecular polarity with dipole moments"""
        polarity_title = Text("Molecular Polarity", font_size=20, color=ORANGE)
        polarity_title.to_corner(DR)
        self.play(Write(polarity_title))
        
        if self.molecule == "water":
            # Show partial charges
            delta_neg = Text("δ-", font_size=16, color=BLUE)
            delta_neg.move_to(ORIGIN + UP * 0.5)
            
            delta_pos1 = Text("δ+", font_size=16, color=RED)
            delta_pos1.move_to(LEFT * 1.2 + DOWN * 0.3)
            
            delta_pos2 = Text("δ+", font_size=16, color=RED)
            delta_pos2.move_to(RIGHT * 1.2 + DOWN * 0.3)
            
            self.play(Write(delta_neg), Write(delta_pos1), Write(delta_pos2))
            
            # Show net dipole
            dipole_arrow = Arrow(
                ORIGIN + DOWN * 0.5,
                ORIGIN + UP * 0.8,
                color=ORANGE,
                stroke_width=4
            )
            dipole_label = Text("Net Dipole", font_size=14, color=ORANGE)
            dipole_label.next_to(dipole_arrow, RIGHT)
            
            self.play(Create(dipole_arrow), Write(dipole_label))
    
    def show_mo_diagram(self):
        """Show molecular orbital diagram for O2"""
        mo_title = Text("Molecular Orbital Diagram", font_size=20, color=GREEN)
        mo_title.to_edge(DOWN)
        self.play(Write(mo_title))
        
        # Create energy level diagram
        diagram = VGroup()
        
        # Atomic orbitals
        left_2p = Line(LEFT * 3 + UP * 0.5, LEFT * 2 + UP * 0.5, color=WHITE)
        right_2p = Line(RIGHT * 2 + UP * 0.5, RIGHT * 3 + UP * 0.5, color=WHITE)
        
        # Molecular orbitals
        sigma_2p = Line(LEFT + UP * 1.5, RIGHT + UP * 1.5, color=GREEN)
        pi_2p = Line(LEFT + UP * 0.8, RIGHT + UP * 0.8, color=BLUE)
        pi_star_2p = Line(LEFT + DOWN * 0.3, RIGHT + DOWN * 0.3, color=RED)
        sigma_star_2p = Line(LEFT + DOWN * 1, RIGHT + DOWN * 1, color=ORANGE)
        
        # Labels
        labels = VGroup(
            Text("2p", font_size=12).next_to(left_2p, LEFT),
            Text("2p", font_size=12).next_to(right_2p, RIGHT),
            Text("σ*2p", font_size=10).next_to(sigma_star_2p, LEFT),
            Text("π*2p", font_size=10).next_to(pi_star_2p, LEFT),
            Text("π2p", font_size=10).next_to(pi_2p, LEFT),
            Text("σ2p", font_size=10).next_to(sigma_2p, LEFT)
        )
        
        diagram.add(left_2p, right_2p, sigma_2p, pi_2p, pi_star_2p, sigma_star_2p, labels)
        diagram.scale(0.7).shift(DOWN * 2)
        
        self.play(Create(diagram))
        
        # Add electrons
        self.add_mo_electrons(diagram)
    
    def add_mo_electrons(self, diagram):
        """Add electrons to MO diagram"""
        # Simplified electron filling for O2
        electron_positions = [
            (0, 1.05),   # σ2p
            (0.1, 0.55), (-0.1, 0.55),  # π2p
            (0.1, -0.55), (-0.1, -0.55)  # π*2p (unpaired)
        ]
        
        for x, y in electron_positions:
            electron = Arrow(
                [x, y - 0.1, 0],
                [x, y + 0.1, 0],
                color=YELLOW,
                stroke_width=3
            )
            electron.shift(DOWN * 2)
            self.play(Create(electron), run_time=0.3/self.animation_speed)


class MetallicBonding(Scene):
    """Visualizes metallic bonding and properties"""
    
    def __init__(self, metal="copper", show_properties=True, show_band_theory=True,
                 animation_speed=1.0, **kwargs):
        self.metal = metal
        self.show_properties = show_properties
        self.show_band_theory = show_band_theory
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Metallic Bonding: {self.metal.title()}", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create metallic structure
        self.create_metallic_structure()
        
        # Show electron sea
        self.show_electron_sea()
        
        if self.show_properties:
            self.demonstrate_metallic_properties()
        
        if self.show_band_theory:
            self.show_band_structure()
        
        self.wait(2)
    
    def create_metallic_structure(self):
        """Create metallic crystal structure"""
        # Create metal cations in lattice
        self.cations = VGroup()
        
        # Create 4x4x2 lattice
        positions = []
        for i in range(4):
            for j in range(4):
                for k in range(2):
                    x = (i - 1.5) * 0.8
                    y = (j - 1.5) * 0.8
                    z = (k - 0.5) * 0.8
                    
                    cation = Sphere(radius=0.2, color=self.get_metal_color())
                    cation.move_to([x, y, z])
                    cation.set_opacity(0.8)
                    self.cations.add(cation)
                    positions.append([x, y, z])
        
        self.play(Create(self.cations), run_time=2/self.animation_speed)
        
        # Add metal ion labels
        label = Text(f"{self.get_metal_symbol()}⁺", font_size=16, color=WHITE)
        label.move_to(self.cations[0])
        self.play(Write(label))
    
    def show_electron_sea(self):
        """Show delocalized electron sea"""
        sea_label = Text("Delocalized Electron Sea", font_size=20, color=YELLOW)
        sea_label.to_corner(UR)
        self.play(Write(sea_label))
        
        # Create electron cloud
        electrons = VGroup()
        
        for _ in range(50):
            # Random position within the metal structure
            x = np.random.uniform(-2, 2)
            y = np.random.uniform(-2, 2)
            z = np.random.uniform(-0.8, 0.8)
            
            electron = Dot3D([x, y, z], radius=0.03, color=YELLOW)
            electron.set_opacity(0.6)
            electrons.add(electron)
        
        self.play(Create(electrons), run_time=1/self.animation_speed)
        
        # Animate electron movement
        self.animate_electron_motion(electrons)
    
    def animate_electron_motion(self, electrons):
        """Animate random motion of electrons"""
        animations = []
        
        for electron in electrons:
            # Random target position
            current_pos = electron.get_center()
            target_pos = current_pos + np.random.uniform(-0.5, 0.5, 3)
            
            # Keep within bounds
            target_pos[0] = np.clip(target_pos[0], -2, 2)
            target_pos[1] = np.clip(target_pos[1], -2, 2)
            target_pos[2] = np.clip(target_pos[2], -0.8, 0.8)
            
            animations.append(
                electron.animate.move_to(target_pos)
            )
        
        self.play(*animations, run_time=2/self.animation_speed)
    
    def demonstrate_metallic_properties(self):
        """Show properties arising from metallic bonding"""
        properties_title = Text("Metallic Properties", font_size=24, color=GREEN)
        properties_title.to_corner(DL)
        self.play(Write(properties_title))
        
        # 1. Electrical conductivity
        self.show_electrical_conductivity()
        
        # 2. Malleability
        self.show_malleability()
        
        # 3. Metallic luster
        self.show_metallic_luster()
    
    def show_electrical_conductivity(self):
        """Demonstrate electrical conductivity"""
        # Create voltage source
        battery = VGroup()
        battery_box = Rectangle(width=0.5, height=1, color=BLACK, fill_opacity=1)
        plus = Text("+", font_size=20, color=RED)
        minus = Text("-", font_size=20, color=BLUE)
        plus.move_to(battery_box.get_top() + DOWN * 0.2)
        minus.move_to(battery_box.get_bottom() + UP * 0.2)
        battery.add(battery_box, plus, minus)
        battery.to_edge(LEFT).shift(UP)
        
        self.play(Create(battery))
        
        # Show electron flow
        flow_arrows = VGroup()
        for i in range(3):
            arrow = Arrow(
                LEFT * (2 - i * 1.5),
                RIGHT * (2 - i * 1.5),
                color=YELLOW
            )
            arrow.shift(UP * 0.5)
            flow_arrows.add(arrow)
        
        conductivity_label = Text("Electrical Conductivity", font_size=16)
        conductivity_label.next_to(flow_arrows, DOWN)
        
        self.play(Create(flow_arrows), Write(conductivity_label))
        self.wait(1)
        self.play(FadeOut(battery), FadeOut(flow_arrows), FadeOut(conductivity_label))
    
    def show_malleability(self):
        """Demonstrate malleability"""
        # Create force arrows
        force_down = Arrow(UP * 2, UP * 0.5, color=RED, stroke_width=6)
        force_label = Text("Applied Force", font_size=16, color=RED)
        force_label.next_to(force_down, UP)
        
        self.play(Create(force_down), Write(force_label))
        
        # Deform the structure
        self.play(
            self.cations.animate.scale([1.2, 0.8, 1]),
            run_time=2/self.animation_speed
        )
        
        # Show layers sliding
        sliding_label = Text("Layers slide past each other", font_size=16)
        sliding_label.to_edge(DOWN)
        self.play(Write(sliding_label))
        
        self.wait(1)
        self.play(
            FadeOut(force_down), FadeOut(force_label), FadeOut(sliding_label),
            self.cations.animate.scale([0.833, 1.25, 1])  # Reset shape
        )
    
    def show_metallic_luster(self):
        """Show metallic luster property"""
        luster_label = Text("Metallic Luster", font_size=16, color=YELLOW)
        luster_label.to_edge(RIGHT).shift(DOWN)
        self.play(Write(luster_label))
        
        # Create light ray
        light_ray = Arrow(
            UP * 2 + LEFT * 2,
            ORIGIN,
            color=YELLOW,
            stroke_width=3
        )
        
        # Create reflected ray
        reflected_ray = Arrow(
            ORIGIN,
            UP * 2 + RIGHT * 2,
            color=YELLOW,
            stroke_width=3
        )
        
        self.play(Create(light_ray))
        self.play(Create(reflected_ray))
        
        explanation = Text("Free electrons interact with light", font_size=14)
        explanation.next_to(luster_label, DOWN)
        self.play(Write(explanation))
        
        self.wait(1)
        self.play(FadeOut(light_ray), FadeOut(reflected_ray), 
                 FadeOut(luster_label), FadeOut(explanation))
    
    def show_band_structure(self):
        """Show band theory of metals"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        band_title = Text("Band Theory of Metals", font_size=28)
        band_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(band_title))
        
        # Create energy band diagram
        diagram = VGroup()
        
        # Valence band
        valence_band = Rectangle(width=3, height=1, color=BLUE, fill_opacity=0.7)
        valence_band.shift(DOWN)
        valence_label = Text("Valence Band", font_size=16)
        valence_label.move_to(valence_band)
        
        # Conduction band (overlapping)
        conduction_band = Rectangle(width=3, height=1, color=GREEN, fill_opacity=0.5)
        conduction_band.shift(DOWN * 0.3)
        conduction_label = Text("Conduction Band", font_size=16)
        conduction_label.move_to(conduction_band.get_top() + UP * 0.3)
        
        # Fermi level
        fermi_level = DashedLine(LEFT * 2, RIGHT * 2, color=YELLOW)
        fermi_level.shift(DOWN * 0.5)
        fermi_label = Text("Fermi Level", font_size=14, color=YELLOW)
        fermi_label.next_to(fermi_level, RIGHT)
        
        diagram.add(
            valence_band, valence_label,
            conduction_band, conduction_label,
            fermi_level, fermi_label
        )
        
        self.play(Create(diagram))
        
        # Show electron promotion
        electron = Dot(valence_band.get_center(), color=YELLOW)
        self.play(Create(electron))
        self.play(
            electron.animate.move_to(conduction_band.get_center()),
            run_time=1/self.animation_speed
        )
        
        # Explanation
        explanation = Text(
            "Overlapping bands allow easy electron movement",
            font_size=18,
            color=WHITE
        )
        explanation.to_edge(DOWN)
        self.play(Write(explanation))
    
    def get_metal_color(self):
        """Get color for different metals"""
        colors = {
            "copper": ORANGE,
            "iron": GRAY,
            "gold": YELLOW,
            "silver": WHITE,
            "aluminum": LIGHT_GRAY
        }
        return colors.get(self.metal.lower(), GRAY)
    
    def get_metal_symbol(self):
        """Get chemical symbol for metal"""
        symbols = {
            "copper": "Cu",
            "iron": "Fe",
            "gold": "Au",
            "silver": "Ag",
            "aluminum": "Al"
        }
        return symbols.get(self.metal.lower(), "M")


class HybridizationVisualization(Scene):
    """Visualizes orbital hybridization"""
    
    def __init__(self, hybridization_type="sp3", molecule="methane", 
                 show_process=True, **kwargs):
        self.hybridization_type = hybridization_type
        self.molecule = molecule
        self.show_process = show_process
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"{self.hybridization_type} Hybridization: {self.molecule.title()}", 
                    font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        if self.show_process:
            self.show_hybridization_process()
        
        # Show final hybrid orbitals
        self.show_hybrid_orbitals()
        
        # Show molecular geometry
        self.show_molecular_geometry()
        
        self.wait(2)
    
    def show_hybridization_process(self):
        """Animate the hybridization process"""
        process_title = Text("Hybridization Process", font_size=24, color=GREEN)
        process_title.to_corner(UL)
        self.play(Write(process_title))
        
        # Show unhybridized orbitals
        unhybridized = self.create_unhybridized_orbitals()
        self.play(Create(unhybridized))
        
        # Show mixing arrow
        arrow = Arrow(LEFT, RIGHT, color=YELLOW)
        arrow.next_to(unhybridized, RIGHT)
        mixing_label = Text("Mixing", font_size=16, color=YELLOW)
        mixing_label.next_to(arrow, UP)
        
        self.play(Create(arrow), Write(mixing_label))
        
        # Show hybrid orbitals
        hybridized = self.create_hybrid_orbital_diagram()
        hybridized.next_to(arrow, RIGHT)
        self.play(Create(hybridized))
        
        self.wait(2)
        self.play(FadeOut(unhybridized), FadeOut(arrow), FadeOut(mixing_label),
                 FadeOut(hybridized), FadeOut(process_title))
    
    def create_unhybridized_orbitals(self):
        """Create unhybridized orbital representation"""
        orbitals = VGroup()
        
        if self.hybridization_type == "sp3":
            # One s and three p orbitals
            s_orbital = Circle(radius=0.3, color=BLUE, fill_opacity=0.5)
            s_label = Text("2s", font_size=14)
            s_label.next_to(s_orbital, DOWN)
            
            p_orbitals = VGroup()
            for i in range(3):
                p_orbital = self.create_p_orbital_shape()
                p_orbital.shift(RIGHT * (i + 1) * 0.8)
                p_label = Text(f"2p{['x', 'y', 'z'][i]}", font_size=12)
                p_label.next_to(p_orbital, DOWN)
                p_orbitals.add(VGroup(p_orbital, p_label))
            
            orbitals.add(VGroup(s_orbital, s_label), p_orbitals)
        
        orbitals.arrange(RIGHT, buff=0.5)
        orbitals.shift(LEFT * 2)
        return orbitals
    
    def create_p_orbital_shape(self):
        """Create p-orbital dumbbell shape"""
        lobe1 = Ellipse(width=0.3, height=0.5, color=RED, fill_opacity=0.5)
        lobe1.shift(UP * 0.25)
        lobe2 = Ellipse(width=0.3, height=0.5, color=ORANGE, fill_opacity=0.5)
        lobe2.shift(DOWN * 0.25)
        return VGroup(lobe1, lobe2)
    
    def create_hybrid_orbital_diagram(self):
        """Create hybrid orbital diagram"""
        hybrids = VGroup()
        
        if self.hybridization_type == "sp3":
            num_hybrids = 4
            label = "sp³"
        elif self.hybridization_type == "sp2":
            num_hybrids = 3
            label = "sp²"
        elif self.hybridization_type == "sp":
            num_hybrids = 2
            label = "sp"
        else:
            num_hybrids = 4
            label = "sp³"
        
        for i in range(num_hybrids):
            hybrid = self.create_hybrid_orbital_shape()
            hybrid.shift(RIGHT * i * 0.8)
            h_label = Text(label, font_size=12)
            h_label.next_to(hybrid, DOWN)
            hybrids.add(VGroup(hybrid, h_label))
        
        hybrids.arrange(RIGHT, buff=0.3)
        return hybrids
    
    def create_hybrid_orbital_shape(self):
        """Create hybrid orbital shape (teardrop)"""
        # Create custom teardrop shape
        teardrop = VMobject()
        teardrop.set_points_as_corners([
            [0, 0.3, 0],
            [0.2, 0.2, 0],
            [0.3, 0, 0],
            [0.2, -0.2, 0],
            [0, -0.3, 0],
            [-0.1, -0.2, 0],
            [-0.15, 0, 0],
            [-0.1, 0.2, 0],
            [0, 0.3, 0]
        ])
        teardrop.set_fill(PURPLE, opacity=0.5)
        teardrop.set_stroke(PURPLE, width=2)
        return teardrop
    
    def show_hybrid_orbitals(self):
        """Show 3D arrangement of hybrid orbitals"""
        orbital_title = Text("Hybrid Orbital Arrangement", font_size=24, color=BLUE)
        orbital_title.to_corner(UR)
        self.play(Write(orbital_title))
        
        if self.hybridization_type == "sp3":
            self.show_tetrahedral_orbitals()
        elif self.hybridization_type == "sp2":
            self.show_trigonal_planar_orbitals()
        elif self.hybridization_type == "sp":
            self.show_linear_orbitals()
    
    def show_tetrahedral_orbitals(self):
        """Show tetrahedral sp3 orbitals"""
        # Central atom
        center = Dot(ORIGIN, radius=0.1, color=WHITE)
        self.play(Create(center))
        
        # Four hybrid orbitals pointing to tetrahedral vertices
        orbital_directions = [
            np.array([1, 1, 1]),
            np.array([1, -1, -1]),
            np.array([-1, 1, -1]),
            np.array([-1, -1, 1])
        ]
        
        orbitals = VGroup()
        for direction in orbital_directions:
            normalized_dir = direction / np.linalg.norm(direction)
            orbital = self.create_3d_hybrid_orbital(normalized_dir)
            orbitals.add(orbital)
        
        self.play(Create(orbitals))
        
        # Rotate to show 3D structure
        structure = VGroup(center, orbitals)
        self.play(Rotate(structure, angle=2*PI, axis=UP, run_time=4))
    
    def show_trigonal_planar_orbitals(self):
        """Show trigonal planar sp2 orbitals"""
        # Central atom
        center = Dot(ORIGIN, radius=0.1, color=WHITE)
        self.play(Create(center))
        
        # Three hybrid orbitals in plane
        angles = [0, 2*PI/3, 4*PI/3]
        orbitals = VGroup()
        
        for angle in angles:
            direction = np.array([np.cos(angle), np.sin(angle), 0])
            orbital = self.create_3d_hybrid_orbital(direction)
            orbitals.add(orbital)
        
        # One unhybridized p orbital
        p_orbital = self.create_p_orbital_3d()
        
        self.play(Create(orbitals), Create(p_orbital))
        
        # Show 120° angles
        angle_label = Text("120°", font_size=16, color=YELLOW)
        angle_label.to_corner(DR)
        self.play(Write(angle_label))
    
    def show_linear_orbitals(self):
        """Show linear sp orbitals"""
        # Central atom
        center = Dot(ORIGIN, radius=0.1, color=WHITE)
        self.play(Create(center))
        
        # Two hybrid orbitals
        orbital1 = self.create_3d_hybrid_orbital(np.array([1, 0, 0]))
        orbital2 = self.create_3d_hybrid_orbital(np.array([-1, 0, 0]))
        
        # Two unhybridized p orbitals
        p_orbital1 = self.create_p_orbital_3d(axis="y")
        p_orbital2 = self.create_p_orbital_3d(axis="z")
        
        self.play(Create(orbital1), Create(orbital2), 
                 Create(p_orbital1), Create(p_orbital2))
        
        # Show 180° angle
        angle_label = Text("180°", font_size=16, color=YELLOW)
        angle_label.to_corner(DR)
        self.play(Write(angle_label))
    
    def create_3d_hybrid_orbital(self, direction):
        """Create 3D hybrid orbital in given direction"""
        # Create teardrop shape pointing in direction
        orbital = Sphere(radius=0.6, resolution=(10, 10))
        orbital.apply_matrix([[0.5, 0, 0], [0, 0.3, 0], [0, 0, 0.3]])
        
        # Orient in the given direction
        if not np.array_equal(direction, [1, 0, 0]):
            axis = np.cross([1, 0, 0], direction)
            if np.linalg.norm(axis) > 0.001:
                axis = axis / np.linalg.norm(axis)
                angle = np.arccos(np.dot([1, 0, 0], direction))
                orbital.rotate(angle, axis=axis)
        
        orbital.shift(direction * 0.5)
        orbital.set_color(PURPLE)
        orbital.set_opacity(0.6)
        
        return orbital
    
    def create_p_orbital_3d(self, axis="z"):
        """Create 3D p orbital along specified axis"""
        # Two lobes
        lobe1 = Sphere(radius=0.4, resolution=(8, 8))
        lobe2 = Sphere(radius=0.4, resolution=(8, 8))
        
        if axis == "z":
            lobe1.shift(UP * 0.6)
            lobe2.shift(DOWN * 0.6)
        elif axis == "y":
            lobe1.shift(OUT * 0.6)
            lobe2.shift(IN * 0.6)
        else:
            lobe1.shift(RIGHT * 0.6)
            lobe2.shift(LEFT * 0.6)
        
        lobe1.set_color(BLUE)
        lobe2.set_color(ORANGE)
        lobe1.set_opacity(0.5)
        lobe2.set_opacity(0.5)
        
        return VGroup(lobe1, lobe2)
    
    def show_molecular_geometry(self):
        """Show the resulting molecular geometry"""
        geometry_title = Text("Molecular Geometry", font_size=24, color=GREEN)
        geometry_title.to_edge(DOWN)
        self.play(Write(geometry_title))
        
        if self.molecule == "methane":
            geometry_label = Text("Tetrahedral", font_size=20)
        elif self.molecule == "ethylene":
            geometry_label = Text("Trigonal Planar", font_size=20)
        elif self.molecule == "acetylene":
            geometry_label = Text("Linear", font_size=20)
        else:
            geometry_label = Text(f"{self.molecule.title()}", font_size=20)
        
        geometry_label.next_to(geometry_title, UP)
        self.play(Write(geometry_label))