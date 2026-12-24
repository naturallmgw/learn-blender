from svg import *
f = Fig(900, 330)
f.text(20, 28, 'Capstone 2: animate on the control rig, export the game rig', size=15, weight=700, mono=False)
def col(x, title, colr, lines, n):
    f.rect(x, 55, 250, 220, fill=colr, stroke=colr, r=10, op=.10)
    f.rect(x, 55, 250, 220, stroke=colr, r=10, sw=1.4)
    f.text(x + 14, 80, title, size=14, weight=700, fill=colr, mono=False)
    f.text(x + 14, 100, n, size=11, fill='mute', mono=False)
    for i, l in enumerate(lines):
        f.text(x + 14, 128 + i * 22, l, size=12)
col(20, 'Control rig (RIG-Hero)', 'g', ['torso, foot_ik.L, hand_ik.R...', 'MCH-, ORG- helpers', 'DEF- bones under helpers', '', 'you animate this'], '222 bones, from Rigify')
col(325, 'Game rig (Armature)', 'e', ['root', '  DEF-spine → DEF-spine.001...', '  DEF-thigh.L → DEF-shin.L...', '', 'Copy Transforms → bake keys'], '36 bones: root + 35 DEF')
col(630, 'In the engine', 'b', ['SK_Hero skeletal mesh', 'Idle (61 frames, loop)', 'Walk (25 frames, loop)', 'Jump (31 frames)', 'Humanoid / IK Retargeter'], 'what the FBX holds')
f.line(275, 165, 320, 165, stroke='mute', sw=2, arrow=True)
f.line(580, 165, 625, 165, stroke='mute', sw=2, arrow=True)
f.text(298, 155, 'bake', size=11, fill='mute', anchor='middle', mono=False)
f.text(603, 155, 'FBX', size=11, fill='mute', anchor='middle', mono=False)
f.text(450, 310, 'The mesh is weighted to DEF bone names, so it works with either rig unchanged', size=11, fill='mute', anchor='middle', mono=False)
f.save('l2-gamerig')
