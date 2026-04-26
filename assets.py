import pygame
from pathlib import Path
from typing import Dict, Optional

# Base asset directory
ASSET_DIR = Path(__file__).parent / "asset"


def create_placeholder_surface(width: int = 32, height: int = 32, color: tuple = (255, 0, 255)) -> pygame.Surface:
    """Create a placeholder surface when asset loading fails."""
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    surface.fill(color)
    pygame.draw.rect(surface, (255, 255, 255), (0, 0, width, height), 2)
    return surface


def load_image_safe(path: Path, fallback_size: tuple = (32, 32)) -> pygame.Surface:
    """Load an image with FileNotFoundError handling. SVG files use placeholders."""
    try:
        # Pygame doesn't support SVG, use placeholder for SVG files
        if path.suffix == '.svg':
            return create_placeholder_surface(*fallback_size)
        
        image = pygame.image.load(str(path))
        
        if image.get_width() == 0 or image.get_height() == 0:
            return create_placeholder_surface(*fallback_size)
        # Don't convert_alpha() here - requires pygame.display to be initialized
        return image
    except (FileNotFoundError, pygame.error):
        return create_placeholder_surface(*fallback_size)


def load_directory_images(directory: Path, fallback_size: tuple = (32, 32)) -> Dict[str, pygame.Surface]:
    """Load all images from a directory into a dictionary."""
    images = {}
    if not directory.exists():
        return images
    
    for file_path in directory.iterdir():
        if file_path.is_file() and file_path.suffix in ['.png', '.svg', '.jpg', '.jpeg']:
            name = file_path.stem
            images[name] = load_image_safe(file_path, fallback_size)
    
    return images


def load_nested_directory_images(base_dir: Path, fallback_size: tuple = (32, 32)) -> Dict[str, Dict[str, pygame.Surface]]:
    """Load images from nested directories (e.g., tower tiers)."""
    nested_images = {}
    if not base_dir.exists():
        return nested_images
    
    for subdir in base_dir.iterdir():
        if subdir.is_dir():
            nested_images[subdir.name] = load_directory_images(subdir, fallback_size)
    
    return nested_images


# ============== MAP ASSETS ==============
class MapAssets:
    """Container for map-related assets."""
    
    def __init__(self):
        self.grass = load_image_safe(ASSET_DIR / "image" / "map" / "map-grass.png", (48, 48))
        self.stone = load_image_safe(ASSET_DIR / "image" / "map" / "map-stone.svg", (48, 48))
        self.tree = load_image_safe(ASSET_DIR / "image" / "map" / "map-tree.svg", (48, 48))
        
        self.all = {
            'grass': self.grass,
            'stone': self.stone,
            'tree': self.tree
        }


# ============== ENTITY ASSETS ==============
class EntityAssets:
    """Container for entity-related assets."""
    
    def __init__(self):
        self.base_dir = ASSET_DIR / "image" / "entity"
        
        # Tower assets
        self.arrow_tower = load_nested_directory_images(self.base_dir / "arrow-tower", (32, 32))
        self.bomb_tower = load_nested_directory_images(self.base_dir / "bomb-tower", (32, 32))
        self.cannon_tower = load_nested_directory_images(self.base_dir / "cannon-tower", (32, 32))
        self.mage_tower = load_nested_directory_images(self.base_dir / "mage-tower", (32, 32))
        self.melee_tower = load_nested_directory_images(self.base_dir / "melee-tower", (32, 32))
        
        # Building assets
        self.door = load_directory_images(self.base_dir / "door", (32, 32))
        self.gold_mine = load_directory_images(self.base_dir / "gold-mine", (32, 32))
        self.gold_stash = load_directory_images(self.base_dir / "gold-stash", (32, 32))
        self.harvester = load_directory_images(self.base_dir / "harvester", (32, 32))
        self.wall = load_directory_images(self.base_dir / "wall", (32, 32))
        self.slow_trap = load_directory_images(self.base_dir / "slow-trap", (32, 32))
        
        # Zombie assets
        self.zombie_blue = load_directory_images(self.base_dir / "zombie-blue", (32, 32))
        self.zombie_green = load_directory_images(self.base_dir / "zombie-green", (32, 32))
        self.zombie_orange = load_directory_images(self.base_dir / "zombie-orange", (32, 32))
        self.zombie_purple = load_directory_images(self.base_dir / "zombie-purple", (32, 32))
        self.zombie_red = load_directory_images(self.base_dir / "zombie-red", (32, 32))
        self.zombie_yellow = load_directory_images(self.base_dir / "zombie-yellow", (32, 32))
        self.zombie_boss = load_directory_images(self.base_dir / "zombie-boss", (64, 64))
        self.zombie_ranged_green = load_directory_images(self.base_dir / "zombie-ranged-green", (32, 32))
        
        # Player assets
        self.player = load_directory_images(self.base_dir / "player", (32, 32))
        
        # Pet assets
        self.pet_carl = load_directory_images(self.base_dir / "pet-carl", (32, 32))
        self.pet_ghost = load_directory_images(self.base_dir / "pet-ghost", (32, 32))
        self.pet_miner = load_directory_images(self.base_dir / "pet-miner", (32, 32))
        
        # Hat assets
        self.hat_horns = load_directory_images(self.base_dir / "hat-horns", (32, 32))
        
        # Spell assets
        self.heal_towers_spell = load_directory_images(self.base_dir / "heal-towers-spell", (32, 32))
        
        # Neutral assets
        self.neutral = load_directory_images(self.base_dir / "neutral", (32, 32))
        self.neutral_camp = load_directory_images(self.base_dir / "neutral-camp", (32, 32))
        
        # Convenience dictionaries
        self.towers = {
            'arrow': self.arrow_tower,
            'bomb': self.bomb_tower,
            'cannon': self.cannon_tower,
            'mage': self.mage_tower,
            'melee': self.melee_tower
        }
        
        self.buildings = {
            'door': self.door,
            'gold_mine': self.gold_mine,
            'gold_stash': self.gold_stash,
            'harvester': self.harvester,
            'wall': self.wall,
            'slow_trap': self.slow_trap
        }
        
        self.zombies = {
            'blue': self.zombie_blue,
            'green': self.zombie_green,
            'orange': self.zombie_orange,
            'purple': self.zombie_purple,
            'red': self.zombie_red,
            'yellow': self.zombie_yellow,
            'boss': self.zombie_boss,
            'ranged_green': self.zombie_ranged_green
        }
        
        self.pets = {
            'carl': self.pet_carl,
            'ghost': self.pet_ghost,
            'miner': self.pet_miner
        }


# ============== UI ASSETS ==============
class UIAssets:
    """Container for UI-related assets."""
    
    def __init__(self):
        self.base_dir = ASSET_DIR / "image" / "ui"
        
        # UI components
        self.time_bar = load_image_safe(self.base_dir / "ui-time-bar.png", (200, 20))
        
        # UI icons
        self.icons = load_directory_images(self.base_dir / "icons", (32, 32))
        
        # UI entities
        self.entities = load_directory_images(self.base_dir / "entities", (32, 32))
        
        # Inventory items
        self.inventory = load_directory_images(self.base_dir / "inventory", (32, 32))
        
        self.all = {
            'time_bar': self.time_bar,
            'icons': self.icons,
            'entities': self.entities,
            'inventory': self.inventory
        }


# ============== MAIN ASSET LOADER ==============
class Assets:
    """Main asset container that holds all game assets."""
    
    def __init__(self):
        self.map = MapAssets()
        self.entity = EntityAssets()
        self.ui = UIAssets()
    
    def get_map_asset(self, name: str) -> Optional[pygame.Surface]:
        """Get a map asset by name."""
        return self.map.all.get(name)
    
    def get_tower_asset(self, tower_type: str, tier: str, part: str) -> Optional[pygame.Surface]:
        """Get a tower asset by type, tier, and part (base/head/projectile)."""
        tower_data = self.entity.towers.get(tower_type)
        if tower_data and tier in tower_data:
            return tower_data[tier].get(part)
        return None
    
    def get_zombie_asset(self, zombie_type: str, variant: str) -> Optional[pygame.Surface]:
        """Get a zombie asset by type and variant."""
        zombie_data = self.entity.zombies.get(zombie_type)
        if zombie_data:
            return zombie_data.get(variant)
        return None
    
    def get_building_asset(self, building_type: str, variant: str) -> Optional[pygame.Surface]:
        """Get a building asset by type and variant."""
        building_data = self.entity.buildings.get(building_type)
        if building_data:
            return building_data.get(variant)
        return None
    
    def get_pet_asset(self, pet_type: str, variant: str) -> Optional[pygame.Surface]:
        """Get a pet asset by type and variant."""
        pet_data = self.entity.pets.get(pet_type)
        if pet_data:
            return pet_data.get(variant)
        return None
    
    def get_player_asset(self, variant: str) -> Optional[pygame.Surface]:
        """Get a player asset by variant."""
        return self.entity.player.get(variant)
    
    def get_ui_icon(self, icon_name: str) -> Optional[pygame.Surface]:
        """Get a UI icon by name."""
        return self.ui.icons.get(icon_name)
    
    def get_inventory_item(self, item_name: str) -> Optional[pygame.Surface]:
        """Get an inventory item by name."""
        return self.ui.inventory.get(item_name)


# Global asset instance
assets = Assets()
