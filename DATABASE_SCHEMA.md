# FACE LOGIN ELECTION SYSTEM - DATABASE SCHEMA DIAGRAM

```
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                              FACE LOGIN ELECTION SYSTEM - DATABASE SCHEMA                                      ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    DATABASE ARCHITECTURE                                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

                                          📊 SQLite Database
                                               │
                    ┌──────────────────────────┼──────────────────────────┐
                    │                          │                          │
                    ▼                          ▼                          ▼
            ┌─────────────────┐      ┌─────────────────┐        ┌─────────────────┐
            │ VOTER TABLES    │      │ ELECTION TABLES │        │ SECURITY TABLES │
            └─────────────────┘      └─────────────────┘        └─────────────────┘
                    │                          │                          │
        ┌───────────┼───────────┐             │              ┌───────────┼───────────┐
        ▼           ▼           ▼             ▼              ▼           ▼           ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│Student_     │ │LoginHistory │ │Candidate    │ │Vote         │ │ProctoringData│ │VotingSchedule│
│details      │ │             │ │             │ │             │ │             │ │             │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
        │               │               │               │               │               │
        ▼               ▼               ▼               ▼               ▼               ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│Result       │ │             │ │             │ │             │ │             │ │             │
│             │ │             │ │             │ │             │ │             │ │             │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    DETAILED TABLE SCHEMAS                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 1: Student_details (VOTER INFORMATION)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Name             │ TEXT      │ NOT NULL    │ Full name of the voter                                             │
│ DateOfBirth      │ TEXT      │             │ Date of birth (YYYY-MM-DD format)                                 │
│ Age              │ INTEGER   │             │ Calculated age (must be 18+)                                      │
│ Gender           │ TEXT      │             │ Male/Female/Others                                                 │
│ Email            │ TEXT      │             │ Email address for communication                                    │
│ Mobile           │ TEXT      │             │ Mobile number for SMS OTP                                         │
│ Username         │ TEXT      │ UNIQUE      │ Unique identifier for login                                       │
│ Password         │ TEXT      │ NOT NULL    │ Encrypted password                                                 │
│ Photo            │ TEXT      │             │ Path to profile photo                                             │
│ FaceEncoding     │ TEXT      │             │ JSON array of 128D face encoding                                  │
│ Latitude         │ TEXT      │             │ GPS latitude coordinates                                           │
│ Longitude        │ TEXT      │             │ GPS longitude coordinates                                          │
│ Location         │ TEXT      │             │ Reverse geocoded address                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 2: Candidate (ELECTION CANDIDATES)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Name             │ TEXT      │ NOT NULL    │ Candidate's full name                                              │
│ PartyName        │ TEXT      │             │ Political party name                                               │
│ Photo            │ TEXT      │             │ Path to candidate photo                                            │
│ Symbol           │ TEXT      │             │ Path to party symbol image                                         │
│ Age              │ INTEGER   │             │ Candidate's age                                                    │
│ Gender           │ TEXT      │             │ Male/Female/Others                                                 │
│ Email            │ TEXT      │             │ Contact email                                                      │
│ PhoneNumber      │ TEXT      │             │ Contact phone number                                               │
│ Description      │ TEXT      │             │ Candidate description/manifesto                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 3: Vote (VOTING RECORDS)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Name             │ TEXT      │ NOT NULL    │ Voter's name                                                       │
│ Username         │ TEXT      │ NOT NULL    │ Voter's username (FK to Student_details)                          │
│ Email            │ TEXT      │             │ Voter's email                                                      │
│ Candidate        │ TEXT      │ NOT NULL    │ Selected candidate name                                            │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 4: Result (ELECTION RESULTS)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Name             │ TEXT      │ NOT NULL    │ Candidate name                                                     │
│ Photo            │ TEXT      │             │ Candidate photo path                                               │
│ PartyName        │ TEXT      │             │ Party name                                                         │
│ Votes            │ INTEGER   │ DEFAULT 0   │ Total votes received                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 5: LoginHistory (AUTHENTICATION LOGS)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ id               │ INTEGER   │ PRIMARY KEY │ Auto-increment ID                                                  │
│ username         │ TEXT      │ NOT NULL    │ Logged in username                                                 │
│ login_time       │ TEXT      │ NOT NULL    │ ISO timestamp of login                                             │
│ latitude         │ TEXT      │             │ Login location latitude                                            │
│ longitude        │ TEXT      │             │ Login location longitude                                           │
│ location         │ TEXT      │             │ Reverse geocoded location                                          │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 6: ProctoringData (SECURITY MONITORING)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ id               │ INTEGER   │ PRIMARY KEY │ Auto-increment ID                                                  │
│ username         │ TEXT      │ NOT NULL    │ Monitored username                                                 │
│ session_start    │ TEXT      │             │ Session start timestamp                                            │
│ session_end      │ TEXT      │             │ Session end timestamp                                              │
│ duration         │ INTEGER   │             │ Session duration in seconds                                        │
│ violations       │ TEXT      │             │ JSON array of security violations                                  │
│ tab_switches     │ INTEGER   │ DEFAULT 0   │ Number of tab switches                                             │
│ recording_path   │ TEXT      │             │ Path to recorded video                                             │
│ total_violations │ INTEGER   │ DEFAULT 0   │ Total violation count                                              │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📋 TABLE 7: VotingSchedule (ELECTION TIMING)
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ COLUMN NAME      │ DATA TYPE │ CONSTRAINTS │ DESCRIPTION                                                        │
├─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ id               │ INTEGER   │ PRIMARY KEY │ Auto-increment ID                                                  │
│ start_date       │ TEXT      │ NOT NULL    │ Voting start date (YYYY-MM-DD)                                    │
│ end_date         │ TEXT      │ NOT NULL    │ Voting end date (YYYY-MM-DD)                                      │
│ start_time       │ TEXT      │ NOT NULL    │ Voting start time (HH:MM)                                         │
│ end_time         │ TEXT      │ NOT NULL    │ Voting end time (HH:MM)                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    RELATIONSHIPS & CONSTRAINTS                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

🔗 FOREIGN KEY RELATIONSHIPS:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Vote.Username          ──▶ Student_details.Username    (One voter can have one vote)                          │
│ Vote.Candidate         ──▶ Candidate.Name              (One candidate can receive multiple votes)             │
│ Result.Name            ──▶ Candidate.Name              (Results linked to candidates)                         │
│ LoginHistory.username  ──▶ Student_details.Username    (Login history for each voter)                        │
│ ProctoringData.username──▶ Student_details.Username    (Security monitoring per voter)                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

🔒 BUSINESS CONSTRAINTS:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ • One voter can cast only ONE vote (enforced by application logic)                                             │
│ • Age must be 18+ for voter registration                                                                       │
│ • Username must be unique across all voters                                                                    │
│ • Face encoding is required for biometric authentication                                                       │
│ • Voting only allowed within scheduled time period                                                             │
│ • Location tracking mandatory for security audit                                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    DATA FLOW & OPERATIONS                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

📊 CRUD OPERATIONS:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ CREATE Operations:                                                                                              │
│ • INSERT INTO Student_details (Registration)                                                                   │
│ • INSERT INTO Candidate (Admin adds candidates)                                                                │
│ • INSERT INTO Vote (Voting process)                                                                            │
│ • INSERT INTO LoginHistory (Every login)                                                                       │
│ • INSERT INTO ProctoringData (Security monitoring)                                                             │
│                                                                                                                 │
│ READ Operations:                                                                                                │
│ • SELECT FROM Student_details (Authentication)                                                                 │
│ • SELECT FROM Candidate (Display candidates)                                                                   │
│ • SELECT FROM Vote (Check if voted)                                                                            │
│ • SELECT FROM Result (Display results)                                                                         │
│                                                                                                                 │
│ UPDATE Operations:                                                                                              │
│ • UPDATE Result SET Votes = Votes + 1 (Vote counting)                                                          │
│ • UPDATE ProctoringData (Session end, violations)                                                              │
│                                                                                                                 │
│ DELETE Operations:                                                                                              │
│ • DELETE FROM Vote (Reset election)                                                                            │
│ • DELETE FROM Result (Reset results)                                                                           │
│ • DELETE FROM * (Complete data wipe - admin only)                                                              │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

🔄 DATA SYNCHRONIZATION:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ Database ←→ Blockchain Synchronization:                                                                        │
│ • Every vote recorded in both Database AND Blockchain                                                          │
│ • Blockchain provides immutable audit trail                                                                    │
│ • Database provides fast query performance                                                                     │
│ • Cross-validation ensures data integrity                                                                      │
│ • Real-time consistency checks during result generation                                                        │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    SECURITY & PRIVACY                                                          │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

🔐 DATA SECURITY:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ • Face encodings stored as encrypted JSON arrays                                                               │
│ • Passwords hashed (not stored in plain text)                                                                  │
│ • Location data encrypted for privacy                                                                          │
│ • Session data secured with Flask-Session                                                                      │
│ • Database file permissions restricted                                                                         │
│ • Audit logs for all database operations                                                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

🛡️ PRIVACY PROTECTION:
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ • Vote records do not reveal voter identity to candidates                                                      │
│ • Face encodings cannot be reverse-engineered to photos                                                        │
│ • Location data used only for security, not tracking                                                           │
│ • Proctoring videos stored securely, admin access only                                                         │
│ • Personal data minimization principles followed                                                                │
│ • GDPR-compliant data handling procedures                                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
                           FACE LOGIN ELECTION SYSTEM - DATABASE SCHEMA COMPLETE
═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
```