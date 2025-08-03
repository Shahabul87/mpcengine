from manim import *
import numpy as np


class InteractivePeriodicTable(Scene):
    """Interactive periodic table with element properties and trends"""
    
    def __init__(self, highlight_group="", show_trend="", show_orbitals=False,
                 zoom_element="", animation_speed=1.0, **kwargs):
        self.highlight_group = highlight_group  # metals, nonmetals, metalloids, noble_gases, etc.
        self.show_trend = show_trend  # atomic_radius, electronegativity, ionization_energy
        self.show_orbitals = show_orbitals
        self.zoom_element = zoom_element
        self.animation_speed = animation_speed
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Periodic Table of Elements", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create periodic table
        table = self.create_periodic_table()
        self.play(Create(table), run_time=3/self.animation_speed)
        
        # Highlight specific groups if requested
        if self.highlight_group:
            self.highlight_element_group(table)
        
        # Show trends if requested
        if self.show_trend:
            self.show_periodic_trend(table)
        
        # Zoom to specific element if requested
        if self.zoom_element:
            self.zoom_to_element(table)
        
        self.wait(2)
    
    def create_periodic_table(self):
        """Create a simplified periodic table"""
        table = VGroup()
        
        # Element data (simplified)
        elements = self.get_element_data()
        
        # Create element boxes
        cell_size = 0.4
        start_x = -6
        start_y = 3
        
        for element in elements:
            row = element["period"] - 1
            col = element["group"] - 1
            
            # Adjust for gaps in the table
            if element["group"] >= 3 and element["period"] in [2, 3]:
                col += 10  # Gap for transition metals
            
            x = start_x + col * cell_size * 1.1
            y = start_y - row * cell_size * 1.1
            
            # Create element cell
            cell = self.create_element_cell(element, cell_size)
            cell.move_to([x, y, 0])
            table.add(cell)
        
        return table
    
    def create_element_cell(self, element, size):
        """Create individual element cell"""
        cell = VGroup()
        
        # Box
        box = Square(side_length=size)
        box.set_fill(self.get_element_color(element), opacity=0.7)
        box.set_stroke(WHITE, width=1)
        
        # Symbol
        symbol = Text(element["symbol"], font_size=int(size * 50))
        symbol.move_to(box.get_center())
        
        # Store element data
        cell.element_data = element
        
        cell.add(box, symbol)
        return cell
    
    def get_element_color(self, element):
        """Get color based on element type"""
        element_type = element.get("type", "unknown")
        
        color_map = {
            "alkali_metal": RED,
            "alkaline_earth": ORANGE,
            "transition_metal": YELLOW,
            "metalloid": GREEN,
            "nonmetal": BLUE,
            "halogen": PURPLE,
            "noble_gas": PINK,
            "lanthanide": TEAL,
            "actinide": MAROON
        }
        
        return color_map.get(element_type, GRAY)
    
    def get_element_data(self):
        """Get periodic table data (simplified subset)"""
        # This is a simplified version - in production, load from a data file
        elements = [
            # Period 1
            {"symbol": "H", "name": "Hydrogen", "number": 1, "period": 1, "group": 1, 
             "type": "nonmetal", "atomic_radius": 53, "electronegativity": 2.20},
            {"symbol": "He", "name": "Helium", "number": 2, "period": 1, "group": 18,
             "type": "noble_gas", "atomic_radius": 31, "electronegativity": None},
            
            # Period 2
            {"symbol": "Li", "name": "Lithium", "number": 3, "period": 2, "group": 1,
             "type": "alkali_metal", "atomic_radius": 167, "electronegativity": 0.98},
            {"symbol": "Be", "name": "Beryllium", "number": 4, "period": 2, "group": 2,
             "type": "alkaline_earth", "atomic_radius": 112, "electronegativity": 1.57},
            {"symbol": "B", "name": "Boron", "number": 5, "period": 2, "group": 13,
             "type": "metalloid", "atomic_radius": 87, "electronegativity": 2.04},
            {"symbol": "C", "name": "Carbon", "number": 6, "period": 2, "group": 14,
             "type": "nonmetal", "atomic_radius": 67, "electronegativity": 2.55},
            {"symbol": "N", "name": "Nitrogen", "number": 7, "period": 2, "group": 15,
             "type": "nonmetal", "atomic_radius": 56, "electronegativity": 3.04},
            {"symbol": "O", "name": "Oxygen", "number": 8, "period": 2, "group": 16,
             "type": "nonmetal", "atomic_radius": 48, "electronegativity": 3.44},
            {"symbol": "F", "name": "Fluorine", "number": 9, "period": 2, "group": 17,
             "type": "halogen", "atomic_radius": 42, "electronegativity": 3.98},
            {"symbol": "Ne", "name": "Neon", "number": 10, "period": 2, "group": 18,
             "type": "noble_gas", "atomic_radius": 38, "electronegativity": None},
            
            # Period 3 (partial)
            {"symbol": "Na", "name": "Sodium", "number": 11, "period": 3, "group": 1,
             "type": "alkali_metal", "atomic_radius": 190, "electronegativity": 0.93},
            {"symbol": "Mg", "name": "Magnesium", "number": 12, "period": 3, "group": 2,
             "type": "alkaline_earth", "atomic_radius": 145, "electronegativity": 1.31},
            {"symbol": "Al", "name": "Aluminum", "number": 13, "period": 3, "group": 13,
             "type": "metal", "atomic_radius": 118, "electronegativity": 1.61},
            {"symbol": "Si", "name": "Silicon", "number": 14, "period": 3, "group": 14,
             "type": "metalloid", "atomic_radius": 111, "electronegativity": 1.90},
            {"symbol": "P", "name": "Phosphorus", "number": 15, "period": 3, "group": 15,
             "type": "nonmetal", "atomic_radius": 98, "electronegativity": 2.19},
            {"symbol": "S", "name": "Sulfur", "number": 16, "period": 3, "group": 16,
             "type": "nonmetal", "atomic_radius": 88, "electronegativity": 2.58},
            {"symbol": "Cl", "name": "Chlorine", "number": 17, "period": 3, "group": 17,
             "type": "halogen", "atomic_radius": 79, "electronegativity": 3.16},
            {"symbol": "Ar", "name": "Argon", "number": 18, "period": 3, "group": 18,
             "type": "noble_gas", "atomic_radius": 71, "electronegativity": None},
        ]
        
        return elements
    
    def highlight_element_group(self, table):
        """Highlight specific groups of elements"""
        group_map = {
            "metals": ["alkali_metal", "alkaline_earth", "transition_metal"],
            "nonmetals": ["nonmetal", "halogen", "noble_gas"],
            "metalloids": ["metalloid"],
            "noble_gases": ["noble_gas"],
            "halogens": ["halogen"]
        }
        
        if self.highlight_group not in group_map:
            return
        
        types_to_highlight = group_map[self.highlight_group]
        
        # Create highlight effect
        for cell in table:
            if hasattr(cell, 'element_data'):
                element_type = cell.element_data.get("type", "")
                if element_type in types_to_highlight:
                    # Create glow effect
                    glow = Circle(radius=0.3)
                    glow.move_to(cell.get_center())
                    glow.set_fill(YELLOW, opacity=0)
                    glow.set_stroke(YELLOW, width=3)
                    
                    self.play(
                        Create(glow),
                        glow.animate.set_stroke(width=6),
                        rate_func=there_and_back,
                        run_time=1/self.animation_speed
                    )
                    self.remove(glow)
        
        # Add label
        label = Text(f"{self.highlight_group.replace('_', ' ').title()}", font_size=24)
        label.to_corner(UR)
        self.play(Write(label))
    
    def show_periodic_trend(self, table):
        """Visualize periodic trends"""
        trend_label = Text(f"Trend: {self.show_trend.replace('_', ' ').title()}", 
                          font_size=24)
        trend_label.to_corner(UL)
        self.play(Write(trend_label))
        
        # Create color gradient based on trend
        if self.show_trend == "atomic_radius":
            self.show_atomic_radius_trend(table)
        elif self.show_trend == "electronegativity":
            self.show_electronegativity_trend(table)
        elif self.show_trend == "ionization_energy":
            self.show_ionization_energy_trend(table)
    
    def show_atomic_radius_trend(self, table):
        """Show atomic radius trend"""
        # Get min and max radius values
        radii = []
        for cell in table:
            if hasattr(cell, 'element_data'):
                radius = cell.element_data.get("atomic_radius", 0)
                if radius > 0:
                    radii.append(radius)
        
        min_radius = min(radii)
        max_radius = max(radii)
        
        # Update cell sizes based on atomic radius
        for cell in table:
            if hasattr(cell, 'element_data'):
                radius = cell.element_data.get("atomic_radius", 0)
                if radius > 0:
                    # Normalize radius
                    normalized = (radius - min_radius) / (max_radius - min_radius)
                    scale_factor = 0.5 + normalized * 0.5
                    
                    self.play(
                        cell.animate.scale(scale_factor),
                        run_time=0.5/self.animation_speed
                    )
        
        # Add arrows showing trend
        arrow_right = Arrow(LEFT * 3, RIGHT * 3, color=GREEN)
        arrow_right.next_to(table, DOWN)
        arrow_down = Arrow(UP * 2, DOWN * 2, color=GREEN)
        arrow_down.next_to(table, RIGHT)
        
        radius_label = Text("Atomic Radius Increases", font_size=16)
        radius_label.next_to(arrow_right, DOWN)
        
        self.play(Create(arrow_right), Create(arrow_down), Write(radius_label))
    
    def show_electronegativity_trend(self, table):
        """Show electronegativity trend"""
        # Create color scale
        for cell in table:
            if hasattr(cell, 'element_data'):
                en = cell.element_data.get("electronegativity")
                if en is not None:
                    # Color from red (low) to blue (high)
                    normalized = (en - 0.5) / 3.5  # Approximate range
                    color = interpolate_color(RED, BLUE, normalized)
                    
                    box = cell[0]  # The square
                    self.play(
                        box.animate.set_fill(color, opacity=0.8),
                        run_time=0.3/self.animation_speed
                    )
        
        # Add arrows showing trend
        arrow_right = Arrow(RIGHT * 3, LEFT * 3, color=BLUE)
        arrow_right.next_to(table, DOWN)
        arrow_down = Arrow(DOWN * 2, UP * 2, color=BLUE)
        arrow_down.next_to(table, RIGHT)
        
        en_label = Text("Electronegativity Increases", font_size=16)
        en_label.next_to(arrow_right, DOWN)
        
        self.play(Create(arrow_right), Create(arrow_down), Write(en_label))
    
    def show_ionization_energy_trend(self, table):
        """Show ionization energy trend (similar to electronegativity)"""
        # Similar implementation to electronegativity
        # For brevity, using same visual as electronegativity
        self.show_electronegativity_trend(table)
    
    def zoom_to_element(self, table):
        """Zoom to a specific element and show details"""
        # Find the element
        target_cell = None
        for cell in table:
            if hasattr(cell, 'element_data'):
                if cell.element_data["symbol"].lower() == self.zoom_element.lower():
                    target_cell = cell
                    break
        
        if not target_cell:
            return
        
        # Zoom to element
        self.play(
            table.animate.scale(3).move_to(ORIGIN),
            target_cell.animate.move_to(ORIGIN),
            run_time=2/self.animation_speed
        )
        
        # Show element details
        element = target_cell.element_data
        details = VGroup(
            Text(f"{element['name']} ({element['symbol']})", font_size=32),
            Text(f"Atomic Number: {element['number']}", font_size=20),
            Text(f"Type: {element['type'].replace('_', ' ').title()}", font_size=20),
            Text(f"Atomic Radius: {element.get('atomic_radius', 'N/A')} pm", font_size=20),
            Text(f"Electronegativity: {element.get('electronegativity', 'N/A')}", font_size=20)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        details.next_to(target_cell, RIGHT, buff=1)
        self.play(Write(details))
        
        if self.show_orbitals:
            self.show_element_orbitals(element)
    
    def show_element_orbitals(self, element):
        """Show electron configuration for zoomed element"""
        config = self.get_electron_configuration(element["number"])
        
        config_text = Text(f"Electron Configuration: {config}", font_size=18)
        config_text.to_edge(DOWN)
        self.play(Write(config_text))


class PeriodicTrends(Scene):
    """Animated visualization of periodic trends"""
    
    def __init__(self, trend_type="all", show_exceptions=True, 
                 animation_style="wave", **kwargs):
        self.trend_type = trend_type  # all, atomic_radius, ionization_energy, etc.
        self.show_exceptions = show_exceptions
        self.animation_style = animation_style  # wave, sequential, simultaneous
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text("Periodic Trends", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create simplified periodic table grid
        grid = self.create_trend_grid()
        self.play(Create(grid))
        
        # Show different trends
        if self.trend_type == "all" or self.trend_type == "atomic_radius":
            self.show_atomic_radius_trend(grid)
        
        if self.trend_type == "all" or self.trend_type == "ionization_energy":
            self.show_ionization_energy_trend(grid)
        
        if self.trend_type == "all" or self.trend_type == "electronegativity":
            self.show_electronegativity_trend(grid)
        
        if self.show_exceptions:
            self.highlight_exceptions()
        
        self.wait(2)
    
    def create_trend_grid(self):
        """Create a simplified grid representing the periodic table"""
        grid = VGroup()
        
        rows = 7
        cols = 18
        cell_size = 0.3
        
        for row in range(rows):
            for col in range(cols):
                # Skip gaps in periodic table
                if row < 2 and 1 < col < 12:
                    continue
                
                x = (col - 9) * cell_size * 1.2
                y = (3 - row) * cell_size * 1.2
                
                cell = Square(side_length=cell_size)
                cell.set_fill(BLUE, opacity=0.3)
                cell.set_stroke(WHITE, width=1)
                cell.move_to([x, y, 0])
                
                # Store position info
                cell.row = row
                cell.col = col
                
                grid.add(cell)
        
        return grid
    
    def show_atomic_radius_trend(self, grid):
        """Animate atomic radius trend"""
        subtitle = Text("Atomic Radius", font_size=24, color=GREEN)
        subtitle.to_corner(UL)
        self.play(Write(subtitle))
        
        # Create size variation
        if self.animation_style == "wave":
            # Wave animation from top-right to bottom-left
            for cell in grid:
                delay = (cell.row + (17 - cell.col)) * 0.05
                scale = 0.5 + (cell.row / 6) * 0.5 + ((17 - cell.col) / 17) * 0.5
                
                self.play(
                    cell.animate.scale(scale),
                    run_time=0.5,
                    lag_ratio=delay
                )
        else:
            # Simultaneous animation
            animations = []
            for cell in grid:
                scale = 0.5 + (cell.row / 6) * 0.5 + ((17 - cell.col) / 17) * 0.5
                animations.append(cell.animate.scale(scale))
            
            self.play(*animations, run_time=2)
        
        # Add directional arrows
        self.add_trend_arrows("atomic_radius")
        
        self.wait(2)
        
        # Reset
        self.play(*[cell.animate.scale(1/cell.get_height() * 0.3) for cell in grid])
        self.play(FadeOut(subtitle))
    
    def show_ionization_energy_trend(self, grid):
        """Animate ionization energy trend"""
        subtitle = Text("Ionization Energy", font_size=24, color=YELLOW)
        subtitle.to_corner(UL)
        self.play(Write(subtitle))
        
        # Create color gradient (opposite of atomic radius)
        for cell in grid:
            # Higher ionization energy towards top-right
            intensity = (1 - cell.row / 6) * (cell.col / 17)
            color = interpolate_color(RED, YELLOW, intensity)
            
            self.play(
                cell.animate.set_fill(color, opacity=0.8),
                run_time=0.1
            )
        
        # Add directional arrows
        self.add_trend_arrows("ionization_energy")
        
        self.wait(2)
        
        # Reset
        self.play(*[cell.animate.set_fill(BLUE, opacity=0.3) for cell in grid])
        self.play(FadeOut(subtitle))
    
    def show_electronegativity_trend(self, grid):
        """Animate electronegativity trend"""
        subtitle = Text("Electronegativity", font_size=24, color=PURPLE)
        subtitle.to_corner(UL)
        self.play(Write(subtitle))
        
        # Create intensity visualization
        for cell in grid:
            # Skip noble gases (col 17)
            if cell.col == 17:
                continue
            
            # Higher electronegativity towards top-right
            intensity = (1 - cell.row / 6) * (cell.col / 16)
            
            # Create pulsing effect
            self.play(
                cell.animate.set_stroke(PURPLE, width=5 * intensity),
                rate_func=there_and_back,
                run_time=1
            )
        
        # Add directional arrows
        self.add_trend_arrows("electronegativity")
        
        self.wait(2)
        self.play(FadeOut(subtitle))
    
    def add_trend_arrows(self, trend_type):
        """Add arrows indicating trend direction"""
        if trend_type == "atomic_radius":
            # Increases down and left
            arrow_down = Arrow(UP, DOWN, color=GREEN)
            arrow_down.next_to(self.mobjects[1], RIGHT)
            arrow_left = Arrow(RIGHT, LEFT, color=GREEN)
            arrow_left.next_to(self.mobjects[1], DOWN)
            
            label = Text("Increases →", font_size=16, color=GREEN)
            label.next_to(arrow_left, DOWN)
            
            self.play(Create(arrow_down), Create(arrow_left), Write(label))
        
        elif trend_type in ["ionization_energy", "electronegativity"]:
            # Increases up and right
            arrow_up = Arrow(DOWN, UP, color=YELLOW if trend_type == "ionization_energy" else PURPLE)
            arrow_up.next_to(self.mobjects[1], RIGHT)
            arrow_right = Arrow(LEFT, RIGHT, color=YELLOW if trend_type == "ionization_energy" else PURPLE)
            arrow_right.next_to(self.mobjects[1], DOWN)
            
            label = Text("Increases →", font_size=16, 
                        color=YELLOW if trend_type == "ionization_energy" else PURPLE)
            label.next_to(arrow_right, DOWN)
            
            self.play(Create(arrow_up), Create(arrow_right), Write(label))
    
    def highlight_exceptions(self):
        """Highlight common exceptions to trends"""
        exception_text = Text("Notable Exceptions:", font_size=20, color=ORANGE)
        exception_text.to_corner(DR)
        
        exceptions = VGroup(
            Text("• Be > B (ionization energy)", font_size=16),
            Text("• N > O (ionization energy)", font_size=16),
            Text("• Noble gases (electronegativity)", font_size=16)
        ).arrange(DOWN, aligned_edge=LEFT)
        exceptions.next_to(exception_text, UP)
        
        self.play(Write(exception_text), Write(exceptions))


class ElementProperties(Scene):
    """Detailed visualization of element properties"""
    
    def __init__(self, element="carbon", show_isotopes=True, show_compounds=True,
                 show_allotropes=True, **kwargs):
        self.element = element
        self.show_isotopes = show_isotopes
        self.show_compounds = show_compounds
        self.show_allotropes = show_allotropes
        super().__init__(**kwargs)
    
    def construct(self):
        # Title
        title = Text(f"Element Properties: {self.element.title()}", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Get element data
        element_data = self.get_element_properties()
        
        # Show basic properties
        self.show_basic_properties(element_data)
        
        # Show atomic structure
        self.show_atomic_structure(element_data)
        
        if self.show_isotopes:
            self.show_isotope_information(element_data)
        
        if self.show_compounds and self.element in ["carbon", "oxygen", "nitrogen"]:
            self.show_common_compounds(element_data)
        
        if self.show_allotropes and self.element == "carbon":
            self.show_allotrope_structures()
        
        self.wait(2)
    
    def get_element_properties(self):
        """Get detailed element properties"""
        # Simplified data - in production, load from comprehensive database
        properties = {
            "carbon": {
                "number": 6,
                "mass": 12.011,
                "electron_config": "1s² 2s² 2p²",
                "oxidation_states": [-4, -3, -2, -1, 0, 1, 2, 3, 4],
                "electronegativity": 2.55,
                "atomic_radius": 67,
                "melting_point": 3823,  # K
                "boiling_point": 4098,  # K
                "density": 2.267,  # g/cm³
                "isotopes": [
                    {"mass": 12, "abundance": 98.93, "stable": True},
                    {"mass": 13, "abundance": 1.07, "stable": True},
                    {"mass": 14, "abundance": "trace", "stable": False, "half_life": "5,730 years"}
                ],
                "compounds": ["CO₂", "CH₄", "C₆H₁₂O₆"],
                "allotropes": ["diamond", "graphite", "graphene", "fullerene"]
            },
            "oxygen": {
                "number": 8,
                "mass": 15.999,
                "electron_config": "1s² 2s² 2p⁴",
                "oxidation_states": [-2, -1, 0, 1, 2],
                "electronegativity": 3.44,
                "atomic_radius": 48,
                "melting_point": 54.36,
                "boiling_point": 90.20,
                "density": 0.001429,
                "isotopes": [
                    {"mass": 16, "abundance": 99.757, "stable": True},
                    {"mass": 17, "abundance": 0.038, "stable": True},
                    {"mass": 18, "abundance": 0.205, "stable": True}
                ],
                "compounds": ["H₂O", "CO₂", "O₃"],
                "allotropes": ["O₂", "O₃"]
            }
        }
        
        return properties.get(self.element, properties["carbon"])
    
    def show_basic_properties(self, data):
        """Display basic element properties"""
        props = VGroup(
            Text(f"Atomic Number: {data['number']}", font_size=20),
            Text(f"Atomic Mass: {data['mass']} u", font_size=20),
            Text(f"Electron Configuration: {data['electron_config']}", font_size=20),
            Text(f"Electronegativity: {data['electronegativity']}", font_size=20),
            Text(f"Atomic Radius: {data['atomic_radius']} pm", font_size=20),
            Text(f"Density: {data['density']} g/cm³", font_size=20)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        props.to_edge(LEFT).shift(DOWN)
        self.play(Write(props))
    
    def show_atomic_structure(self, data):
        """Show atomic structure visualization"""
        # Create Bohr model
        atom = VGroup()
        
        # Nucleus
        nucleus = Circle(radius=0.3, color=RED, fill_opacity=1)
        nucleus_label = Text(str(data['number']), font_size=16, color=WHITE)
        nucleus_label.move_to(nucleus)
        
        # Electron shells
        shells = self.create_electron_shells(data['number'])
        
        atom.add(nucleus, nucleus_label, shells)
        atom.scale(0.8).to_edge(RIGHT).shift(DOWN)
        
        self.play(Create(atom))
    
    def create_electron_shells(self, atomic_number):
        """Create electron shells for Bohr model"""
        shells = VGroup()
        electron_config = [2, 8, 8, 18, 18, 32, 32]  # Max electrons per shell
        
        electrons_placed = 0
        shell_radius = 0.6
        
        for shell_num, max_electrons in enumerate(electron_config):
            if electrons_placed >= atomic_number:
                break
            
            # Create shell circle
            shell = Circle(radius=shell_radius, color=GRAY, stroke_width=1)
            shells.add(shell)
            
            # Add electrons
            electrons_in_shell = min(max_electrons, atomic_number - electrons_placed)
            angle_step = 2 * PI / electrons_in_shell
            
            for i in range(electrons_in_shell):
                angle = i * angle_step
                electron_pos = shell_radius * np.array([np.cos(angle), np.sin(angle), 0])
                electron = Dot(electron_pos, radius=0.05, color=BLUE)
                shells.add(electron)
            
            electrons_placed += electrons_in_shell
            shell_radius += 0.4
        
        return shells
    
    def show_isotope_information(self, data):
        """Display isotope information"""
        isotope_title = Text("Isotopes:", font_size=24, color=GREEN)
        isotope_title.to_corner(UR)
        self.play(Write(isotope_title))
        
        isotopes = VGroup()
        for isotope in data["isotopes"]:
            iso_text = Text(
                f"¹{isotope['mass']}{self.element[0].upper()}: {isotope['abundance']}%",
                font_size=18
            )
            if not isotope["stable"]:
                iso_text.set_color(YELLOW)
                half_life = Text(f"  t½ = {isotope['half_life']}", font_size=14)
                half_life.next_to(iso_text, RIGHT)
                iso_text = VGroup(iso_text, half_life)
            
            isotopes.add(iso_text)
        
        isotopes.arrange(DOWN, aligned_edge=LEFT)
        isotopes.next_to(isotope_title, DOWN)
        self.play(Write(isotopes))
    
    def show_common_compounds(self, data):
        """Show common compounds"""
        compound_title = Text("Common Compounds:", font_size=24, color=PURPLE)
        compound_title.to_edge(DOWN).shift(UP * 2)
        self.play(Write(compound_title))
        
        compounds = VGroup()
        for compound in data["compounds"]:
            comp_text = Text(compound, font_size=20)
            compounds.add(comp_text)
        
        compounds.arrange(RIGHT, buff=1)
        compounds.next_to(compound_title, DOWN)
        self.play(Write(compounds))
    
    def show_allotrope_structures(self):
        """Show different allotrope structures for carbon"""
        allotrope_title = Text("Carbon Allotropes:", font_size=24, color=ORANGE)
        allotrope_title.to_edge(DOWN)
        self.play(Write(allotrope_title))
        
        # Create simple representations
        allotropes = VGroup()
        
        # Diamond (tetrahedral)
        diamond = self.create_diamond_structure()
        diamond_label = Text("Diamond", font_size=14)
        diamond_label.next_to(diamond, DOWN)
        
        # Graphite (layered)
        graphite = self.create_graphite_structure()
        graphite_label = Text("Graphite", font_size=14)
        graphite_label.next_to(graphite, DOWN)
        
        # Graphene (single layer)
        graphene = self.create_graphene_structure()
        graphene_label = Text("Graphene", font_size=14)
        graphene_label.next_to(graphene, DOWN)
        
        allotropes.add(
            VGroup(diamond, diamond_label),
            VGroup(graphite, graphite_label),
            VGroup(graphene, graphene_label)
        )
        allotropes.arrange(RIGHT, buff=1)
        allotropes.scale(0.5)
        allotropes.next_to(allotrope_title, UP)
        
        self.play(Create(allotropes))
    
    def create_diamond_structure(self):
        """Create simplified diamond structure"""
        structure = VGroup()
        
        # Create tetrahedral arrangement
        positions = [
            ORIGIN,
            UP + RIGHT,
            UP + LEFT,
            DOWN + 0.5 * RIGHT,
            DOWN + 0.5 * LEFT
        ]
        
        # Add carbon atoms
        for pos in positions:
            atom = Dot(pos * 0.3, radius=0.08, color=BLACK)
            structure.add(atom)
        
        # Add bonds
        bonds = [
            (0, 1), (0, 2), (0, 3), (0, 4),
            (1, 2), (3, 4)
        ]
        
        for i, j in bonds:
            bond = Line(
                positions[i] * 0.3,
                positions[j] * 0.3,
                stroke_width=2,
                color=GRAY
            )
            structure.add(bond)
        
        return structure
    
    def create_graphite_structure(self):
        """Create simplified graphite structure"""
        structure = VGroup()
        
        # Create hexagonal layers
        for layer in range(3):
            y_offset = layer * 0.5
            hex_layer = RegularPolygon(6, radius=0.4)
            hex_layer.set_stroke(GRAY, width=2)
            hex_layer.shift(UP * y_offset)
            
            # Add some atoms
            for vertex in hex_layer.get_vertices():
                atom = Dot(vertex, radius=0.05, color=BLACK)
                structure.add(atom)
            
            structure.add(hex_layer)
        
        return structure
    
    def create_graphene_structure(self):
        """Create simplified graphene structure"""
        structure = VGroup()
        
        # Create hexagonal lattice
        for i in range(3):
            for j in range(2):
                hex_cell = RegularPolygon(6, radius=0.3)
                hex_cell.set_stroke(GRAY, width=2)
                hex_cell.shift(RIGHT * i * 0.5 + UP * j * 0.4)
                
                # Add atoms at vertices
                for vertex in hex_cell.get_vertices():
                    atom = Dot(vertex, radius=0.04, color=BLACK)
                    structure.add(atom)
                
                structure.add(hex_cell)
        
        structure.move_to(ORIGIN)
        return structure