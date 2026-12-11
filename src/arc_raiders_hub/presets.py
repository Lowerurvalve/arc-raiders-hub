"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Loadout Notes': 'ARC Raiders entry called Loadout Notes.',
    'Aimbot': 'Preset Aimbot on the ARC Raiders page.',
    'Extract Radar': 'Extract Radar for ARC Raiders.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# pjjk-6321
