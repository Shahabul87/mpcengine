from manim import *
import numpy as np


class ChemicalReactionAnimation(Scene):
    """Visualizes chemical reactions with balanced equations"""
    
    def __init__(self, reaction_type="synthesis", show_balancing=True,
                 show_conservation=True, animation_speed=1.0, **kwargs):
        self.reaction_type = reaction_type
        self.show_balancing = show_balancing
        self.show_conservation = show_conservation
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Chemical Reactions: {self.reaction_type.replace('_', ' ').title()}", 
                    font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Show different reaction types
        if self.reaction_type == "synthesis":
            self.show_synthesis_reaction()
        elif self.reaction_type == "decomposition":
            self.show_decomposition_reaction()
        elif self.reaction_type == "single_replacement":
            self.show_single_replacement()
        elif self.reaction_type == "double_replacement":
            self.show_double_replacement()
        elif self.reaction_type == "combustion":
            self.show_combustion_reaction()
        else:
            self.show_synthesis_reaction()
        
        if self.show_conservation:
            self.demonstrate_conservation()
        
        self.wait(2)
    
    def show_synthesis_reaction(self):
        """Show synthesis reaction: A + B → AB"""
        # Example: 2H₂ + O₂ → 2H₂O
        equation_text = Text("2H₂ + O₂ → 2H₂O", font_size=24)
        equation_text.to_edge(UP).shift(DOWN)
        self.play(Write(equation_text))
        
        # Create reactants
        h2_molecules = VGroup()
        for i in range(2):
            h2 = self.create_h2_molecule()
            h2.shift(LEFT * 4 + UP * (i - 0.5) * 1.5)
            h2_molecules.add(h2)
        
        o2_molecule = self.create_o2_molecule()
        o2_molecule.shift(LEFT * 2)
        
        self.play(Create(h2_molecules), Create(o2_molecule))
        
        # Show reaction arrow
        arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, color=YELLOW)
        self.play(Create(arrow))
        
        # Animate collision and rearrangement
        self.play(
            h2_molecules.animate.move_to(ORIGIN),
            o2_molecule.animate.move_to(ORIGIN),
            run_time=1.5/self.animation_speed
        )
        
        # Transform to products
        water_molecules = VGroup()
        for i in range(2):
            water = self.create_water_molecule()
            water.shift(RIGHT * 3 + UP * (i - 0.5) * 1.5)
            water_molecules.add(water)
        
        self.play(
            FadeOut(h2_molecules),
            FadeOut(o2_molecule),
            FadeIn(water_molecules),
            run_time=1/self.animation_speed
        )
        
        # Label reaction type
        reaction_label = Text("Synthesis Reaction", font_size=20, color=GREEN)
        reaction_label.to_corner(UR)
        self.play(Write(reaction_label))
        
        if self.show_balancing:
            self.show_equation_balancing("synthesis")
    
    def show_decomposition_reaction(self):
        """Show decomposition reaction: AB → A + B"""
        # Example: 2H₂O → 2H₂ + O₂
        equation_text = Text("2H₂O → 2H₂ + O₂", font_size=24)
        equation_text.to_edge(UP).shift(DOWN)
        self.play(Write(equation_text))
        
        # Create reactant
        water_molecules = VGroup()
        for i in range(2):
            water = self.create_water_molecule()
            water.shift(LEFT * 3 + UP * (i - 0.5) * 1.5)
            water_molecules.add(water)
        
        self.play(Create(water_molecules))
        
        # Add energy input (heat/electricity)
        energy_arrow = CurvedArrow(
            LEFT * 4 + DOWN * 2,
            LEFT * 3,
            color=RED
        )
        energy_label = Text("Energy", font_size=16, color=RED)
        energy_label.next_to(energy_arrow, DOWN)
        
        self.play(Create(energy_arrow), Write(energy_label))
        
        # Show reaction arrow
        arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, color=YELLOW)
        self.play(Create(arrow))
        
        # Animate decomposition
        self.play(
            water_molecules.animate.move_to(ORIGIN),
            run_time=1.5/self.animation_speed
        )
        
        # Transform to products
        h2_molecules = VGroup()
        for i in range(2):
            h2 = self.create_h2_molecule()
            h2.shift(RIGHT * 2 + UP * (i - 0.5) * 1.5)
            h2_molecules.add(h2)
        
        o2_molecule = self.create_o2_molecule()
        o2_molecule.shift(RIGHT * 4)
        
        self.play(
            FadeOut(water_molecules),
            FadeIn(h2_molecules),
            FadeIn(o2_molecule),
            run_time=1/self.animation_speed
        )
        
        # Label reaction type
        reaction_label = Text("Decomposition Reaction", font_size=20, color=ORANGE)
        reaction_label.to_corner(UR)
        self.play(Write(reaction_label))
    
    def show_single_replacement(self):
        """Show single replacement: A + BC → AC + B"""
        # Example: Zn + CuSO₄ → ZnSO₄ + Cu
        equation_text = Text("Zn + CuSO₄ → ZnSO₄ + Cu", font_size=24)
        equation_text.to_edge(UP).shift(DOWN)
        self.play(Write(equation_text))
        
        # Create reactants
        zinc = self.create_metal_atom("Zn", GRAY)
        zinc.shift(LEFT * 4)
        
        copper_sulfate = self.create_ionic_compound("Cu²⁺", "SO₄²⁻", BLUE, YELLOW)
        copper_sulfate.shift(LEFT * 2)
        
        self.play(Create(zinc), Create(copper_sulfate))
        
        # Show activity series
        activity_note = Text("Zn is more active than Cu", font_size=16, color=GREEN)
        activity_note.to_corner(DL)
        self.play(Write(activity_note))
        
        # Show reaction arrow
        arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, color=YELLOW)
        self.play(Create(arrow))
        
        # Animate replacement
        self.play(
            zinc.animate.move_to(copper_sulfate[0].get_center()),
            copper_sulfate[0].animate.shift(DOWN * 2),
            run_time=2/self.animation_speed
        )
        
        # Transform to products
        zinc_sulfate = self.create_ionic_compound("Zn²⁺", "SO₄²⁻", GRAY, YELLOW)
        zinc_sulfate.shift(RIGHT * 2)
        
        copper = self.create_metal_atom("Cu", ORANGE)
        copper.shift(RIGHT * 4)
        
        self.play(
            Transform(zinc, zinc_sulfate[0]),
            Transform(copper_sulfate[1], zinc_sulfate[1]),
            Transform(copper_sulfate[0], copper),
            run_time=1.5/self.animation_speed
        )
        
        # Label reaction type
        reaction_label = Text("Single Replacement", font_size=20, color=PURPLE)
        reaction_label.to_corner(UR)
        self.play(Write(reaction_label))
    
    def show_double_replacement(self):
        """Show double replacement: AB + CD → AD + CB"""
        # Example: AgNO₃ + NaCl → AgCl + NaNO₃
        equation_text = Text("AgNO₃ + NaCl → AgCl↓ + NaNO₃", font_size=24)
        equation_text.to_edge(UP).shift(DOWN)
        self.play(Write(equation_text))
        
        # Create reactants
        silver_nitrate = self.create_ionic_compound("Ag⁺", "NO₃⁻", WHITE, BLUE)
        silver_nitrate.shift(LEFT * 3)
        
        sodium_chloride = self.create_ionic_compound("Na⁺", "Cl⁻", PURPLE, GREEN)
        sodium_chloride.shift(LEFT * 1)
        
        self.play(Create(silver_nitrate), Create(sodium_chloride))
        
        # Show reaction arrow
        arrow = Arrow(RIGHT * 0.5, RIGHT * 1.5, color=YELLOW)
        self.play(Create(arrow))
        
        # Animate ion exchange
        self.play(
            silver_nitrate[0].animate.move_to(RIGHT * 2.5),
            sodium_chloride[1].animate.move_to(RIGHT * 3.5),
            sodium_chloride[0].animate.move_to(RIGHT * 4.5),
            silver_nitrate[1].animate.move_to(RIGHT * 5.5),
            run_time=2/self.animation_speed
        )
        
        # Show precipitate formation
        precipitate = self.create_precipitate("AgCl")
        precipitate.move_to(RIGHT * 3)
        
        self.play(
            Transform(silver_nitrate[0], precipitate),
            Transform(sodium_chloride[1], precipitate),
            run_time=1/self.animation_speed
        )
        
        # Label reaction type
        reaction_label = Text("Double Replacement", font_size=20, color=TEAL)
        reaction_label.to_corner(UR)
        
        precip_label = Text("Precipitate Formation", font_size=16, color=GRAY)
        precip_label.next_to(reaction_label, DOWN)
        
        self.play(Write(reaction_label), Write(precip_label))
    
    def show_combustion_reaction(self):
        """Show combustion reaction"""
        # Example: CH₄ + 2O₂ → CO₂ + 2H₂O
        equation_text = Text("CH₄ + 2O₂ → CO₂ + 2H₂O", font_size=24)
        equation_text.to_edge(UP).shift(DOWN)
        self.play(Write(equation_text))
        
        # Create reactants
        methane = self.create_methane_molecule()
        methane.shift(LEFT * 4)
        
        oxygen_molecules = VGroup()
        for i in range(2):
            o2 = self.create_o2_molecule()
            o2.shift(LEFT * 2 + UP * (i - 0.5) * 1.5)
            oxygen_molecules.add(o2)
        
        self.play(Create(methane), Create(oxygen_molecules))
        
        # Show ignition
        spark = self.create_spark()
        spark.move_to(methane)
        self.play(Create(spark))
        
        # Show flame effect
        flame = self.create_flame()
        flame.move_to(ORIGIN)
        
        self.play(
            methane.animate.move_to(ORIGIN),
            oxygen_molecules.animate.move_to(ORIGIN),
            FadeIn(flame),
            run_time=1.5/self.animation_speed
        )
        
        # Transform to products
        co2 = self.create_co2_molecule()
        co2.shift(RIGHT * 2)
        
        water_molecules = VGroup()
        for i in range(2):
            water = self.create_water_molecule()
            water.shift(RIGHT * 4 + UP * (i - 0.5) * 1.5)
            water_molecules.add(water)
        
        self.play(
            FadeOut(methane),
            FadeOut(oxygen_molecules),
            FadeOut(flame),
            FadeIn(co2),
            FadeIn(water_molecules),
            run_time=1/self.animation_speed
        )
        
        # Label reaction type
        reaction_label = Text("Combustion Reaction", font_size=20, color=ORANGE)
        reaction_label.to_corner(UR)
        
        energy_label = Text("Exothermic - Releases Energy", font_size=16, color=RED)
        energy_label.next_to(reaction_label, DOWN)
        
        self.play(Write(reaction_label), Write(energy_label))
    
    def create_h2_molecule(self):
        """Create H2 molecule"""
        molecule = VGroup()
        
        h1 = Circle(radius=0.2, color=WHITE, fill_opacity=0.8)
        h1.shift(LEFT * 0.3)
        h1_label = Text("H", font_size=14, color=BLACK)
        h1_label.move_to(h1)
        
        h2 = Circle(radius=0.2, color=WHITE, fill_opacity=0.8)
        h2.shift(RIGHT * 0.3)
        h2_label = Text("H", font_size=14, color=BLACK)
        h2_label.move_to(h2)
        
        bond = Line(h1.get_center(), h2.get_center(), stroke_width=3)
        
        molecule.add(h1, h1_label, h2, h2_label, bond)
        return molecule
    
    def create_o2_molecule(self):
        """Create O2 molecule"""
        molecule = VGroup()
        
        o1 = Circle(radius=0.25, color=RED, fill_opacity=0.8)
        o1.shift(LEFT * 0.35)
        o1_label = Text("O", font_size=16, color=WHITE)
        o1_label.move_to(o1)
        
        o2 = Circle(radius=0.25, color=RED, fill_opacity=0.8)
        o2.shift(RIGHT * 0.35)
        o2_label = Text("O", font_size=16, color=WHITE)
        o2_label.move_to(o2)
        
        # Double bond
        bond1 = Line(o1.get_center() + UP * 0.05, o2.get_center() + UP * 0.05, stroke_width=2)
        bond2 = Line(o1.get_center() - UP * 0.05, o2.get_center() - UP * 0.05, stroke_width=2)
        
        molecule.add(o1, o1_label, o2, o2_label, bond1, bond2)
        return molecule
    
    def create_water_molecule(self):
        """Create H2O molecule"""
        molecule = VGroup()
        
        # Oxygen
        oxygen = Circle(radius=0.25, color=BLUE, fill_opacity=0.8)
        o_label = Text("O", font_size=16, color=WHITE)
        o_label.move_to(oxygen)
        
        # Hydrogens
        h1 = Circle(radius=0.15, color=WHITE, fill_opacity=0.8)
        h1.shift(LEFT * 0.5 + DOWN * 0.3)
        h1_label = Text("H", font_size=12, color=BLACK)
        h1_label.move_to(h1)
        
        h2 = Circle(radius=0.15, color=WHITE, fill_opacity=0.8)
        h2.shift(RIGHT * 0.5 + DOWN * 0.3)
        h2_label = Text("H", font_size=12, color=BLACK)
        h2_label.move_to(h2)
        
        # Bonds
        bond1 = Line(oxygen.get_center(), h1.get_center(), stroke_width=3)
        bond2 = Line(oxygen.get_center(), h2.get_center(), stroke_width=3)
        
        molecule.add(oxygen, o_label, h1, h1_label, h2, h2_label, bond1, bond2)
        return molecule
    
    def create_methane_molecule(self):
        """Create CH4 molecule"""
        molecule = VGroup()
        
        # Carbon
        carbon = Circle(radius=0.25, color=BLACK, fill_opacity=0.8)
        c_label = Text("C", font_size=16, color=WHITE)
        c_label.move_to(carbon)
        
        # Hydrogens (tetrahedral-ish)
        h_positions = [
            UP * 0.5 + RIGHT * 0.2,
            DOWN * 0.5 + RIGHT * 0.2,
            LEFT * 0.5 + UP * 0.2,
            RIGHT * 0.5 + DOWN * 0.2
        ]
        
        hydrogens = VGroup()
        bonds = VGroup()
        
        for i, pos in enumerate(h_positions):
            h = Circle(radius=0.15, color=WHITE, fill_opacity=0.8)
            h.move_to(pos)
            h_label = Text("H", font_size=12, color=BLACK)
            h_label.move_to(h)
            
            bond = Line(carbon.get_center(), h.get_center(), stroke_width=2)
            
            hydrogens.add(VGroup(h, h_label))
            bonds.add(bond)
        
        molecule.add(carbon, c_label, hydrogens, bonds)
        return molecule
    
    def create_co2_molecule(self):
        """Create CO2 molecule"""
        molecule = VGroup()
        
        # Carbon
        carbon = Circle(radius=0.2, color=BLACK, fill_opacity=0.8)
        c_label = Text("C", font_size=14, color=WHITE)
        c_label.move_to(carbon)
        
        # Oxygens
        o1 = Circle(radius=0.25, color=RED, fill_opacity=0.8)
        o1.shift(LEFT * 0.7)
        o1_label = Text("O", font_size=16, color=WHITE)
        o1_label.move_to(o1)
        
        o2 = Circle(radius=0.25, color=RED, fill_opacity=0.8)
        o2.shift(RIGHT * 0.7)
        o2_label = Text("O", font_size=16, color=WHITE)
        o2_label.move_to(o2)
        
        # Double bonds
        bonds = VGroup()
        for o in [o1, o2]:
            bond1 = Line(carbon.get_center() + UP * 0.05, 
                        o.get_center() + UP * 0.05, stroke_width=2)
            bond2 = Line(carbon.get_center() - UP * 0.05, 
                        o.get_center() - UP * 0.05, stroke_width=2)
            bonds.add(bond1, bond2)
        
        molecule.add(carbon, c_label, o1, o1_label, o2, o2_label, bonds)
        return molecule
    
    def create_metal_atom(self, symbol, color):
        """Create metal atom representation"""
        atom = VGroup()
        
        sphere = Circle(radius=0.3, color=color, fill_opacity=0.9)
        label = Text(symbol, font_size=18, color=WHITE)
        label.move_to(sphere)
        
        atom.add(sphere, label)
        return atom
    
    def create_ionic_compound(self, cation, anion, cation_color, anion_color):
        """Create ionic compound representation"""
        compound = VGroup()
        
        # Cation
        cation_sphere = Circle(radius=0.25, color=cation_color, fill_opacity=0.8)
        cation_label = Text(cation, font_size=14, color=WHITE)
        cation_label.move_to(cation_sphere)
        
        # Anion
        anion_sphere = Circle(radius=0.35, color=anion_color, fill_opacity=0.8)
        anion_sphere.shift(RIGHT * 0.8)
        anion_label = Text(anion, font_size=14, color=BLACK)
        anion_label.move_to(anion_sphere)
        
        compound.add(VGroup(cation_sphere, cation_label), 
                    VGroup(anion_sphere, anion_label))
        return compound
    
    def create_precipitate(self, formula):
        """Create precipitate representation"""
        precipitate = VGroup()
        
        # Solid particles
        for i in range(5):
            for j in range(3):
                particle = Square(side_length=0.1, color=GRAY, fill_opacity=0.8)
                particle.move_to(RIGHT * i * 0.15 + UP * j * 0.15)
                particle.rotate(np.random.random() * PI)
                precipitate.add(particle)
        
        # Label
        label = Text(f"{formula}(s)", font_size=16, color=GRAY)
        label.next_to(precipitate, DOWN)
        
        precipitate.add(label)
        return precipitate
    
    def create_spark(self):
        """Create spark effect for ignition"""
        spark = VGroup()
        
        for i in range(8):
            angle = i * PI / 4
            line = Line(
                ORIGIN,
                0.3 * np.array([np.cos(angle), np.sin(angle), 0]),
                color=YELLOW,
                stroke_width=2
            )
            spark.add(line)
        
        return spark
    
    def create_flame(self):
        """Create flame effect"""
        flame = VGroup()
        
        # Create flame shape
        flame_path = VMobject()
        flame_path.set_points_as_corners([
            [0, 0, 0],
            [-0.3, 0.5, 0],
            [-0.2, 1, 0],
            [0, 1.5, 0],
            [0.2, 1, 0],
            [0.3, 0.5, 0],
            [0, 0, 0]
        ])
        flame_path.set_fill(ORANGE, opacity=0.7)
        flame_path.set_stroke(RED, width=2)
        
        # Inner flame
        inner_flame = flame_path.copy()
        inner_flame.scale(0.6)
        inner_flame.set_fill(YELLOW, opacity=0.8)
        
        flame.add(flame_path, inner_flame)
        return flame
    
    def show_equation_balancing(self, reaction_type):
        """Show step-by-step equation balancing"""
        self.play(*[FadeOut(mob) for mob in self.mobjects[1:]])  # Keep title
        
        balance_title = Text("Balancing Chemical Equations", font_size=28)
        balance_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(balance_title))
        
        if reaction_type == "synthesis":
            # H₂ + O₂ → H₂O (unbalanced)
            steps = VGroup(
                Text("Step 1: Write unbalanced equation", font_size=18, color=YELLOW),
                Text("H₂ + O₂ → H₂O", font_size=20),
                Text("Step 2: Count atoms on each side", font_size=18, color=YELLOW),
                Text("Left: 2H, 2O  |  Right: 2H, 1O", font_size=16),
                Text("Step 3: Balance oxygen by adding coefficient", font_size=18, color=YELLOW),
                Text("H₂ + O₂ → 2H₂O", font_size=20),
                Text("Step 4: Recount and balance hydrogen", font_size=18, color=YELLOW),
                Text("2H₂ + O₂ → 2H₂O", font_size=20, color=GREEN),
                Text("Balanced! Left: 4H, 2O  |  Right: 4H, 2O", font_size=16, color=GREEN)
            ).arrange(DOWN, aligned_edge=LEFT)
            
            steps.move_to(ORIGIN)
            
            for step in steps:
                self.play(Write(step), run_time=1.5/self.animation_speed)
                self.wait(1)
    
    def demonstrate_conservation(self):
        """Demonstrate conservation of mass"""
        conservation_title = Text("Conservation of Mass", font_size=24, color=BLUE)
        conservation_title.to_corner(DR)
        self.play(Write(conservation_title))
        
        # Create balance scale
        scale = self.create_balance_scale()
        scale.to_corner(DL)
        self.play(Create(scale))
        
        # Show mass conservation
        mass_text = Text("Mass of Reactants = Mass of Products", font_size=16)
        mass_text.next_to(scale, DOWN)
        self.play(Write(mass_text))


class StoichiometryCalculations(Scene):
    """Visualizes stoichiometry calculations and conversions"""
    
    def __init__(self, problem_type="mole_ratio", show_steps=True,
                 show_units=True, **kwargs):
        self.problem_type = problem_type
        self.show_steps = show_steps
        self.show_units = show_units
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Stoichiometry Calculations", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        if self.problem_type == "mole_ratio":
            self.show_mole_ratio_calculation()
        elif self.problem_type == "mass_to_mass":
            self.show_mass_to_mass_conversion()
        elif self.problem_type == "limiting_reagent":
            self.show_limiting_reagent()
        elif self.problem_type == "percent_yield":
            self.show_percent_yield()
        else:
            self.show_stoichiometry_roadmap()
        
        self.wait(2)
    
    def show_stoichiometry_roadmap(self):
        """Show the stoichiometry conversion roadmap"""
        roadmap_title = Text("Stoichiometry Roadmap", font_size=28, color=GREEN)
        roadmap_title.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(roadmap_title))
        
        # Create conversion boxes
        mass_a = self.create_conversion_box("Mass A", BLUE)
        mass_a.shift(LEFT * 4 + UP * 2)
        
        moles_a = self.create_conversion_box("Moles A", GREEN)
        moles_a.shift(LEFT * 4 + DOWN * 0.5)
        
        moles_b = self.create_conversion_box("Moles B", GREEN)
        moles_b.shift(RIGHT * 4 + DOWN * 0.5)
        
        mass_b = self.create_conversion_box("Mass B", BLUE)
        mass_b.shift(RIGHT * 4 + UP * 2)
        
        volume_a = self.create_conversion_box("Volume A\n(gas)", ORANGE)
        volume_a.shift(LEFT * 6 + DOWN * 0.5)
        
        volume_b = self.create_conversion_box("Volume B\n(gas)", ORANGE)
        volume_b.shift(RIGHT * 6 + DOWN * 0.5)
        
        particles_a = self.create_conversion_box("Particles A", PURPLE)
        particles_a.shift(LEFT * 2 + DOWN * 2.5)
        
        particles_b = self.create_conversion_box("Particles B", PURPLE)
        particles_b.shift(RIGHT * 2 + DOWN * 2.5)
        
        # Create all boxes
        boxes = VGroup(mass_a, moles_a, moles_b, mass_b, 
                      volume_a, volume_b, particles_a, particles_b)
        self.play(Create(boxes))
        
        # Create conversion arrows with labels
        conversions = [
            (mass_a, moles_a, "÷ Molar Mass", DOWN),
            (moles_a, mass_a, "× Molar Mass", UP),
            (moles_a, moles_b, "× Mole Ratio", RIGHT),
            (moles_b, mass_b, "× Molar Mass", UP),
            (mass_b, moles_b, "÷ Molar Mass", DOWN),
            (volume_a, moles_a, "÷ 22.4 L", RIGHT),
            (moles_a, volume_a, "× 22.4 L", LEFT),
            (moles_b, volume_b, "× 22.4 L", RIGHT),
            (volume_b, moles_b, "÷ 22.4 L", LEFT),
            (moles_a, particles_a, "× 6.02×10²³", DOWN),
            (particles_a, moles_a, "÷ 6.02×10²³", UP),
            (moles_b, particles_b, "× 6.02×10²³", DOWN),
            (particles_b, moles_b, "÷ 6.02×10²³", UP)
        ]
        
        arrows = VGroup()
        for start, end, label, direction in conversions:
            arrow = self.create_labeled_arrow(start, end, label)
            arrows.add(arrow)
        
        self.play(Create(arrows))
        
        # Highlight the mole ratio step
        mole_ratio_box = Rectangle(
            width=moles_a.width + moles_b.width + 3,
            height=moles_a.height + 0.5,
            color=YELLOW,
            stroke_width=3
        )
        mole_ratio_box.move_to((moles_a.get_center() + moles_b.get_center()) / 2)
        
        key_step = Text("KEY STEP: Use Balanced Equation", font_size=16, color=YELLOW)
        key_step.next_to(mole_ratio_box, DOWN)
        
        self.play(Create(mole_ratio_box), Write(key_step))
    
    def show_mole_ratio_calculation(self):
        """Show mole ratio calculation example"""
        # Example: 2H₂ + O₂ → 2H₂O
        equation = Text("2H₂ + O₂ → 2H₂O", font_size=24)
        equation.to_edge(UP).shift(DOWN)
        self.play(Write(equation))
        
        # Problem statement
        problem = Text("How many moles of H₂O can be produced from 3.0 mol H₂?", 
                      font_size=20)
        problem.next_to(equation, DOWN)
        self.play(Write(problem))
        
        if self.show_steps:
            # Step-by-step solution
            steps = VGroup()
            
            # Step 1: Identify mole ratio
            step1 = VGroup(
                Text("Step 1: Identify mole ratio from balanced equation", 
                     font_size=18, color=YELLOW),
                Text("2 mol H₂ : 2 mol H₂O", font_size=18),
                Text("Simplifies to 1:1", font_size=16, color=GREEN)
            ).arrange(DOWN, aligned_edge=LEFT)
            step1.shift(UP * 0.5)
            
            self.play(Write(step1))
            self.wait(2)
            
            # Step 2: Set up calculation
            step2 = VGroup(
                Text("Step 2: Set up dimensional analysis", font_size=18, color=YELLOW),
                MathTex(r"3.0 \text{ mol H}_2 \times \frac{2 \text{ mol H}_2\text{O}}{2 \text{ mol H}_2}")
            ).arrange(DOWN)
            step2.next_to(step1, DOWN, buff=0.5)
            
            self.play(Write(step2))
            self.wait(2)
            
            # Step 3: Calculate
            step3 = VGroup(
                Text("Step 3: Calculate", font_size=18, color=YELLOW),
                MathTex(r"= 3.0 \text{ mol H}_2\text{O}")
            ).arrange(DOWN)
            step3.next_to(step2, DOWN, buff=0.5)
            
            self.play(Write(step3))
            
            # Highlight answer
            answer_box = Rectangle(
                width=step3[1].width + 0.5,
                height=step3[1].height + 0.3,
                color=GREEN,
                stroke_width=3
            )
            answer_box.move_to(step3[1])
            self.play(Create(answer_box))
    
    def show_mass_to_mass_conversion(self):
        """Show mass-to-mass stoichiometry calculation"""
        # Example: How many grams of H₂O from 10.0 g H₂?
        equation = Text("2H₂ + O₂ → 2H₂O", font_size=24)
        equation.to_edge(UP).shift(DOWN)
        self.play(Write(equation))
        
        problem = Text("How many grams of H₂O can be produced from 10.0 g H₂?", 
                      font_size=20)
        problem.next_to(equation, DOWN)
        self.play(Write(problem))
        
        # Given information
        given_info = VGroup(
            Text("Given:", font_size=18, color=BLUE),
            Text("• Mass of H₂ = 10.0 g", font_size=16),
            Text("• Molar mass H₂ = 2.02 g/mol", font_size=16),
            Text("• Molar mass H₂O = 18.02 g/mol", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        given_info.to_corner(UL).shift(DOWN * 2)
        self.play(Write(given_info))
        
        if self.show_steps:
            # Create conversion train
            train = self.create_conversion_train()
            self.play(Create(train))
    
    def create_conversion_train(self):
        """Create visual conversion train for stoichiometry"""
        train = VGroup()
        
        # Starting value
        start = Text("10.0 g H₂", font_size=20, color=BLUE)
        start.shift(LEFT * 5)
        
        # Conversion factors
        conv1 = MathTex(r"\times \frac{1 \text{ mol H}_2}{2.02 \text{ g H}_2}")
        conv1.next_to(start, RIGHT)
        
        conv2 = MathTex(r"\times \frac{2 \text{ mol H}_2\text{O}}{2 \text{ mol H}_2}")
        conv2.next_to(conv1, RIGHT)
        
        conv3 = MathTex(r"\times \frac{18.02 \text{ g H}_2\text{O}}{1 \text{ mol H}_2\text{O}}")
        conv3.next_to(conv2, RIGHT)
        
        # Result
        equals = Text("=", font_size=24)
        equals.next_to(conv3, RIGHT)
        
        result = Text("89.2 g H₂O", font_size=20, color=GREEN)
        result.next_to(equals, RIGHT)
        
        train.add(start, conv1, conv2, conv3, equals, result)
        train.move_to(ORIGIN)
        
        # Add arrows showing cancellation
        if self.show_units:
            # Show unit cancellation
            cancel_lines = VGroup()
            
            # Cancel g H₂
            line1 = Line(
                start.get_right() + 0.1 * RIGHT,
                conv1.get_center() + 0.2 * DOWN,
                color=RED,
                stroke_width=2
            )
            cancel_lines.add(line1)
            
            # Cancel mol H₂
            line2 = Line(
                conv1.get_top() + 0.1 * UP,
                conv2.get_bottom() + 0.1 * DOWN,
                color=RED,
                stroke_width=2
            )
            cancel_lines.add(line2)
            
            # Cancel mol H₂O
            line3 = Line(
                conv2.get_top() + 0.1 * UP,
                conv3.get_bottom() + 0.1 * DOWN,
                color=RED,
                stroke_width=2
            )
            cancel_lines.add(line3)
            
            train.add(cancel_lines)
        
        return train
    
    def show_limiting_reagent(self):
        """Show limiting reagent concept and calculation"""
        # Title update
        subtitle = Text("Limiting Reagent", font_size=28, color=ORANGE)
        subtitle.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(subtitle))
        
        # Example reaction
        equation = Text("N₂ + 3H₂ → 2NH₃", font_size=24)
        equation.next_to(subtitle, DOWN)
        self.play(Write(equation))
        
        # Given amounts
        given = Text("Given: 5.0 mol N₂ and 12.0 mol H₂", font_size=20)
        given.next_to(equation, DOWN)
        self.play(Write(given))
        
        # Visual representation
        self.visualize_limiting_reagent()
        
        # Calculation
        if self.show_steps:
            self.calculate_limiting_reagent()
    
    def visualize_limiting_reagent(self):
        """Visualize limiting reagent with particle model"""
        # Create reactant representations
        n2_molecules = VGroup()
        for i in range(5):
            n2 = self.create_n2_molecule()
            n2.scale(0.5)
            n2.shift(LEFT * 4 + UP * (i - 2) * 0.8)
            n2_molecules.add(n2)
        
        h2_molecules = VGroup()
        for i in range(12):
            h2 = self.create_simple_molecule("H₂", WHITE)
            h2.scale(0.5)
            h2.shift(LEFT * 2 + UP * (i - 6) * 0.4)
            h2_molecules.add(h2)
        
        self.play(Create(n2_molecules), Create(h2_molecules))
        
        # Show reaction requirements
        requirement = Text("1 N₂ needs 3 H₂", font_size=16, color=YELLOW)
        requirement.to_corner(UR)
        self.play(Write(requirement))
        
        # Animate matching
        used_h2 = VGroup()
        products = VGroup()
        
        for i in range(4):  # Only 4 N₂ can react
            # Highlight reactants
            self.play(
                n2_molecules[i].animate.set_color(GREEN),
                h2_molecules[i*3].animate.set_color(GREEN),
                h2_molecules[i*3 + 1].animate.set_color(GREEN),
                h2_molecules[i*3 + 2].animate.set_color(GREEN),
                run_time=0.5
            )
            
            # Create products
            for j in range(2):
                nh3 = self.create_simple_molecule("NH₃", BLUE)
                nh3.scale(0.5)
                nh3.shift(RIGHT * 2 + UP * (i * 2 + j - 4) * 0.6)
                products.add(nh3)
            
            self.play(
                FadeIn(products[-2:]),
                n2_molecules[i].animate.set_opacity(0.3),
                h2_molecules[i*3:i*3+3].animate.set_opacity(0.3),
                run_time=0.5
            )
        
        # Highlight excess reagent
        excess_label = Text("Excess N₂", font_size=16, color=RED)
        excess_label.next_to(n2_molecules[4], RIGHT)
        
        limiting_label = Text("H₂ is limiting!", font_size=20, color=ORANGE)
        limiting_label.to_corner(DR)
        
        self.play(
            n2_molecules[4].animate.set_color(RED),
            Write(excess_label),
            Write(limiting_label)
        )
    
    def calculate_limiting_reagent(self):
        """Show limiting reagent calculation"""
        calc_title = Text("Calculation Method:", font_size=20, color=YELLOW)
        calc_title.to_corner(DL)
        self.play(Write(calc_title))
        
        # Method: Calculate moles of product from each reactant
        calc_steps = VGroup(
            Text("From N₂: 5.0 mol × (2 NH₃/1 N₂) = 10.0 mol NH₃", font_size=16),
            Text("From H₂: 12.0 mol × (2 NH₃/3 H₂) = 8.0 mol NH₃", font_size=16),
            Text("H₂ produces less → H₂ is limiting reagent", font_size=16, color=ORANGE)
        ).arrange(DOWN, aligned_edge=LEFT)
        calc_steps.next_to(calc_title, UP)
        
        for step in calc_steps:
            self.play(Write(step))
            self.wait(1)
    
    def show_percent_yield(self):
        """Show percent yield calculation"""
        # Title
        subtitle = Text("Percent Yield", font_size=28, color=PURPLE)
        subtitle.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(subtitle))
        
        # Formula
        formula = MathTex(
            r"\text{Percent Yield} = \frac{\text{Actual Yield}}{\text{Theoretical Yield}} \times 100\%"
        )
        formula.next_to(subtitle, DOWN)
        self.play(Write(formula))
        
        # Example problem
        problem = VGroup(
            Text("Example:", font_size=20, color=BLUE),
            Text("Theoretical yield of NH₃ = 34.0 g", font_size=18),
            Text("Actual yield of NH₃ = 28.5 g", font_size=18),
            Text("Calculate percent yield", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT)
        problem.shift(UP * 0.5)
        self.play(Write(problem))
        
        # Calculation
        calculation = VGroup(
            MathTex(r"\text{Percent Yield} = \frac{28.5 \text{ g}}{34.0 \text{ g}} \times 100\%"),
            MathTex(r"= 0.838 \times 100\%"),
            MathTex(r"= 83.8\%")
        ).arrange(DOWN)
        calculation.shift(DOWN * 1.5)
        
        for step in calculation:
            self.play(Write(step))
            self.wait(1)
        
        # Visual representation
        self.visualize_percent_yield(83.8)
    
    def visualize_percent_yield(self, percent):
        """Create visual representation of percent yield"""
        # Create beakers
        theoretical_beaker = self.create_beaker("Theoretical", 100, BLUE)
        theoretical_beaker.shift(LEFT * 3)
        
        actual_beaker = self.create_beaker("Actual", percent, GREEN)
        actual_beaker.shift(RIGHT * 3)
        
        self.play(Create(theoretical_beaker), Create(actual_beaker))
        
        # Add percentage label
        percent_label = Text(f"{percent}%", font_size=24, color=GREEN)
        percent_label.move_to(ORIGIN)
        self.play(Write(percent_label))
    
    def create_conversion_box(self, text, color):
        """Create a box for conversion roadmap"""
        box = Rectangle(width=2, height=0.8, color=color, fill_opacity=0.3)
        label = Text(text, font_size=16)
        label.move_to(box)
        return VGroup(box, label)
    
    def create_labeled_arrow(self, start_box, end_box, label):
        """Create arrow with label between boxes"""
        start_point = start_box[0].get_edge_center(
            end_box[0].get_center() - start_box[0].get_center()
        )
        end_point = end_box[0].get_edge_center(
            start_box[0].get_center() - end_box[0].get_center()
        )
        
        arrow = Arrow(start_point, end_point, color=GRAY, stroke_width=2)
        
        # Add label
        label_text = Text(label, font_size=12)
        label_text.move_to(arrow.get_center())
        label_text.shift(UP * 0.3 if arrow.get_angle() == 0 else RIGHT * 0.5)
        
        return VGroup(arrow, label_text)
    
    def create_n2_molecule(self):
        """Create N2 molecule"""
        molecule = VGroup()
        
        n1 = Circle(radius=0.25, color=GREEN, fill_opacity=0.8)
        n1.shift(LEFT * 0.35)
        n1_label = Text("N", font_size=16, color=WHITE)
        n1_label.move_to(n1)
        
        n2 = Circle(radius=0.25, color=GREEN, fill_opacity=0.8)
        n2.shift(RIGHT * 0.35)
        n2_label = Text("N", font_size=16, color=WHITE)
        n2_label.move_to(n2)
        
        # Triple bond
        bonds = VGroup()
        for offset in [-0.08, 0, 0.08]:
            bond = Line(
                n1.get_center() + UP * offset,
                n2.get_center() + UP * offset,
                stroke_width=2
            )
            bonds.add(bond)
        
        molecule.add(n1, n1_label, n2, n2_label, bonds)
        return molecule
    
    def create_simple_molecule(self, formula, color):
        """Create simple molecule representation"""
        circle = Circle(radius=0.3, color=color, fill_opacity=0.8)
        label = Text(formula, font_size=14, color=BLACK if color == WHITE else WHITE)
        label.move_to(circle)
        return VGroup(circle, label)
    
    def create_beaker(self, label, fill_percent, color):
        """Create beaker with liquid level"""
        beaker = VGroup()
        
        # Beaker outline
        beaker_shape = VMobject()
        beaker_shape.set_points_as_corners([
            [-0.8, -1.5, 0],
            [-0.8, 1.5, 0],
            [-0.9, 1.6, 0],
            [-0.9, 1.7, 0],
            [0.9, 1.7, 0],
            [0.9, 1.6, 0],
            [0.8, 1.5, 0],
            [0.8, -1.5, 0],
            [-0.8, -1.5, 0]
        ])
        beaker_shape.set_stroke(WHITE, width=3)
        
        # Liquid
        liquid_height = -1.5 + (3.0 * fill_percent / 100)
        liquid = Rectangle(
            width=1.6,
            height=liquid_height + 1.5,
            color=color,
            fill_opacity=0.6
        )
        liquid.move_to([0, (liquid_height - 1.5) / 2, 0])
        
        # Label
        label_text = Text(label, font_size=16)
        label_text.next_to(beaker_shape, DOWN)
        
        beaker.add(beaker_shape, liquid, label_text)
        return beaker
    
    def create_balance_scale(self):
        """Create a balance scale for conservation demonstration"""
        scale = VGroup()
        
        # Base
        base = Line(LEFT * 1.5, RIGHT * 1.5, stroke_width=4)
        base.shift(DOWN * 1)
        
        # Support
        support = Line(ORIGIN + DOWN * 1, ORIGIN + UP * 0.5, stroke_width=3)
        
        # Beam
        beam = Line(LEFT * 2, RIGHT * 2, stroke_width=3)
        beam.shift(UP * 0.5)
        
        # Pans
        left_pan = Line(LEFT * 1.5 + DOWN * 0.2, LEFT * 1.5 + DOWN * 0.5, stroke_width=2)
        left_pan.shift(UP * 0.5)
        left_plate = Line(LEFT * 2 + DOWN * 0.5, LEFT * 1 + DOWN * 0.5, stroke_width=3)
        left_plate.shift(UP * 0.5)
        
        right_pan = Line(RIGHT * 1.5 + DOWN * 0.2, RIGHT * 1.5 + DOWN * 0.5, stroke_width=2)
        right_pan.shift(UP * 0.5)
        right_plate = Line(RIGHT * 1 + DOWN * 0.5, RIGHT * 2 + DOWN * 0.5, stroke_width=3)
        right_plate.shift(UP * 0.5)
        
        scale.add(base, support, beam, left_pan, left_plate, right_pan, right_plate)
        scale.set_color(GRAY)
        
        return scale


class RedoxReactions(Scene):
    """Visualizes oxidation-reduction reactions"""
    
    def __init__(self, reaction_type="simple", show_electron_transfer=True,
                 show_oxidation_states=True, **kwargs):
        self.reaction_type = reaction_type
        self.show_electron_transfer = show_electron_transfer
        self.show_oxidation_states = show_oxidation_states
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Oxidation-Reduction (Redox) Reactions", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Show redox concepts
        self.explain_redox_concepts()
        
        # Show specific reaction type
        if self.reaction_type == "simple":
            self.show_simple_redox()
        elif self.reaction_type == "complex":
            self.show_complex_redox()
        elif self.reaction_type == "half_reactions":
            self.show_half_reactions()
        
        self.wait(2)
    
    def explain_redox_concepts(self):
        """Explain oxidation and reduction concepts"""
        concepts = VGroup(
            Text("Oxidation: Loss of electrons (OIL)", font_size=20, color=RED),
            Text("Reduction: Gain of electrons (RIG)", font_size=20, color=BLUE),
            Text("OIL RIG: Oxidation Is Loss, Reduction Is Gain", 
                 font_size=18, color=YELLOW)
        ).arrange(DOWN, buff=0.5)
        concepts.to_corner(UL).shift(DOWN)
        
        self.play(Write(concepts))
        self.wait(3)
        self.play(FadeOut(concepts))
    
    def show_simple_redox(self):
        """Show simple redox reaction with electron transfer"""
        # Example: Zn + Cu²⁺ → Zn²⁺ + Cu
        equation = Text("Zn + Cu²⁺ → Zn²⁺ + Cu", font_size=24)
        equation.to_edge(UP).shift(DOWN)
        self.play(Write(equation))
        
        # Create atoms/ions
        zinc = self.create_metal_atom("Zn", GRAY)
        zinc.shift(LEFT * 4)
        zinc_label = Text("Zn⁰", font_size=16)
        zinc_label.next_to(zinc, DOWN)
        
        copper_ion = self.create_ion("Cu²⁺", BLUE)
        copper_ion.shift(LEFT * 2)
        
        self.play(Create(zinc), Write(zinc_label), Create(copper_ion))
        
        if self.show_electron_transfer:
            # Show electron transfer
            electrons = self.create_electron_pair()
            electrons.move_to(zinc)
            
            self.play(Create(electrons))
            
            # Animate electron transfer
            self.play(
                electrons.animate.move_to(copper_ion),
                run_time=2
            )
            
            # Transform to products
            zinc_ion = self.create_ion("Zn²⁺", GRAY)
            zinc_ion.shift(RIGHT * 2)
            zinc_ion_label = Text("Zn²⁺", font_size=16)
            zinc_ion_label.next_to(zinc_ion, DOWN)
            
            copper = self.create_metal_atom("Cu", ORANGE)
            copper.shift(RIGHT * 4)
            copper_label = Text("Cu⁰", font_size=16)
            copper_label.next_to(copper, DOWN)
            
            self.play(
                Transform(zinc, zinc_ion),
                Transform(zinc_label, zinc_ion_label),
                Transform(copper_ion, copper),
                FadeOut(electrons),
                Create(copper_label)
            )
        
        if self.show_oxidation_states:
            self.show_oxidation_state_changes()
    
    def show_complex_redox(self):
        """Show complex redox reaction (e.g., permanganate)"""
        # MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺ (acidic)
        equation = Text("MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O", font_size=20)
        equation.to_edge(UP).shift(DOWN)
        self.play(Write(equation))
        
        # Show oxidation state changes
        ox_states = VGroup(
            Text("Mn: +7 → +2 (reduction, gains 5e⁻)", font_size=18, color=BLUE),
            Text("Fe: +2 → +3 (oxidation, loses 1e⁻)", font_size=18, color=RED)
        ).arrange(DOWN)
        ox_states.move_to(ORIGIN)
        
        self.play(Write(ox_states))
        
        # Visualize electron flow
        if self.show_electron_transfer:
            self.visualize_electron_flow()
    
    def show_half_reactions(self):
        """Show half-reaction method"""
        subtitle = Text("Half-Reaction Method", font_size=28, color=GREEN)
        subtitle.to_edge(UP).shift(DOWN * 0.5)
        self.play(Write(subtitle))
        
        # Example reaction
        overall = Text("Fe²⁺ + Cr₂O₇²⁻ → Fe³⁺ + Cr³⁺", font_size=20)
        overall.next_to(subtitle, DOWN)
        self.play(Write(overall))
        
        # Split into half-reactions
        half_rxn_title = Text("Step 1: Write half-reactions", font_size=18, color=YELLOW)
        half_rxn_title.shift(UP)
        
        oxidation_half = VGroup(
            Text("Oxidation:", font_size=16, color=RED),
            Text("Fe²⁺ → Fe³⁺ + e⁻", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT)
        oxidation_half.shift(LEFT * 3)
        
        reduction_half = VGroup(
            Text("Reduction:", font_size=16, color=BLUE),
            Text("Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT)
        reduction_half.shift(RIGHT * 2 + DOWN * 0.5)
        
        self.play(Write(half_rxn_title))
        self.play(Write(oxidation_half), Write(reduction_half))
        
        # Balance electrons
        balance_title = Text("Step 2: Balance electrons", font_size=18, color=YELLOW)
        balance_title.shift(DOWN * 2)
        
        balanced_ox = Text("6 × (Fe²⁺ → Fe³⁺ + e⁻)", font_size=16)
        balanced_ox.next_to(balance_title, DOWN).shift(LEFT * 2)
        
        self.play(Write(balance_title), Write(balanced_ox))
        
        # Final balanced equation
        final_title = Text("Step 3: Add half-reactions", font_size=18, color=YELLOW)
        final_title.shift(DOWN * 3.5)
        
        final_eq = Text("6Fe²⁺ + Cr₂O₇²⁻ + 14H⁺ → 6Fe³⁺ + 2Cr³⁺ + 7H₂O", 
                       font_size=16, color=GREEN)
        final_eq.next_to(final_title, DOWN)
        
        self.play(Write(final_title), Write(final_eq))
    
    def show_oxidation_state_changes(self):
        """Highlight oxidation state changes"""
        # Create oxidation state tracker
        ox_tracker = VGroup(
            Text("Oxidation States:", font_size=20, color=YELLOW),
            Text("Zn: 0 → +2 (oxidation)", font_size=18, color=RED),
            Text("Cu: +2 → 0 (reduction)", font_size=18, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT)
        ox_tracker.to_corner(DR)
        
        self.play(Write(ox_tracker))
    
    def visualize_electron_flow(self):
        """Create visual representation of electron flow"""
        # Create electron flow diagram
        electron_source = Circle(radius=0.5, color=RED, fill_opacity=0.5)
        electron_source.shift(LEFT * 3)
        source_label = Text("Fe²⁺", font_size=16)
        source_label.move_to(electron_source)
        
        electron_sink = Circle(radius=0.5, color=BLUE, fill_opacity=0.5)
        electron_sink.shift(RIGHT * 3)
        sink_label = Text("MnO₄⁻", font_size=16)
        sink_label.move_to(electron_sink)
        
        self.play(Create(electron_source), Write(source_label),
                 Create(electron_sink), Write(sink_label))
        
        # Animate electron flow
        for i in range(5):
            electron = self.create_single_electron()
            electron.move_to(electron_source)
            
            path = ArcBetweenPoints(
                electron_source.get_center(),
                electron_sink.get_center(),
                angle=PI/3
            )
            
            self.play(
                MoveAlongPath(electron, path),
                run_time=0.5
            )
            self.play(FadeOut(electron))
    
    def create_metal_atom(self, symbol, color):
        """Create metal atom representation"""
        atom = Circle(radius=0.4, color=color, fill_opacity=0.9)
        label = Text(symbol, font_size=20, color=WHITE)
        label.move_to(atom)
        return VGroup(atom, label)
    
    def create_ion(self, formula, color):
        """Create ion representation"""
        ion = Circle(radius=0.4, color=color, fill_opacity=0.7)
        label = Text(formula, font_size=18, color=WHITE if color != WHITE else BLACK)
        label.move_to(ion)
        return VGroup(ion, label)
    
    def create_electron_pair(self):
        """Create electron pair representation"""
        e1 = Dot(radius=0.08, color=YELLOW)
        e1.shift(UP * 0.1)
        e2 = Dot(radius=0.08, color=YELLOW)
        e2.shift(DOWN * 0.1)
        
        e_label = Text("2e⁻", font_size=14, color=YELLOW)
        e_label.next_to(VGroup(e1, e2), RIGHT)
        
        return VGroup(e1, e2, e_label)
    
    def create_single_electron(self):
        """Create single electron"""
        electron = Dot(radius=0.06, color=YELLOW)
        e_label = Text("e⁻", font_size=12, color=YELLOW)
        e_label.next_to(electron, RIGHT, buff=0.1)
        return VGroup(electron, e_label)