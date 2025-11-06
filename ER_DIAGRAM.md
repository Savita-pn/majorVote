# FACE LOGIN ELECTION SYSTEM - ENTITY RELATIONSHIP DIAGRAM

```
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                              FACE LOGIN ELECTION SYSTEM - ER DIAGRAM                                           ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

                                    ┌─────────────────────────────────────┐
                                    │            VOTER                    │
                                    │  ┌─────────────────────────────────┐│
                                    │  │ 🔑 Username (PK)                ││
                                    │  │ • Name                          ││
                                    │  │ • DateOfBirth                   ││
                                    │  │ • Age                           ││
                                    │  │ • Gender                        ││
                                    │  │ • Email                         ││
                                    │  │ • Mobile                        ││
                                    │  │ • Password                      ││
                                    │  │ • Photo                         ││
                                    │  │ • FaceEncoding                  ││
                                    │  │ • Latitude                      ││
                                    │  │ • Longitude                     ││
                                    │  │ • Location                      ││
                                    │  └─────────────────────────────────┘│
                                    └─────────────────────────────────────┘
                                                    │
                                                    │ 1
                                                    │
                                                    │ CASTS
                                                    │
                                                    │ 1
                                                    ▼
                                    ┌─────────────────────────────────────┐
                                    │            VOTE                     │
                                    │  ┌─────────────────────────────────┐│
                                    │  │ • Name                          ││
                                    │  │ 🔗 Username (FK)                ││
                                    │  │ • Email                         ││
                                    │  │ 🔗 Candidate (FK)               ││
                                    │  └─────────────────────────────────┘│
                                    └─────────────────────────────────────┘
                                                    │
                                                    │ M
                                                    │
                                                    │ FOR
                                                    │
                                                    │ 1
                                                    ▼
                                    ┌─────────────────────────────────────┐
                                    │          CANDIDATE                  │
                                    │  ┌─────────────────────────────────┐│
                                    │  │ 🔑 Name (PK)                    ││
                                    │  │ • PartyName                     ││
                                    │  │ • Photo                         ││
                                    │  │ • Symbol                        ││
                                    │  │ • Age                           ││
                                    │  │ • Gender                        ││
                                    │  │ • Email                         ││
                                    │  │ • PhoneNumber                   ││
                                    │  │ • Description                   ││
                                    │  └─────────────────────────────────┘│
                                    └─────────────────────────────────────┘
                                                    │
                                                    │ 1
                                                    │
                                                    │ GENERATES
                                                    │
                                                    │ 1
                                                    ▼
                                    ┌─────────────────────────────────────┐
                                    │           RESULT                    │
                                    │  ┌─────────────────────────────────┐│
                                    │  │ 🔗 Name (FK)                    ││
                                    │  │ • Photo                         ││
                                    │  │ • PartyName                     ││
                                    │  │ • Votes                         ││
                                    │  └─────────────────────────────────┘│
                                    └─────────────────────────────────────┘

┌─────────────────────────────────────┐                    ┌─────────────────────────────────────┐
│         LOGIN_HISTORY               │                    │       PROCTORING_DATA               │
│  ┌─────────────────────────────────┐│                    │  ┌─────────────────────────────────┐│
│  │ 🔑 id (PK)                      ││                    │  │ 🔑 id (PK)                      ││
│  │ 🔗 username (FK)                ││                    │  │ 🔗 username (FK)                ││
│  │ • login_time                    ││                    │  │ • timestamp                     ││
│  │ • ip_address                    ││                    │  │ • activity_type                 ││
│  │ • user_agent                    ││                    │  │ • details                       ││
│  │ • status                        ││                    │  │ • risk_level                    ││
│  │ • face_match_score              ││                    │  └─────────────────────────────────┘│
│  │ • location                      ││                    └─────────────────────────────────────┘
│  └─────────────────────────────────┘│                                    │
└─────────────────────────────────────┘                                    │ M
                │                                                          │
                │ M                                                        │ MONITORS
                │                                                          │
                │ TRACKS                                                   │ 1
                │                                                          │
                │ 1                                                        ▼
                ▼                              ┌─────────────────────────────────────┐
┌─────────────────────────────────────┐        │       VOTING_SCHEDULE               │
│            VOTER                    │        │  ┌─────────────────────────────────┐│
│  (Same as above)                    │◄───────┤  │ 🔑 id (PK)                      ││
└─────────────────────────────────────┘        │  │ • election_name                 ││
                                               │  │ • start_date                    ││
                                               │  │ • end_date                      ││
                                               │  │ • status                        ││
                                               │  │ • description                   ││
                                               │  └─────────────────────────────────┘│
                                               └─────────────────────────────────────┘

╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                    RELATIONSHIP DETAILS                                                         ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ RELATIONSHIP NAME │ ENTITIES              │ CARDINALITY │ DESCRIPTION                                           │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ CASTS             │ VOTER → VOTE          │ 1:1         │ Each voter can cast exactly one vote                  │
│ FOR               │ VOTE → CANDIDATE      │ M:1         │ Multiple votes can be for one candidate               │
│ GENERATES         │ CANDIDATE → RESULT    │ 1:1         │ Each candidate generates one result record            │
│ TRACKS            │ VOTER → LOGIN_HISTORY │ 1:M         │ Each voter can have multiple login records            │
│ MONITORS          │ VOTER → PROCTORING    │ 1:M         │ Each voter can have multiple proctoring records       │
│ SCHEDULES         │ VOTING_SCHEDULE       │ Independent │ Manages election timing and status                    │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                    CONSTRAINTS & RULES                                                         ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

🔒 PRIMARY KEYS (PK):
   • VOTER: Username (Unique identifier)
   • CANDIDATE: Name (Unique candidate name)
   • LOGIN_HISTORY: id (Auto-increment)
   • PROCTORING_DATA: id (Auto-increment)
   • VOTING_SCHEDULE: id (Auto-increment)

🔗 FOREIGN KEYS (FK):
   • VOTE.Username → VOTER.Username
   • VOTE.Candidate → CANDIDATE.Name
   • LOGIN_HISTORY.username → VOTER.Username
   • PROCTORING_DATA.username → VOTER.Username

⚡ BUSINESS RULES:
   • One voter can cast only one vote (1:1 relationship)
   • Voter age must be 18 or above
   • Face encoding must be unique per voter
   • Vote records are immutable once cast
   • Results are calculated from vote aggregation
   • Login history tracks all authentication attempts
   • Proctoring data monitors suspicious activities

🛡️ SECURITY FEATURES:
   • Face encoding for biometric authentication
   • GPS coordinates for location verification
   • Login history for audit trails
   • Proctoring data for fraud detection
   • Password encryption
   • Session management

╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                    DATA FLOW DIAGRAM                                                           ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

    VOTER REGISTRATION → FACE ENCODING → AUTHENTICATION → VOTE CASTING → RESULT GENERATION
           │                    │              │              │                │
           ▼                    ▼              ▼              ▼                ▼
    [Student_details]    [FaceEncoding]  [LoginHistory]    [Vote]         [Result]
           │                    │              │              │                │
           └────────────────────┼──────────────┼──────────────┼────────────────┘
                               │              │              │
                               ▼              ▼              ▼
                        [Security Layer] [Audit Trail] [Blockchain]
                               │              │              │
                               └──────────────┼──────────────┘
                                             │
                                             ▼
                                    [ProctoringData]

Legend:
🔑 = Primary Key
🔗 = Foreign Key
• = Regular Attribute
│ = Relationship Line
▼ = Direction of Relationship
```