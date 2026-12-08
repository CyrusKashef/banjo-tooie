from enum import StrEnum, IntEnum, auto, unique

@unique
class DialogEnums(StrEnum):
    TOP_DIALOG = auto()
    BOTTOM_DIALOG = auto()
    SPECIAL_ID = auto()
    PORTRAIT_ID = auto()
    DIALOG_LINE = auto()

@unique
class SpecialCharEnums(StrEnum):
    # Camera? Actions? Idk
    SPECIAL_0001_UNK = "\u0001"
    SPECIAL_0002_UNK = "\u0002"
    SPECIAL_0003_UNK = "\u0003"
    SPECIAL_0004_UNK = "\u0004"
    SPECIAL_0005_UNK = "\u0005"
    SPECIAL_0006_UNK = "\u0006"
    SPECIAL_0007_UNK = "\u0007"
    # Buttons
    SPECIAL_0080_BUTTON_R = "\u0080"
    SPECIAL_0081_BUTTON_Z = "\u0081"
    SPECIAL_0082_BUTTON_C_RIGHT = "\u0082"
    SPECIAL_0083_BUTTON_C_UP = "\u0083"
    SPECIAL_0084_BUTTON_C_DOWN = "\u0084"
    SPECIAL_0085_BUTTON_C_LEFT = "\u0085"
    SPECIAL_0086_BUTTON_B = "\u0086"
    SPECIAL_0087_BUTTON_A = "\u0087"

'''
For multi-select dialog,
* Anything 0x80 - 0x83 (maybe more) are text (just read)
    - Jamjars Warp Pads & Silos
    - SM Bottles
    - Tower of Tragedy Gruntilda
* Anything +0x8A are options (I've seen up to 0x9A)
    - For Tower of Tragedy,
        > 8A-8C are answers
        > 8D is the correct answer? Still unsure
        > 8E is some debugging thing? Maybe camera location?
Examples:
* 0x184A - SM Bottles Tutorials
'''
@unique
class MultiSelectEnums(IntEnum):
    # Question
    PORTRAIT_80_SPEAKER = 0x80
    PORTRAIT_81_SPEAKER = auto()
    PORTRAIT_82_SPEAKER = auto()
    PORTRAIT_83_SPEAKER = auto()
    # Options
    PORTRAIT_8A_OPTION_01 = 0x8A
    PORTRAIT_8B_OPTION_02 = auto()
    PORTRAIT_8C_OPTION_03 = auto()
    PORTRAIT_8D_OPTION_04 = auto()
    PORTRAIT_8E_OPTION_05 = auto()
    PORTRAIT_8F_OPTION_06 = auto()
    PORTRAIT_90_OPTION_07 = auto()
    PORTRAIT_91_OPTION_08 = auto()
    PORTRAIT_92_OPTION_09 = auto()
    PORTRAIT_93_OPTION_0A = auto()
    PORTRAIT_94_OPTION_0B = auto()
    PORTRAIT_95_OPTION_0C = auto()
    PORTRAIT_96_OPTION_0D = auto()
    PORTRAIT_97_OPTION_0E = auto()
    PORTRAIT_98_OPTION_0F = auto()
    PORTRAIT_99_OPTION_10 = auto()
    PORTRAIT_9A_OPTION_11 = auto()

@unique
class PortraitEnums(IntEnum):
    # Special
    SPECIAL_02_YES_OR_NO_PROMPT = 0x02
    SPECIAL_03_UNK = auto()
    SPECIAL_04_WAIT_BUTTON_PRESS = auto()
    SPECIAL_05_CLOSE_DIALOG = auto()

    SPECIAL_07_SWITCH_TO_TOP_OR_BOTTOM = 0x07
    SPECIAL_08_UNK = auto()
    SPECIAL_09_SWITCH_CAMERA = auto()

    SPECIAL_0B_UNK = 0x0B
    # Actual Portrait
    PORTRAIT_0D_SKIVVY_CLEAN = 0x0D # Grunty Industries Bunny
    PORTRAIT_0E_SKIVVY_DIRTY = auto() # Grunty Industries Bunny

    PORTRAIT_15_UNGA_BUNGA_CLOTHED = 0x15
    PORTRAIT_16_JIGGYWIGGY_FOR_SIGNS = auto()
    PORTRAIT_17_JIGGYWIGGY_DISCIPLE = auto()
    PORTRAIT_18_ZUBBA = auto()
    PORTRAIT_19_JIGGYWIGGY = auto()
    PORTRAIT_1A_HONEY_B = auto()

    PORTRAIT_1D_ANGEL_BOTTLES = 0x1D

    PORTRAIT_1F_POOL_PIG = 0x1F # Unsure which one, floaty boi or three arms...

    PORTRAIT_21_OOGLE_BOOGLE = 0x21 # Freezing & Hungry Cavemen
    PORTRAIT_22_CLINKER_SPEAKERS = auto() # Grunty Industry Speakers
    PORTRAIT_23_DINGPOT = auto()
    PORTRAIT_24_KING_JINGALING_ZOMBIE = auto()
    PORTRAIT_25_UNGA_BUNGA_ARMORED = auto()
    PORTRAIT_26_MILDRED = auto() # Female Ice Cube
    PORTRAIT_27_BIGGAFOOT = auto() # Large Foot Abominal Snowman
    PORTRAIT_28_GEORGE_ICE_CUBE = auto() # Male Ice Cube
    PORTRAIT_29_SABREMAN = auto() # Frozen Explorer
    PORTRAIT_2A_KLUNGO_FOR_BATTLES = auto()
    PORTRAIT_2B_DIPPY = 0x2B # Dehydrated Dinosaur
    PORTRAIT_2C_LOGGO = auto() # Toilet
    PORTRAIT_2D_KING_JINGALING_ALIVE = auto()
    PORTRAIT_2E_MRS_BOTTLES = auto()
    PORTRAIT_2F_SPECCY = auto() # Bottles child playing with plane
    PORTRAIT_30_GOGGLES = auto() # Bottles child; gives you Amaze-O-Gaze
    PORTRAIT_31_TARGITZAN = auto() # Target FPS Boss
    PORTRAIT_32_CHOMPASAURUS = auto() # Stomach Cramped Carnivore
    PORTRAIT_33_LORD_WOO_FAK_FAK = auto() # Angler Fish Boss
    PORTRAIT_34_WELDAR = auto() # Welder Boss

    PORTRAIT_36_ALIEN_CHILD_UNDER_ICE = 0x36

    PORTRAIT_3A_DEVIL_BOTTLES = 0x3A

    PORTRAIT_45_ALIEN_CHILD_THAT_DIED = 0x45
    PORTRAIT_46_ALIEN_BABY = auto()
    PORTRAIT_47_SCRAT = auto() # Sick Yellow Dinosaur
    PORTRAIT_48_SCRIT_SMALL = auto() # Blue Shrunken Dinosaur
    PORTRAIT_49_SCRIT_NORMAL_SIZE = auto() # Blue Unshrunken Dinosaur
    PORTRAIT_4A_HEGGY = auto() # Stop n Swap Chicken

    PORTRAIT_80_BANJO = 0x80
    PORTRAIT_81_KAZOOIE = auto()
    PORTRAIT_82_UNK = auto() # Demo Bottles?
    PORTRAIT_83_UNK = auto() # Demo Character?
    PORTRAIT_84_MUMBO_JUMBO_PLAYABLE = auto()

    PORTRAIT_96_GRUNTILDA_NOT_TOWER_OF_TRAGEDY = 0x96

    PORTRAIT_9C_SIGNPOSTS = 0x9C # Witchyworld Specific?

    PORTRAIT_9E_BOVINA = 0x9E # Farm Cow

    PORTRAIT_A4_OFFICER_UNOGOPAZ = 0xA4
    PORTRAIT_A5_CHIEF_BLOATAZIN = auto()
    PORTRAIT_A6_DILBERTA = auto() # Imprisoned Rat
    PORTRAIT_A7_STONIE_KICKBALL_CHIEF = auto()
    PORTRAIT_A8_STONIES_KICKBALL_TUTORIAL = auto()
    PORTRAIT_A9_STONIES_NPC = auto() # Stone NPCs
    PORTRAIT_AA_CANARY_MARY = auto()
    PORTRAIT_AB_CHEATO = auto()
    PORTRAIT_AC_GOBI = auto() # Camel
    PORTRAIT_AD_SCRUT = auto() # Baby Dinosaur In WitchyWorld Jail
    PORTRAIT_AE_MR_PATCH = auto()
    PORTRAIT_AF_MOGGY = auto() # Obnoxious Bear you need to beat up
    PORTRAIT_B0_SOGGY = auto() # Girl Bear That Wants Fries
    PORTRAIT_B1_GROGGY = auto() # Fat Bear That Wants Burger
    PORTRAIT_B2_MRS_BOGGY = auto()
    PORTRAIT_B3_BULLION_BILL = auto() # Prospector
    PORTRAIT_B4_HUMBA_WUMBA = auto()
    PORTRAIT_B5_SAUCER_OF_PERIL = auto()
    PORTRAIT_B6_CHUFFY = auto() # Also used for Train Signs
    PORTRAIT_B7_MADAME_GRUNTY = auto() # Witchyworld Tent

    PORTRAIT_BA_SSSLUMBER = 0xBA # Yes, those S's are part of the name
    PORTRAIT_BB_BOGGY = auto()

    PORTRAIT_C1_GRUNTILDA_TOWER_OF_TRAGEDY_REMARK = 0xC1

    PORTRAIT_C4_BIG_AL = 0xC4 # Sells Hamburgers
    PORTRAIT_C5_SALTY_JOE = auto() # Sells Fries
    PORTRAIT_C6_CONGA = auto() # Circus
    PORTRAIT_C7_PAWNO = auto() # JRL Owns Pawn Shop
    PORTRAIT_C8_TIPTUP = auto()
    PORTRAIT_C9_JOLLY_ROGER = auto()
    PORTRAIT_CA_MERRY_MAGGIE = auto() # Jolly Roger's Partner
    PORTRAIT_CB_TERRY = auto() # Pterydactyl
    PORTRAIT_CC_BARGASAURUS = auto() # Dino that teaches Dino Banjo how to roar

    # "Wrong Person"
    # * Talking to guard as Mumbo
    # * Talking to Prospector as Dynamite transformation
    # Swimming Piggies
    # Jinjos & Minjos
    # Multiplayer Mode
    PORTRAIT_D1_PLACEHOLDER = 0xD1

    PORTRAIT_D4_HAK = 0xD4 # Enemy Stonie In Kickball With Yellow Helmet; No dialog for Wak or Krop, the other enemies

    PORTRAIT_D6_ALPH = 0xD6 # Alien Parent
    PORTRAIT_D7_CHRIS_P_BACON = auto() # Photographer Pig
    PORTRAIT_D8_BLUBBER = auto() # Hippo
    PORTRAIT_D9_SCROTTY = auto() # Mother Dinosaur

    PORTRAIT_DB_ROYSTEN = 0xDB

    PORTRAIT_DD_SUPERSTASH = 0xDD # Cloud Cuckooland Safe
    PORTRAIT_DE_GUFFO = auto() # Empty Food Can Inside Trash Can
    PORTRAIT_DF_MR_FIT = auto() # Fitness Aardvark

    PORTRAIT_E2_CAPTAIN_BLACKEYE = 0xE2
    PORTRAIT_E3_JAMJARS = auto()

    PORTRAIT_E9_CHILLY_WILLY = 0xE9 # Ice Dragon
    PORTRAIT_EA_CHILLI_BILLI = auto() # Lava Dragon
    PORTRAIT_EB_MINGY_JONGO = auto() # Mumbo Impersonator
    PORTRAIT_EC_BANG = auto() # Dodge Em Dome Enemy. Don't know why Crash and Whallop don't have sprites. They all use one
    PORTRAIT_ED_MUMBO_JUMBO_OPENING_CUTSCENE = auto()
    PORTRAIT_EE_BANJO_OPENING_CUTSCENE = auto()
    PORTRAIT_EF_KAZOOIE_OPENING_CUTSCENE = auto()
    PORTRAIT_F0_BOTTLES_ALIVE = auto()
    PORTRAIT_F1_MINGELLA_WINKYBUNION = auto() # Gruntilda's thin sister
    PORTRAIT_F2_BLOBBELDA_WINKYBUNION = auto() # Gruntilda's bigger sister
    PORTRAIT_F3_KLUNGO_OPENING_CUTSCENE = auto()
    PORTRAIT_F4_GRUNTILDA_OPENING_CUTSCENE = auto()