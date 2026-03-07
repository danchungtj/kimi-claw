---
name: Manim Chemistry
description: Quick reference for manim-chemistry plugin. Create molecular structures, periodic table elements, and chemical reaction animations.
---

# Manim Chemistry Plugin

Use this skill when generating chemistry-related Manim animations including molecules, reactions, and periodic table elements.

## Installation
```bash
pip install manim-chemistry
```

## Basic Import
```python
from manim import *
from manim_chemistry import *
```

## Core Features

### 1. Periodic Table Element
```python
from manim import *
from manim_chemistry import *

class ElementDemo(Scene):
    def construct(self):
        # Create element card
        hydrogen = Element(
            atomic_number=1,
            symbol="H",
            name="Hydrogen",
            atomic_mass=1.008
        )
        self.play(Create(hydrogen))
        self.wait(2)
```

### 2. Simple Molecule (2D)
```python
class WaterMolecule2D(Scene):
    def construct(self):
        # Create water molecule from SMILES
        water = MMoleculeObject.from_mol_file("H2O.mol")
        # Or from SMILES string
        water = MMoleculeObject.from_smiles("O")
        
        self.play(Create(water))
        self.wait(2)
```

### 3. 3D Molecule
```python
class Molecule3D(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=75*DEGREES, theta=-45*DEGREES)
        
        # From MOL file or built-in
        molecule = ThreeDMolecule.from_mol_file("caffeine.mol")
        
        self.play(Create(molecule))
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(5)
```

### 4. Ball-and-Stick Model
```python
class BallAndStick(Scene):
    def construct(self):
        # Create methane CH4
        carbon = Atom("C", position=ORIGIN)
        h1 = Atom("H", position=UP)
        h2 = Atom("H", position=DOWN)
        h3 = Atom("H", position=LEFT)
        h4 = Atom("H", position=RIGHT)
        
        bonds = VGroup(
            Line(carbon.get_center(), h1.get_center()),
            Line(carbon.get_center(), h2.get_center()),
            Line(carbon.get_center(), h3.get_center()),
            Line(carbon.get_center(), h4.get_center()),
        )
        
        molecule = VGroup(carbon, h1, h2, h3, h4, bonds)
        self.play(Create(molecule))
```

### 5. Chemical Reaction
```python
class ChemicalReaction(Scene):
    def construct(self):
        # Reactants
        h2 = MathTex("H_2", font_size=48)
        plus1 = MathTex("+", font_size=48)
        o2 = MathTex("O_2", font_size=48)
        
        # Arrow
        arrow = MathTex(r"\rightarrow", font_size=48)
        
        # Product
        h2o = MathTex("2H_2O", font_size=48)
        
        # Arrange
        equation = VGroup(h2, plus1, o2, arrow, h2o).arrange(RIGHT, buff=0.5)
        
        self.play(Write(h2), Write(plus1), Write(o2))
        self.play(Write(arrow))
        self.play(Write(h2o))
        self.wait(2)
```

## Common Molecules (SMILES)

| Molecule | SMILES |
|----------|--------|
| Water | `O` |
| Methane | `C` |
| Ethanol | `CCO` |
| Benzene | `c1ccccc1` |
| Glucose | `OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O` |
| Caffeine | `Cn1cnc2c1c(=O)n(c(=O)n2C)C` |

## Element Colors

| Element | Color |
|---------|-------|
| H (Hydrogen) | White |
| C (Carbon) | Gray/Black |
| N (Nitrogen) | Blue |
| O (Oxygen) | Red |
| S (Sulfur) | Yellow |
| P (Phosphorus) | Orange |

## Tips

1. **MOL files**: Download from PubChem or ChemSpider
2. **SMILES**: Use RDKit or online converters
3. **3D rotation**: Use `begin_ambient_camera_rotation()`
4. **Labels**: Add element symbols with `Text()` near atoms

## Example: Labeled Molecule

```python
class LabeledMolecule(Scene):
    def construct(self):
        title = Text("Water Molecule (H₂O)", font_size=36, color="#4fc3f7")
        title.to_edge(UP)
        
        # Central oxygen
        oxygen = Circle(radius=0.5, color=RED, fill_opacity=0.8)
        o_label = Text("O", font_size=24).move_to(oxygen)
        
        # Hydrogen atoms
        h1 = Circle(radius=0.3, color=WHITE, fill_opacity=0.8)
        h1.shift(LEFT*1.2 + UP*0.5)
        h1_label = Text("H", font_size=20).move_to(h1)
        
        h2 = Circle(radius=0.3, color=WHITE, fill_opacity=0.8)
        h2.shift(RIGHT*1.2 + UP*0.5)
        h2_label = Text("H", font_size=20).move_to(h2)
        
        # Bonds
        bond1 = Line(oxygen.get_center(), h1.get_center(), color=GRAY)
        bond2 = Line(oxygen.get_center(), h2.get_center(), color=GRAY)
        
        molecule = VGroup(bond1, bond2, oxygen, h1, h2, o_label, h1_label, h2_label)
        
        self.play(Write(title))
        self.play(Create(molecule))
        self.wait(2)
```
