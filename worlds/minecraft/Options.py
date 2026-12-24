import typing

from BaseClasses import PlandoOptions
from Options import (
    Choice,
    FreeText,
    NumericOption,
    OptionSet,
    Toggle,
    DefaultOnToggle,
    Range,
    OptionList,
    DeathLink,
    PlandoConnections,
    PerGameCommonOptions,
    Visibility,
)
from worlds.AutoWorld import World
from .Constants import region_info
from dataclasses import dataclass


class AdvancementGoal(Range):
    """Number of advancements required to finish the game."""

    display_name = "Advancement Goal"
    range_start = 0
    range_end = 138
    default = 40


class EggShardsRequired(Range):
    """Number of dragon egg shards to collect to finish the game."""

    display_name = "Egg Shards Required"
    range_start = 0
    range_end = 50
    default = 0


class EggShardsAvailable(Range):
    """Number of dragon egg shards available to collect."""

    display_name = "Egg Shards Available"
    range_start = 0
    range_end = 50
    default = 0


class BossGoal(OptionSet):
    """Bosses which must be defeated to finish the game.
    Note that defeating bosses won't count towards finishing the game until after meeting any other requirements.

    Valid Bosses: Ender Dragon, Wither, Elder Guardian, Warden"""

    display_name = "Required Bosses"
    default = ["Ender Dragon"]
    valid_keys = frozenset(["Ender Dragon", "Wither", "Elder Guardian", "Warden"])

    @property
    def dragon(self):
        return "Ender Dragon" in self.value

    @property
    def wither(self):
        return "Wither" in self.value

    @property
    def elder_guardian(self):
        return "Elder Guardian" in self.value

    @property
    def warden(self):
        return "Warden" in self.value


class ShuffleStructures(DefaultOnToggle):
    """Enables shuffling of villages, outposts, fortresses, bastions, and end cities."""

    display_name = "Shuffle Structures"


class StructureCompasses(DefaultOnToggle):
    """Adds structure compasses to the item pool, which point to the nearest indicated structure."""

    display_name = "Structure Compasses"


class BeeTraps(Range):
    """Replaces a percentage of junk items with bee traps, which spawn multiple angered bees around every player when
    received."""

    display_name = "Bee Trap Percentage"
    range_start = 0
    range_end = 100
    default = 0


class CombatLogic(Choice):
    """Modifies the minimum level of armor, weapons, and items logically required for exploring dangerous areas and fighting bosses."""

    display_name = "Combat Logic"
    option_prepared_gear = 0
    option_regular_gear = 1
    option_minimal_gear = 2
    default = 1


class WorldDifficulty(Choice):
    """Sets the Minecraft world difficulty on server start/restart."""
    display_name = "Difficulty"
    option_easy = 1
    option_normal = 2
    option_hard = 3
    default = 2


class HardAdvancements(Toggle):
    """Enables certain RNG-reliant or tedious advancements."""

    display_name = "Include Hard Advancements"


class UnreasonableAdvancements(Toggle):
    """Enables the extremely difficult advancements "How Did We Get Here?" and "Adventuring Time." """

    display_name = "Include Unreasonable Advancements"


class PostgameAdvancements(Toggle):
    """Enables advancements that require spawning and defeating the required bosses."""

    display_name = "Include Postgame Advancements"


class SendDefeatedMobs(Toggle):
    """Send killed mobs to other Minecraft worlds which have this option enabled."""

    display_name = "Send Defeated Mobs"


class ImmediateRespawn(DefaultOnToggle):
    """Choose whether to respawn immediately on death, or to be put into the game over screen."""

    display_name = "Immediate Respawn"

class OldCollect(Toggle):
    """If enabled, advancements will be given when !collect and !release are used, even if the player has not completed them.
     It is recommended to keep this disabled for a better play experience."""

    display_name = "Trigger Advancements on !collect and !release"


class IncludeMace(DefaultOnToggle):
    """Internal option that controls whether the player can be expected to use a Mace for Overkill."""

    visibility = Visibility.none


class StartingItems(OptionList):
    """Start with these items. Each entry should be of this format: {item: "item_name", amount: #}
    `item` can include components, and should be in an identical format to a `/give` command with
    `"` escaped for json reasons.

    `amount` is optional and will default to 1 if omitted.

    example:
    ```
    starting_items: [
        { "item": "minecraft:stick[minecraft:custom_name=\"{'text':'pointy stick'}\"]" },
        { "item": "minecraft:arrow[minecraft:rarity=epic]", amount: 64 }
    ]
    ```
    """

    display_name = "Starting Items"


class SetSeed(Toggle):
    """Use a specific world seed instead of a random one."""

    display_name = "Set Seed"


class WorldSeed(FreeText):
    """The world seed to use if Set Seed is on; no effect if Set Seed is off or if left blank."""

    display_name = "World Seed"


class MCPlandoConnections(PlandoConnections):
    entrances = set(connection[0] for connection in region_info["default_connections"])
    exits = set(connection[1] for connection in region_info["default_connections"])

    @classmethod
    def can_connect(cls, entrance, exit):
        if (
                exit in region_info["illegal_connections"]
                and entrance in region_info["illegal_connections"][exit]
        ):
            return False
        return True


@dataclass
class MinecraftOptions(PerGameCommonOptions):
    plando_connections: MCPlandoConnections
    advancement_goal: AdvancementGoal
    egg_shards_required: EggShardsRequired
    egg_shards_available: EggShardsAvailable
    required_bosses: BossGoal
    shuffle_structures: ShuffleStructures
    structure_compasses: StructureCompasses
    world_difficulty: WorldDifficulty
    combat_logic: CombatLogic

    include_hard_advancements: HardAdvancements
    include_unreasonable_advancements: UnreasonableAdvancements
    include_postgame_advancements: PostgameAdvancements
    bee_traps: BeeTraps
    send_defeated_mobs: SendDefeatedMobs
    immediate_respawn: ImmediateRespawn
    include_mace: IncludeMace
    old_collect: OldCollect
    death_link: DeathLink
    starting_items: StartingItems

    set_seed: SetSeed
    world_seed: WorldSeed
