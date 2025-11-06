import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(20, 16))
ax.set_xlim(0, 20)
ax.set_ylim(0, 16)
ax.axis('off')

# Define colors
colors = {
    'user': '#4CAF50',
    'auth': '#2196F3', 
    'security': '#FF9800',
    'blockchain': '#9C27B0',
    'admin': '#F44336',
    'database': '#607D8B',
    'process': '#FFC107'
}

# Title
ax.text(10, 15.5, 'Face Login Election System - Complete Methodology', 
        fontsize=20, fontweight='bold', ha='center')

# Phase 1: User Registration
reg_box = FancyBboxPatch((0.5, 13), 4, 1.5, boxstyle="round,pad=0.1", 
                         facecolor=colors['user'], alpha=0.7, edgecolor='black')
ax.add_patch(reg_box)
ax.text(2.5, 13.75, 'PHASE 1: VOTER REGISTRATION', fontsize=12, fontweight='bold', ha='center')
ax.text(2.5, 13.3, '• Personal Details Input\n• Face Photo Capture\n• Location Tracking\n• Face Encoding Generation', 
        fontsize=9, ha='center', va='center')

# Phase 2: Authentication System
auth_box = FancyBboxPatch((5.5, 13), 4, 1.5, boxstyle="round,pad=0.1", 
                          facecolor=colors['auth'], alpha=0.7, edgecolor='black')
ax.add_patch(auth_box)
ax.text(7.5, 13.75, 'PHASE 2: MULTI-FACTOR AUTH', fontsize=12, fontweight='bold', ha='center')
ax.text(7.5, 13.3, '• Email/Mobile Login\n• OTP Verification\n• Face Recognition\n• Location Validation', 
        fontsize=9, ha='center', va='center')

# Phase 3: Security Layer
sec_box = FancyBboxPatch((10.5, 13), 4, 1.5, boxstyle="round,pad=0.1", 
                         facecolor=colors['security'], alpha=0.7, edgecolor='black')
ax.add_patch(sec_box)
ax.text(12.5, 13.75, 'PHASE 3: SECURITY MONITORING', fontsize=12, fontweight='bold', ha='center')
ax.text(12.5, 13.3, '• Multiple Face Detection\n• Emotion Analysis\n• Proctoring System\n• Violation Tracking', 
        fontsize=9, ha='center', va='center')

# Phase 4: Voting Process
vote_box = FancyBboxPatch((15.5, 13), 4, 1.5, boxstyle="round,pad=0.1", 
                          facecolor=colors['process'], alpha=0.7, edgecolor='black')
ax.add_patch(vote_box)
ax.text(17.5, 13.75, 'PHASE 4: SECURE VOTING', fontsize=12, fontweight='bold', ha='center')
ax.text(17.5, 13.3, '• Candidate Selection\n• Real-time Face Verification\n• Vote Encryption\n• Blockchain Recording', 
        fontsize=9, ha='center', va='center')

# Technical Components Section
ax.text(10, 11.5, 'TECHNICAL ARCHITECTURE', fontsize=16, fontweight='bold', ha='center')

# Database Layer
db_box = FancyBboxPatch((1, 9.5), 3.5, 1.5, boxstyle="round,pad=0.1", 
                        facecolor=colors['database'], alpha=0.7, edgecolor='black')
ax.add_patch(db_box)
ax.text(2.75, 10.25, 'DATABASE LAYER', fontsize=11, fontweight='bold', ha='center')
ax.text(2.75, 9.8, '• SQLite Database\n• Student_details\n• Candidate\n• Vote\n• Result\n• LoginHistory\n• ProctoringData', 
        fontsize=8, ha='center', va='center')

# Blockchain Layer
bc_box = FancyBboxPatch((5, 9.5), 3.5, 1.5, boxstyle="round,pad=0.1", 
                        facecolor=colors['blockchain'], alpha=0.7, edgecolor='black')
ax.add_patch(bc_box)
ax.text(6.75, 10.25, 'BLOCKCHAIN LAYER', fontsize=11, fontweight='bold', ha='center')
ax.text(6.75, 9.8, '• Custom Private Blockchain\n• SHA-256 Hashing\n• Proof of Work\n• Vote Transactions\n• Immutable Records\n• Chain Validation', 
        fontsize=8, ha='center', va='center')

# AI/ML Layer
ai_box = FancyBboxPatch((9, 9.5), 3.5, 1.5, boxstyle="round,pad=0.1", 
                        facecolor=colors['security'], alpha=0.7, edgecolor='black')
ax.add_patch(ai_box)
ax.text(10.75, 10.25, 'AI/ML LAYER', fontsize=11, fontweight='bold', ha='center')
ax.text(10.75, 9.8, '• dlib Face Recognition\n• OpenCV Fallback\n• Face Encoding (128D)\n• Emotion Detection\n• Multiple Face Detection\n• Similarity Matching', 
        fontsize=8, ha='center', va='center')

# Communication Layer
comm_box = FancyBboxPatch((13, 9.5), 3.5, 1.5, boxstyle="round,pad=0.1", 
                          facecolor=colors['process'], alpha=0.7, edgecolor='black')
ax.add_patch(comm_box)
ax.text(14.75, 10.25, 'COMMUNICATION LAYER', fontsize=11, fontweight='bold', ha='center')
ax.text(14.75, 9.8, '• Twilio SMS API\n• SMTP Email\n• OTP Generation\n• Location Services\n• Multi-language Support\n• Real-time Notifications', 
        fontsize=8, ha='center', va='center')

# Security Features
ax.text(10, 8.5, 'SECURITY FEATURES', fontsize=16, fontweight='bold', ha='center')

# Security boxes
sec_features = [
    ('Triple Authentication\n(OTP + Face + Location)', 2, 7),
    ('Blockchain Immutability\n(Tamper-proof Records)', 6, 7),
    ('Real-time Monitoring\n(Proctoring + Violations)', 10, 7),
    ('Privacy Protection\n(Ballot Secrecy)', 14, 7),
    ('Biometric Security\n(Face Recognition)', 18, 7)
]

for feature, x, y in sec_features:
    sec_feat_box = FancyBboxPatch((x-1, y-0.5), 2, 1, boxstyle="round,pad=0.1", 
                                  facecolor=colors['security'], alpha=0.6, edgecolor='black')
    ax.add_patch(sec_feat_box)
    ax.text(x, y, feature, fontsize=9, fontweight='bold', ha='center', va='center')

# Data Flow Section
ax.text(10, 5.5, 'DATA FLOW ARCHITECTURE', fontsize=16, fontweight='bold', ha='center')

# Flow boxes
flow_steps = [
    ('User\nRegistration', 2, 4.5, colors['user']),
    ('Face\nEncoding', 4.5, 4.5, colors['security']),
    ('Database\nStorage', 7, 4.5, colors['database']),
    ('Authentication\nProcess', 9.5, 4.5, colors['auth']),
    ('Security\nValidation', 12, 4.5, colors['security']),
    ('Vote\nCasting', 14.5, 4.5, colors['process']),
    ('Blockchain\nRecording', 17, 4.5, colors['blockchain'])
]

for step, x, y, color in flow_steps:
    flow_box = FancyBboxPatch((x-0.7, y-0.4), 1.4, 0.8, boxstyle="round,pad=0.1", 
                              facecolor=color, alpha=0.7, edgecolor='black')
    ax.add_patch(flow_box)
    ax.text(x, y, step, fontsize=9, fontweight='bold', ha='center', va='center')

# Add arrows between flow steps
for i in range(len(flow_steps)-1):
    x1 = flow_steps[i][1] + 0.7
    x2 = flow_steps[i+1][1] - 0.7
    y = flow_steps[i][2]
    arrow = patches.FancyArrowPatch((x1, y), (x2, y), 
                                   arrowstyle='->', mutation_scale=20, color='black')
    ax.add_patch(arrow)

# Technology Stack
ax.text(10, 3, 'TECHNOLOGY STACK', fontsize=16, fontweight='bold', ha='center')

tech_stack = [
    ('Frontend:\nHTML5, CSS3, JavaScript\nTailwind CSS, WebRTC', 3, 2),
    ('Backend:\nPython Flask\nSQLite Database\nRESTful APIs', 7, 2),
    ('AI/ML:\ndlib, OpenCV\nFace Recognition\nEmotion Detection', 11, 2),
    ('Security:\nCustom Blockchain\nSHA-256 Encryption\nMulti-factor Auth', 15, 2)
]

for tech, x, y in tech_stack:
    tech_box = FancyBboxPatch((x-1.5, y-0.6), 3, 1.2, boxstyle="round,pad=0.1", 
                              facecolor='lightgray', alpha=0.7, edgecolor='black')
    ax.add_patch(tech_box)
    ax.text(x, y, tech, fontsize=9, ha='center', va='center')

# Advantages over Bihar System
ax.text(10, 0.8, 'KEY ADVANTAGES OVER BIHAR E-VOTING SYSTEM', fontsize=14, fontweight='bold', ha='center')

advantages = [
    '✓ Biometric Face Recognition',
    '✓ Blockchain Immutability', 
    '✓ Multi-language Support',
    '✓ Real-time Proctoring',
    '✓ Emotion-based Security',
    '✓ Location Verification',
    '✓ Multi-factor Authentication',
    '✓ Advanced Admin Dashboard'
]

for i, adv in enumerate(advantages):
    x = 2.5 + (i % 4) * 4
    y = 0.3 if i < 4 else 0.1
    ax.text(x, y, adv, fontsize=10, fontweight='bold', ha='left', color='green')

plt.tight_layout()
plt.savefig('e:/Major_phase2_1/VotingSystem-main/methodology_diagram.png', 
            dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

print("Methodology diagram saved as 'methodology_diagram.png'")