from manim import *
import numpy as np


class VSEPRTheory(Scene):
    """Visualizes VSEPR theory and molecular shapes"""
    
    def __init__(self, electron_pairs=4, lone_pairs=0, show_theory=True,
                 show_examples=True, animation_speed=1.0, **kwargs):
        self.electron_pairs = electron_pairs
        self.lone_pairs = lone_pairs
        self.bonding_pairs = electron_pairs - lone_pairs
        self.show_theory = show_theory
        self.show_examples = show_examples
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("VSEPR Theory: Molecular Geometry", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        if self.show_theory:
            self.explain_vsepr_theory()
        
        # Show molecular geometry based on electron pairs
        self.show_molecular_shape()
        
        if self.show_examples:
            self.show_real_examples()
        
        self.wait(2)
    
    def explain_vsepr_theory(self):
        """Explain VSEPR theory principles"""
        theory_text = VGroup(
            Text("Valence Shell Electron Pair Repulsion Theory", font_size=24, color=YELLOW),
            Text("• Electron pairs repel each other", font_size=18),
            Text("• They arrange to minimize repulsion", font_size=18),
            Text("• Lone pairs repel more than bonding pairs", font_size=18, color=ORANGE)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        theory_text.to_corner(UL)
        self.play(Write(theory_text))
        self.wait(3)
        self.play(FadeOut(theory_text))
    
    def show_molecular_shape(self):
        """Show molecular shape based on electron configuration"""
        # Determine geometry
        geometry = self.determine_geometry()
        
        # Create central atom
        central_atom = self.create_central_atom()
        self.play(Create(central_atom))
        
        # Add electron pairs
        electron_positions = self.get_electron_positions(geometry)
        electron_groups = self.create_electron_groups(electron_positions)
        self.play(Create(electron_groups))
        
        # Show shape name and angles
        self.display_geometry_info(geometry)
        
        # Animate rotation to show 3D structure
        molecule = VGroup(central_atom, electron_groups)
        self.play(Rotate(molecule, angle=2*PI, axis=UP, run_time=4/self.animation_speed))
    
    def determine_geometry(self):
        """Determine molecular geometry based on electron pairs"""
        geometries = {
            (2, 0): "linear",
            (3, 0): "trigonal_planar",
            (3, 1): "bent",
            (4, 0): "tetrahedral",
            (4, 1): "trigonal_pyramidal",
            (4, 2): "bent",
            (5, 0): "trigonal_bipyramidal",
            (5, 1): "seesaw",
            (5, 2): "t_shaped",
            (5, 3): "linear",
            (6, 0): "octahedral",
            (6, 1): "square_pyramidal",
            (6, 2): "square_planar"
        }
        
        return geometries.get((self.electron_pairs, self.lone_pairs), "unknown")
    
    def create_central_atom(self):
        """Create central atom representation"""
        atom = Sphere(radius=0.3, color=BLUE)
        atom.set_opacity(0.9)
        
        label = Text("A", font_size=20, color=WHITE)
        label.move_to(atom)
        
        return VGroup(atom, label)
    
    def get_electron_positions(self, geometry):
        """Get 3D positions for electron pairs based on geometry"""
        positions = []
        
        if geometry == "linear":
            positions = [
                np.array([1, 0, 0]),
                np.array([-1, 0, 0])
            ]
        
        elif geometry == "trigonal_planar":
            angles = [0, 2*PI/3, 4*PI/3]
            positions = [
                np.array([np.cos(a), np.sin(a), 0]) for a in angles
            ]
        
        elif geometry == "bent" and self.electron_pairs == 3:
            angles = [0, 2*PI/3, 4*PI/3]
            all_pos = [np.array([np.cos(a), np.sin(a), 0]) for a in angles]
            positions = all_pos[:2] + [all_pos[2]]  # Last is lone pair
        
        elif geometry == "tetrahedral":
            # Tetrahedral vertices
            positions = [
                np.array([1, 1, 1]) / np.sqrt(3),
                np.array([1, -1, -1]) / np.sqrt(3),
                np.array([-1, 1, -1]) / np.sqrt(3),
                np.array([-1, -1, 1]) / np.sqrt(3)
            ]
        
        elif geometry == "trigonal_pyramidal":
            # Tetrahedral with one lone pair
            tet_pos = [
                np.array([1, 1, 1]) / np.sqrt(3),
                np.array([1, -1, -1]) / np.sqrt(3),
                np.array([-1, 1, -1]) / np.sqrt(3),
                np.array([-1, -1, 1]) / np.sqrt(3)
            ]
            positions = tet_pos[:3] + [tet_pos[3]]  # Last is lone pair
        
        elif geometry == "bent" and self.electron_pairs == 4:
            # Tetrahedral with two lone pairs
            tet_pos = [
                np.array([1, 1, 1]) / np.sqrt(3),
                np.array([1, -1, -1]) / np.sqrt(3),
                np.array([-1, 1, -1]) / np.sqrt(3),
                np.array([-1, -1, 1]) / np.sqrt(3)
            ]
            positions = tet_pos[:2] + tet_pos[2:]  # Last two are lone pairs
        
        elif geometry == "trigonal_bipyramidal":
            # Equatorial positions
            eq_angles = [0, 2*PI/3, 4*PI/3]
            positions = [np.array([np.cos(a), np.sin(a), 0]) for a in eq_angles]
            # Axial positions
            positions.extend([
                np.array([0, 0, 1]),
                np.array([0, 0, -1])
            ])
        
        elif geometry == "octahedral":
            positions = [
                np.array([1, 0, 0]), np.array([-1, 0, 0]),
                np.array([0, 1, 0]), np.array([0, -1, 0]),
                np.array([0, 0, 1]), np.array([0, 0, -1])
            ]
        
        # Scale positions
        return [pos * 1.5 for pos in positions]
    
    def create_electron_groups(self, positions):
        """Create bonding and lone pair representations"""
        groups = VGroup()
        
        # Add bonding pairs
        for i in range(self.bonding_pairs):
            if i < len(positions):
                bond_group = self.create_bonding_pair(positions[i])
                groups.add(bond_group)
        
        # Add lone pairs
        for i in range(self.lone_pairs):
            lone_pair_idx = self.bonding_pairs + i
            if lone_pair_idx < len(positions):
                lone_pair = self.create_lone_pair(positions[lone_pair_idx])
                groups.add(lone_pair)
        
        return groups
    
    def create_bonding_pair(self, position):
        """Create bonding pair visualization"""
        # Bond line
        bond = Line(ORIGIN, position * 0.8, stroke_width=4, color=GRAY)
        
        # Bonded atom
        atom = Sphere(radius=0.2, color=GREEN)
        atom.move_to(position)
        atom.set_opacity(0.8)
        
        # Atom label
        label = Text("X", font_size=16, color=WHITE)
        label.move_to(atom)
        
        return VGroup(bond, atom, label)
    
    def create_lone_pair(self, position):
        """Create lone pair visualization"""
        # Two dots representing lone pair
        pair = VGroup()
        
        dot1 = Sphere(radius=0.08, color=YELLOW)
        dot2 = Sphere(radius=0.08, color=YELLOW)
        
        # Position dots perpendicular to radial direction
        offset = np.cross(position, [0, 0, 1])
        if np.linalg.norm(offset) < 0.1:
            offset = np.cross(position, [1, 0, 0])
        offset = offset / np.linalg.norm(offset) * 0.15
        
        dot1.move_to(position * 0.7 + offset)
        dot2.move_to(position * 0.7 - offset)
        
        pair.add(dot1, dot2)
        return pair
    
    def display_geometry_info(self, geometry):
        """Display geometry name and bond angles"""
        info = self.get_geometry_info(geometry)
        
        # Geometry name
        name_text = Text(f"Shape: {info['name']}", font_size=24, color=GREEN)
        name_text.to_corner(UR)
        
        # Bond angles
        angle_text = Text(f"Bond Angles: {info['angles']}", font_size=20, color=YELLOW)
        angle_text.next_to(name_text, DOWN)
        
        # Notation
        notation_text = Text(f"Notation: AX{self.bonding_pairs}E{self.lone_pairs}", 
                           font_size=18, color=BLUE)
        notation_text.next_to(angle_text, DOWN)
        
        self.play(Write(name_text), Write(angle_text), Write(notation_text))
    
    def get_geometry_info(self, geometry):
        """Get geometry information"""
        info_map = {
            "linear": {"name": "Linear", "angles": "180°"},
            "trigonal_planar": {"name": "Trigonal Planar", "angles": "120°"},
            "bent": {"name": "Bent", "angles": "~119°" if self.electron_pairs == 3 else "~104.5°"},
            "tetrahedral": {"name": "Tetrahedral", "angles": "109.5°"},
            "trigonal_pyramidal": {"name": "Trigonal Pyramidal", "angles": "~107°"},
            "trigonal_bipyramidal": {"name": "Trigonal Bipyramidal", "angles": "90°, 120°"},
            "seesaw": {"name": "Seesaw", "angles": "~90°, ~120°"},
            "t_shaped": {"name": "T-shaped", "angles": "~90°"},
            "octahedral": {"name": "Octahedral", "angles": "90°"},
            "square_pyramidal": {"name": "Square Pyramidal", "angles": "~90°"},
            "square_planar": {"name": "Square Planar", "angles": "90°"}
        }
        
        return info_map.get(geometry, {"name": "Unknown", "angles": "N/A"})
    
    def show_real_examples(self):
        """Show real molecular examples"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        examples_title = Text("Real Molecular Examples", font_size=28)
        examples_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(examples_title))
        
        # Get examples for current geometry
        geometry = self.determine_geometry()
        examples = self.get_molecular_examples(geometry)
        
        # Display examples
        example_group = VGroup()
        for i, (formula, name) in enumerate(examples[:3]):  # Show up to 3 examples
            example_text = Text(f"{formula} - {name}", font_size=20)
            example_group.add(example_text)
        
        example_group.arrange(DOWN, buff=0.5)
        example_group.move_to(ORIGIN)
        
        self.play(Write(example_group))
    
    def get_molecular_examples(self, geometry):
        """Get real molecular examples for each geometry"""
        examples = {
            "linear": [("CO₂", "Carbon dioxide"), ("HCN", "Hydrogen cyanide"), 
                      ("BeF₂", "Beryllium fluoride")],
            "trigonal_planar": [("BF₃", "Boron trifluoride"), ("SO₃", "Sulfur trioxide"),
                               ("NO₃⁻", "Nitrate ion")],
            "bent": [("H₂O", "Water"), ("SO₂", "Sulfur dioxide"), 
                    ("O₃", "Ozone")],
            "tetrahedral": [("CH₄", "Methane"), ("CCl₄", "Carbon tetrachloride"),
                           ("NH₄⁺", "Ammonium ion")],
            "trigonal_pyramidal": [("NH₃", "Ammonia"), ("PH₃", "Phosphine"),
                                  ("H₃O⁺", "Hydronium ion")],
            "trigonal_bipyramidal": [("PF₅", "Phosphorus pentafluoride"), 
                                    ("PCl₅", "Phosphorus pentachloride")],
            "octahedral": [("SF₆", "Sulfur hexafluoride"), ("PCl₆⁻", "Hexachlorophosphate")]
        }
        
        return examples.get(geometry, [("Unknown", "Unknown molecule")])


class MolecularPolarity(Scene):
    """Visualizes molecular polarity and dipole moments"""
    
    def __init__(self, molecule="water", show_electronegativity=True,
                 show_dipole_vectors=True, show_net_dipole=True, **kwargs):
        self.molecule = molecule
        self.show_electronegativity = show_electronegativity
        self.show_dipole_vectors = show_dipole_vectors
        self.show_net_dipole = show_net_dipole
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Molecular Polarity: {self.molecule.title()}", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create molecule
        molecule_group = self.create_molecule()
        self.play(Create(molecule_group))
        
        if self.show_electronegativity:
            self.display_electronegativity_values()
        
        if self.show_dipole_vectors:
            self.show_bond_dipoles(molecule_group)
        
        if self.show_net_dipole:
            self.show_net_molecular_dipole()
        
        # Classify polarity
        self.classify_polarity()
        
        self.wait(2)
    
    def create_molecule(self):
        """Create molecular structure"""
        if self.molecule == "water":
            return self.create_water()
        elif self.molecule == "carbon_dioxide":
            return self.create_co2()
        elif self.molecule == "ammonia":
            return self.create_ammonia()
        elif self.molecule == "methane":
            return self.create_methane()
        elif self.molecule == "boron_trifluoride":
            return self.create_bf3()
        else:
            return self.create_water()  # Default
    
    def create_water(self):
        """Create water molecule"""
        # Oxygen
        oxygen = Sphere(radius=0.3, color=BLUE)
        oxygen.set_opacity(0.9)
        o_label = Text("O", font_size=20, color=WHITE)
        o_label.move_to(oxygen)
        
        # Hydrogens
        h1_pos = np.array([-1, -0.8, 0])
        h2_pos = np.array([1, -0.8, 0])
        
        hydrogen1 = Sphere(radius=0.2, color=WHITE)
        hydrogen1.move_to(h1_pos)
        h1_label = Text("H", font_size=16, color=BLACK)
        h1_label.move_to(hydrogen1)
        
        hydrogen2 = Sphere(radius=0.2, color=WHITE)
        hydrogen2.move_to(h2_pos)
        h2_label = Text("H", font_size=16, color=BLACK)
        h2_label.move_to(hydrogen2)
        
        # Bonds
        bond1 = Line(ORIGIN, h1_pos * 0.8, stroke_width=4, color=GRAY)
        bond2 = Line(ORIGIN, h2_pos * 0.8, stroke_width=4, color=GRAY)
        
        # Store atom positions for dipole calculations
        self.atom_positions = {
            "O": ORIGIN,
            "H1": h1_pos,
            "H2": h2_pos
        }
        self.bonds = [("O", "H1"), ("O", "H2")]
        
        return VGroup(oxygen, o_label, hydrogen1, h1_label, 
                     hydrogen2, h2_label, bond1, bond2)
    
    def create_co2(self):
        """Create CO2 molecule"""
        # Carbon
        carbon = Sphere(radius=0.25, color=BLACK)
        carbon.set_opacity(0.9)
        c_label = Text("C", font_size=18, color=WHITE)
        c_label.move_to(carbon)
        
        # Oxygens
        o1_pos = np.array([-1.5, 0, 0])
        o2_pos = np.array([1.5, 0, 0])
        
        oxygen1 = Sphere(radius=0.3, color=RED)
        oxygen1.move_to(o1_pos)
        o1_label = Text("O", font_size=20, color=WHITE)
        o1_label.move_to(oxygen1)
        
        oxygen2 = Sphere(radius=0.3, color=RED)
        oxygen2.move_to(o2_pos)
        o2_label = Text("O", font_size=20, color=WHITE)
        o2_label.move_to(oxygen2)
        
        # Double bonds
        bond1_up = Line(ORIGIN + 0.1 * UP, o1_pos * 0.8 + 0.1 * UP, stroke_width=3)
        bond1_down = Line(ORIGIN - 0.1 * UP, o1_pos * 0.8 - 0.1 * UP, stroke_width=3)
        bond2_up = Line(ORIGIN + 0.1 * UP, o2_pos * 0.8 + 0.1 * UP, stroke_width=3)
        bond2_down = Line(ORIGIN - 0.1 * UP, o2_pos * 0.8 - 0.1 * UP, stroke_width=3)
        
        self.atom_positions = {
            "C": ORIGIN,
            "O1": o1_pos,
            "O2": o2_pos
        }
        self.bonds = [("C", "O1"), ("C", "O2")]
        
        return VGroup(carbon, c_label, oxygen1, o1_label, oxygen2, o2_label,
                     bond1_up, bond1_down, bond2_up, bond2_down)
    
    def create_ammonia(self):
        """Create ammonia molecule"""
        # Nitrogen
        nitrogen = Sphere(radius=0.3, color=GREEN)
        nitrogen.set_opacity(0.9)
        n_label = Text("N", font_size=20, color=WHITE)
        n_label.move_to(nitrogen)
        
        # Hydrogens (pyramidal arrangement)
        h_positions = [
            np.array([-0.8, -0.8, 0.5]),
            np.array([0.8, -0.8, 0.5]),
            np.array([0, -0.8, -1])
        ]
        
        hydrogens = VGroup()
        h_labels = VGroup()
        bonds = VGroup()
        
        for i, pos in enumerate(h_positions):
            h = Sphere(radius=0.2, color=WHITE)
            h.move_to(pos)
            h_label = Text("H", font_size=16, color=BLACK)
            h_label.move_to(h)
            
            bond = Line(ORIGIN, pos * 0.8, stroke_width=4, color=GRAY)
            
            hydrogens.add(h)
            h_labels.add(h_label)
            bonds.add(bond)
        
        self.atom_positions = {
            "N": ORIGIN,
            "H1": h_positions[0],
            "H2": h_positions[1],
            "H3": h_positions[2]
        }
        self.bonds = [("N", "H1"), ("N", "H2"), ("N", "H3")]
        
        return VGroup(nitrogen, n_label, hydrogens, h_labels, bonds)
    
    def create_methane(self):
        """Create methane molecule"""
        # Carbon
        carbon = Sphere(radius=0.25, color=BLACK)
        carbon.set_opacity(0.9)
        c_label = Text("C", font_size=18, color=WHITE)
        c_label.move_to(carbon)
        
        # Hydrogens (tetrahedral)
        h_positions = [
            np.array([1, 1, 1]) / np.sqrt(3),
            np.array([1, -1, -1]) / np.sqrt(3),
            np.array([-1, 1, -1]) / np.sqrt(3),
            np.array([-1, -1, 1]) / np.sqrt(3)
        ]
        
        hydrogens = VGroup()
        h_labels = VGroup()
        bonds = VGroup()
        
        for i, pos in enumerate(h_positions):
            h = Sphere(radius=0.2, color=WHITE)
            h.move_to(pos * 1.2)
            h_label = Text("H", font_size=16, color=BLACK)
            h_label.move_to(h)
            
            bond = Line(ORIGIN, pos, stroke_width=4, color=GRAY)
            
            hydrogens.add(h)
            h_labels.add(h_label)
            bonds.add(bond)
        
        self.atom_positions = {
            "C": ORIGIN,
            "H1": h_positions[0] * 1.2,
            "H2": h_positions[1] * 1.2,
            "H3": h_positions[2] * 1.2,
            "H4": h_positions[3] * 1.2
        }
        self.bonds = [("C", "H1"), ("C", "H2"), ("C", "H3"), ("C", "H4")]
        
        return VGroup(carbon, c_label, hydrogens, h_labels, bonds)
    
    def create_bf3(self):
        """Create BF3 molecule"""
        # Boron
        boron = Sphere(radius=0.25, color=PINK)
        boron.set_opacity(0.9)
        b_label = Text("B", font_size=18, color=WHITE)
        b_label.move_to(boron)
        
        # Fluorines (trigonal planar)
        angles = [0, 2*PI/3, 4*PI/3]
        f_positions = [
            np.array([np.cos(a), np.sin(a), 0]) * 1.5 for a in angles
        ]
        
        fluorines = VGroup()
        f_labels = VGroup()
        bonds = VGroup()
        
        for i, pos in enumerate(f_positions):
            f = Sphere(radius=0.25, color=LIGHT_PINK)
            f.move_to(pos)
            f_label = Text("F", font_size=18, color=BLACK)
            f_label.move_to(f)
            
            bond = Line(ORIGIN, pos * 0.8, stroke_width=4, color=GRAY)
            
            fluorines.add(f)
            f_labels.add(f_label)
            bonds.add(bond)
        
        self.atom_positions = {
            "B": ORIGIN,
            "F1": f_positions[0],
            "F2": f_positions[1],
            "F3": f_positions[2]
        }
        self.bonds = [("B", "F1"), ("B", "F2"), ("B", "F3")]
        
        return VGroup(boron, b_label, fluorines, f_labels, bonds)
    
    def display_electronegativity_values(self):
        """Display electronegativity values for atoms"""
        en_title = Text("Electronegativity Values", font_size=20, color=YELLOW)
        en_title.to_corner(UL)
        self.play(Write(en_title))
        
        # Get EN values
        en_values = self.get_electronegativity_values()
        
        # Display values
        en_text = VGroup()
        for atom, value in en_values.items():
            text = Text(f"{atom}: {value}", font_size=16)
            en_text.add(text)
        
        en_text.arrange(DOWN, aligned_edge=LEFT)
        en_text.next_to(en_title, DOWN)
        self.play(Write(en_text))
    
    def get_electronegativity_values(self):
        """Get electronegativity values for molecule"""
        en_data = {
            "H": 2.20, "C": 2.55, "N": 3.04, "O": 3.44,
            "F": 3.98, "B": 2.04, "Cl": 3.16, "S": 2.58
        }
        
        if self.molecule == "water":
            return {"H": 2.20, "O": 3.44}
        elif self.molecule == "carbon_dioxide":
            return {"C": 2.55, "O": 3.44}
        elif self.molecule == "ammonia":
            return {"N": 3.04, "H": 2.20}
        elif self.molecule == "methane":
            return {"C": 2.55, "H": 2.20}
        elif self.molecule == "boron_trifluoride":
            return {"B": 2.04, "F": 3.98}
        else:
            return {}
    
    def show_bond_dipoles(self, molecule_group):
        """Show individual bond dipole moments"""
        dipole_title = Text("Bond Dipoles", font_size=20, color=BLUE)
        dipole_title.to_corner(UR)
        self.play(Write(dipole_title))
        
        self.dipole_vectors = VGroup()
        en_values = self.get_electronegativity_values()
        
        for bond in self.bonds:
            atom1, atom2 = bond
            pos1 = self.atom_positions[atom1]
            pos2 = self.atom_positions[atom2]
            
            # Determine dipole direction (from less to more electronegative)
            atom1_element = atom1.rstrip("0123456789")
            atom2_element = atom2.rstrip("0123456789")
            
            en1 = en_values.get(atom1_element, 2.5)
            en2 = en_values.get(atom2_element, 2.5)
            
            if abs(en1 - en2) > 0.1:  # Significant EN difference
                if en1 < en2:
                    dipole_start = pos1
                    dipole_end = pos2
                else:
                    dipole_start = pos2
                    dipole_end = pos1
                
                # Create dipole arrow
                dipole = Arrow(
                    dipole_start + (dipole_end - dipole_start) * 0.2,
                    dipole_start + (dipole_end - dipole_start) * 0.7,
                    color=ORANGE,
                    stroke_width=3
                )
                
                # Add delta symbols
                if en1 < en2:
                    delta_plus = Text("δ+", font_size=14, color=RED)
                    delta_minus = Text("δ-", font_size=14, color=BLUE)
                    delta_plus.next_to(pos1, DOWN * 0.5)
                    delta_minus.next_to(pos2, DOWN * 0.5)
                else:
                    delta_plus = Text("δ+", font_size=14, color=RED)
                    delta_minus = Text("δ-", font_size=14, color=BLUE)
                    delta_plus.next_to(pos2, DOWN * 0.5)
                    delta_minus.next_to(pos1, DOWN * 0.5)
                
                self.play(Create(dipole), Write(delta_plus), Write(delta_minus),
                         run_time=0.5)
                self.dipole_vectors.add(dipole)
    
    def show_net_molecular_dipole(self):
        """Show net molecular dipole moment"""
        net_title = Text("Net Dipole Moment", font_size=20, color=GREEN)
        net_title.to_corner(DL)
        self.play(Write(net_title))
        
        # Calculate net dipole
        net_dipole = self.calculate_net_dipole()
        
        if np.linalg.norm(net_dipole) > 0.1:  # Polar molecule
            # Show net dipole arrow
            net_arrow = Arrow(
                ORIGIN - net_dipole * 0.5,
                ORIGIN + net_dipole * 0.5,
                color=GREEN,
                stroke_width=6
            )
            
            net_label = Text("μ", font_size=20, color=GREEN)
            net_label.next_to(net_arrow, UP)
            
            self.play(Create(net_arrow), Write(net_label))
            
            # Show magnitude
            magnitude = np.linalg.norm(net_dipole)
            mag_text = Text(f"|μ| = {magnitude:.2f} D", font_size=16)
            mag_text.next_to(net_title, DOWN)
            self.play(Write(mag_text))
        else:
            # Nonpolar molecule
            zero_text = Text("μ = 0 (Nonpolar)", font_size=18, color=RED)
            zero_text.next_to(net_title, DOWN)
            self.play(Write(zero_text))
    
    def calculate_net_dipole(self):
        """Calculate net dipole moment vector"""
        if self.molecule == "water":
            # Water has bent shape, dipoles don't cancel
            return np.array([0, 0.8, 0])
        elif self.molecule == "carbon_dioxide":
            # CO2 is linear, dipoles cancel
            return np.array([0, 0, 0])
        elif self.molecule == "ammonia":
            # NH3 is pyramidal, has net dipole
            return np.array([0, 0.6, 0])
        elif self.molecule == "methane":
            # CH4 is tetrahedral and symmetric, no net dipole
            return np.array([0, 0, 0])
        elif self.molecule == "boron_trifluoride":
            # BF3 is trigonal planar and symmetric, no net dipole
            return np.array([0, 0, 0])
        else:
            return np.array([0, 0, 0])
    
    def classify_polarity(self):
        """Classify molecule as polar or nonpolar"""
        net_dipole = self.calculate_net_dipole()
        
        if np.linalg.norm(net_dipole) > 0.1:
            classification = "POLAR MOLECULE"
            color = BLUE
            explanation = "Has net dipole moment"
        else:
            classification = "NONPOLAR MOLECULE"
            color = RED
            explanation = "Dipoles cancel out"
        
        # Display classification
        class_text = Text(classification, font_size=28, color=color)
        class_text.to_edge(DOWN)
        
        exp_text = Text(explanation, font_size=20)
        exp_text.next_to(class_text, UP)
        
        self.play(Write(exp_text), Write(class_text))


class IntermolecularForces(Scene):
    """Visualizes intermolecular forces"""
    
    def __init__(self, force_type="all", show_strength=True,
                 show_examples=True, **kwargs):
        self.force_type = force_type
        self.show_strength = show_strength
        self.show_examples = show_examples
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Intermolecular Forces", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        if self.force_type == "all":
            self.show_all_forces()
        elif self.force_type == "london":
            self.show_london_dispersion()
        elif self.force_type == "dipole":
            self.show_dipole_dipole()
        elif self.force_type == "hydrogen":
            self.show_hydrogen_bonding()
        else:
            self.show_all_forces()
        
        if self.show_strength:
            self.compare_force_strengths()
        
        self.wait(2)
    
    def show_all_forces(self):
        """Show overview of all intermolecular forces"""
        # Create force hierarchy
        forces = VGroup(
            Text("1. London Dispersion Forces", font_size=20, color=YELLOW),
            Text("   • Present in all molecules", font_size=16),
            Text("   • Temporary dipoles", font_size=16),
            Text("2. Dipole-Dipole Forces", font_size=20, color=BLUE),
            Text("   • Between polar molecules", font_size=16),
            Text("   • Permanent dipoles", font_size=16),
            Text("3. Hydrogen Bonding", font_size=20, color=GREEN),
            Text("   • H bonded to N, O, or F", font_size=16),
            Text("   • Strongest IMF", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        forces.move_to(ORIGIN)
        self.play(Write(forces))
        
        self.wait(3)
        self.play(FadeOut(forces))
        
        # Show each type
        self.show_london_dispersion()
        self.show_dipole_dipole()
        self.show_hydrogen_bonding()
    
    def show_london_dispersion(self):
        """Show London dispersion forces"""
        subtitle = Text("London Dispersion Forces", font_size=24, color=YELLOW)
        subtitle.to_edge(UP).shift(DOWN * 0.7)
        self.play(Write(subtitle))
        
        # Create two nonpolar molecules
        mol1 = self.create_nonpolar_molecule(LEFT * 2)
        mol2 = self.create_nonpolar_molecule(RIGHT * 2)
        
        self.play(Create(mol1), Create(mol2))
        
        # Show temporary dipole formation
        self.animate_temporary_dipoles(mol1, mol2)
        
        # Show attraction
        attraction = DoubleArrow(
            mol1.get_right() + RIGHT * 0.3,
            mol2.get_left() + LEFT * 0.3,
            color=YELLOW,
            stroke_width=3
        )
        force_label = Text("Weak attraction", font_size=16, color=YELLOW)
        force_label.next_to(attraction, DOWN)
        
        self.play(Create(attraction), Write(force_label))
        
        if self.show_examples:
            examples = Text("Examples: He, Ne, CH₄", font_size=18)
            examples.to_corner(DR)
            self.play(Write(examples))
        
        self.wait(2)
        self.play(FadeOut(mol1), FadeOut(mol2), FadeOut(attraction),
                 FadeOut(force_label), FadeOut(subtitle))
        if self.show_examples:
            self.play(FadeOut(examples))
    
    def show_dipole_dipole(self):
        """Show dipole-dipole interactions"""
        subtitle = Text("Dipole-Dipole Forces", font_size=24, color=BLUE)
        subtitle.to_edge(UP).shift(DOWN * 0.7)
        self.play(Write(subtitle))
        
        # Create two polar molecules (e.g., HCl)
        mol1 = self.create_polar_molecule(LEFT * 2, "HCl")
        mol2 = self.create_polar_molecule(RIGHT * 2, "HCl")
        
        self.play(Create(mol1), Create(mol2))
        
        # Show alignment
        self.play(
            Rotate(mol2, angle=PI, about_point=mol2.get_center())
        )
        
        # Show attraction
        attraction = DoubleArrow(
            mol1.get_right() + RIGHT * 0.3,
            mol2.get_left() + LEFT * 0.3,
            color=BLUE,
            stroke_width=4
        )
        force_label = Text("Dipole-dipole attraction", font_size=16, color=BLUE)
        force_label.next_to(attraction, DOWN)
        
        self.play(Create(attraction), Write(force_label))
        
        if self.show_examples:
            examples = Text("Examples: HCl, SO₂, CHCl₃", font_size=18)
            examples.to_corner(DR)
            self.play(Write(examples))
        
        self.wait(2)
        self.play(FadeOut(mol1), FadeOut(mol2), FadeOut(attraction),
                 FadeOut(force_label), FadeOut(subtitle))
        if self.show_examples:
            self.play(FadeOut(examples))
    
    def show_hydrogen_bonding(self):
        """Show hydrogen bonding"""
        subtitle = Text("Hydrogen Bonding", font_size=24, color=GREEN)
        subtitle.to_edge(UP).shift(DOWN * 0.7)
        self.play(Write(subtitle))
        
        # Create water molecules
        water1 = self.create_water_molecule(LEFT * 2)
        water2 = self.create_water_molecule(RIGHT * 2)
        
        self.play(Create(water1), Create(water2))
        
        # Orient for H-bonding
        self.play(
            Rotate(water2, angle=PI, about_point=water2.get_center())
        )
        
        # Show H-bond
        h_bond = DashedLine(
            water1[2].get_center(),  # H of water1
            water2[0].get_center(),  # O of water2
            color=GREEN,
            stroke_width=3
        )
        
        bond_label = Text("Hydrogen bond", font_size=16, color=GREEN)
        bond_label.next_to(h_bond, UP)
        
        self.play(Create(h_bond), Write(bond_label))
        
        # Show criteria
        criteria = VGroup(
            Text("Requirements:", font_size=18, color=GREEN),
            Text("• H bonded to N, O, or F", font_size=16),
            Text("• Another N, O, or F nearby", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        criteria.to_corner(DL)
        
        self.play(Write(criteria))
        
        if self.show_examples:
            examples = Text("Examples: H₂O, NH₃, HF", font_size=18)
            examples.to_corner(DR)
            self.play(Write(examples))
        
        self.wait(2)
        self.play(FadeOut(water1), FadeOut(water2), FadeOut(h_bond),
                 FadeOut(bond_label), FadeOut(subtitle), FadeOut(criteria))
        if self.show_examples:
            self.play(FadeOut(examples))
    
    def create_nonpolar_molecule(self, position):
        """Create a nonpolar molecule representation"""
        molecule = VGroup()
        
        # Main sphere
        sphere = Circle(radius=0.5, color=GRAY, fill_opacity=0.5)
        sphere.move_to(position)
        
        # Electron cloud
        cloud = Circle(radius=0.6, color=YELLOW, fill_opacity=0.2)
        cloud.move_to(position)
        
        molecule.add(cloud, sphere)
        return molecule
    
    def create_polar_molecule(self, position, molecule_type="HCl"):
        """Create a polar molecule representation"""
        molecule = VGroup()
        
        if molecule_type == "HCl":
            # Hydrogen (δ+)
            h = Circle(radius=0.3, color=RED, fill_opacity=0.7)
            h.shift(LEFT * 0.4)
            h_label = Text("H", font_size=16, color=WHITE)
            h_label.move_to(h)
            delta_plus = Text("δ+", font_size=12, color=RED)
            delta_plus.next_to(h, UP)
            
            # Chlorine (δ-)
            cl = Circle(radius=0.5, color=BLUE, fill_opacity=0.7)
            cl.shift(RIGHT * 0.5)
            cl_label = Text("Cl", font_size=18, color=WHITE)
            cl_label.move_to(cl)
            delta_minus = Text("δ-", font_size=12, color=BLUE)
            delta_minus.next_to(cl, UP)
            
            # Bond
            bond = Line(h.get_center(), cl.get_center(), stroke_width=3)
            
            # Dipole arrow
            dipole = Arrow(
                h.get_center(),
                cl.get_center(),
                color=ORANGE,
                stroke_width=2
            )
            
            molecule.add(h, h_label, cl, cl_label, bond, dipole,
                        delta_plus, delta_minus)
        
        molecule.move_to(position)
        return molecule
    
    def create_water_molecule(self, position):
        """Create water molecule for H-bonding demo"""
        # Oxygen
        oxygen = Circle(radius=0.4, color=BLUE, fill_opacity=0.8)
        o_label = Text("O", font_size=18, color=WHITE)
        o_label.move_to(oxygen)
        
        # Hydrogens
        h1 = Circle(radius=0.25, color=RED, fill_opacity=0.7)
        h1.shift(LEFT * 0.6 + DOWN * 0.3)
        h1_label = Text("H", font_size=14, color=WHITE)
        h1_label.move_to(h1)
        
        h2 = Circle(radius=0.25, color=RED, fill_opacity=0.7)
        h2.shift(RIGHT * 0.6 + DOWN * 0.3)
        h2_label = Text("H", font_size=14, color=WHITE)
        h2_label.move_to(h2)
        
        # Bonds
        bond1 = Line(oxygen.get_center(), h1.get_center(), stroke_width=3)
        bond2 = Line(oxygen.get_center(), h2.get_center(), stroke_width=3)
        
        # Partial charges
        delta_neg = Text("δ-", font_size=10, color=BLUE)
        delta_neg.next_to(oxygen, UP)
        delta_pos1 = Text("δ+", font_size=10, color=RED)
        delta_pos1.next_to(h1, DOWN)
        delta_pos2 = Text("δ+", font_size=10, color=RED)
        delta_pos2.next_to(h2, DOWN)
        
        molecule = VGroup(oxygen, o_label, h1, h1_label, h2, h2_label,
                         bond1, bond2, delta_neg, delta_pos1, delta_pos2)
        molecule.move_to(position)
        return molecule
    
    def animate_temporary_dipoles(self, mol1, mol2):
        """Animate temporary dipole formation"""
        # Create temporary dipoles
        temp_dipole1 = VGroup(
            Text("δ-", font_size=14, color=BLUE),
            Text("δ+", font_size=14, color=RED)
        )
        temp_dipole1[0].move_to(mol1.get_left())
        temp_dipole1[1].move_to(mol1.get_right())
        
        temp_dipole2 = VGroup(
            Text("δ+", font_size=14, color=RED),
            Text("δ-", font_size=14, color=BLUE)
        )
        temp_dipole2[0].move_to(mol2.get_left())
        temp_dipole2[1].move_to(mol2.get_right())
        
        # Animate appearance
        self.play(Write(temp_dipole1), Write(temp_dipole2))
        
        # Show electron cloud distortion
        self.play(
            mol1[0].animate.shift(LEFT * 0.1),
            mol2[0].animate.shift(RIGHT * 0.1),
            run_time=0.5
        )
        
        # Label
        label = Text("Temporary dipoles", font_size=14, color=YELLOW)
        label.to_edge(DOWN)
        self.play(Write(label))
        
        self.wait(1)
        self.play(FadeOut(temp_dipole1), FadeOut(temp_dipole2), FadeOut(label))
    
    def compare_force_strengths(self):
        """Compare relative strengths of IMFs"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        strength_title = Text("Relative Strengths of Intermolecular Forces", font_size=24)
        strength_title.to_edge(UP).shift(DOWN * 0.7)
        self.play(Write(strength_title))
        
        # Create strength bars
        forces_data = [
            ("London Dispersion", 0.3, YELLOW),
            ("Dipole-Dipole", 0.6, BLUE),
            ("Hydrogen Bonding", 0.9, GREEN)
        ]
        
        bars = VGroup()
        labels = VGroup()
        
        for i, (name, strength, color) in enumerate(forces_data):
            # Bar
            bar = Rectangle(
                width=strength * 5,
                height=0.5,
                color=color,
                fill_opacity=0.8
            )
            bar.to_edge(LEFT).shift(DOWN * i * 1.5)
            
            # Label
            label = Text(name, font_size=18)
            label.next_to(bar, UP)
            
            # Strength value
            value = Text(f"{int(strength * 100)} kJ/mol", font_size=16)
            value.next_to(bar, RIGHT)
            
            bars.add(bar)
            labels.add(VGroup(label, value))
        
        self.play(Create(bars), Write(labels))
        
        # Add note
        note = Text("*Typical values, actual strengths vary", font_size=14, color=GRAY)
        note.to_edge(DOWN)
        self.play(Write(note))