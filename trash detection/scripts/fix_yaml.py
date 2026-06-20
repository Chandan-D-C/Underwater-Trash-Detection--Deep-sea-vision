"""Fix data.yaml file with correct format"""
from pathlib import Path

# Get absolute path
base_path = Path(__file__).parent.parent / 'dataset' / 'yolo_format'

# Create proper YAML content
yaml_content = f"""# TrashCan 1.0 Dataset Configuration
path: {base_path.absolute()}
train: train/images
val: val/images
test: test/images

# Number of classes
nc: 22

# Class names
names:
  0: trash_bag
  1: trash_bottle
  2: trash_can
  3: trash_cardboard
  4: trash_cloth
  5: trash_container
  6: trash_cup
  7: trash_fabric
  8: trash_fishing_gear
  9: trash_glass
  10: trash_metal
  11: trash_net
  12: trash_paper
  13: trash_plastic
  14: trash_rope
  15: trash_rubber
  16: trash_snack_wrapper
  17: trash_straw
  18: trash_styrofoam
  19: trash_tire
  20: trash_unknown_instance
  21: trash_wreckage
"""

# Write to file
yaml_file = base_path / 'data.yaml'
yaml_file.write_text(yaml_content)

print(f"✓ Fixed data.yaml at {yaml_file}")
print("Ready to train!")
