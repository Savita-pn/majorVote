// Language translations
const translations = {
  en: {
    // Common
    'login': 'Login',
    'register': 'Register',
    'logout': 'Logout',
    'submit': 'Submit',
    'back': 'Back',
    'refresh': 'Refresh',
    'location': 'Location',
    'name': 'Name',
    'email': 'Email',
    'mobile': 'Mobile',
    'password': 'Password',
    'class': 'Class',
    'roll_number': 'Roll Number',
    'full_name': 'Full Name',
    'username': 'Username',
    'generate': 'Generate',
    'date_of_birth': 'Date of Birth',
    'age': 'Age',
    'gender': 'Gender',
    'select_gender': 'Select Gender',
    'male': 'Male',
    'female': 'Female',
    'others': 'Others',
    'candidate_name': 'Candidate Name',
    'party_name': 'Party Name',
    'phone_number': 'Phone Number',
    'description': 'Description',
    'profile_photo': 'Profile Photo',
    'party_symbol': 'Party Symbol',
    'otp_code': 'OTP Code',
    'email_mobile': 'Email/Mobile',
    
    // Login/Registration
    'voter_login': 'Voter Login',
    'voter_registration': 'Voter Registration',
    'student_login': 'Student Login',
    'student_registration': 'Student Registration',
    'face_login': 'Face Login',
    'verify_otp': 'Verify OTP',
    'enter_otp': 'Enter OTP',
    'lets_vote': "Let's Vote",
    'already_voted': 'Already Voted',
    'voting_closed': 'Voting Closed',
    'create_profile': 'Create Profile',
    'take_photo': 'Take Photo',
    'dont_have_account': "Don't have an account? Create New Profile",
    'profile_created': 'Profile Created Successfully!',
    'go_to_login': 'Go to Login',
    'click_button_location': 'Click button to get location',
    
    // Voter Details
    'authentication_successful': 'Authentication Successful!',
    'welcome_voting_system': 'Welcome to the voting system',
    'voting_schedule': 'Voting Schedule',
    'otp_verified': 'OTP Verified',
    'face_verified': 'Face Verified',
    'view_results': 'View Results',
    'wait_for_results': 'Wait for Results',
    
    // Results
    'election_results': 'Election Results',
    'winner': 'Winner',
    'votes': 'votes',
    'time_remaining': 'Time Remaining',
    'voting_ended': 'Voting Ended!',
    
    // Dashboard
    'election_system': 'Face Login Election System',
    'secure_voting': 'Secure Digital Voting Platform',
    'secure_auth': 'Secure Authentication',
    'otp_face_verify': 'OTP + Face Verification',
    'location_tracking': 'Location Tracking',
    'geo_verification': 'Geo-location Verification',
    'scheduled_voting': 'Scheduled Voting',
    'time_controlled': 'Time-controlled Elections',
    'admin_login': 'Admin Login',
    'register_now': 'Register Now',
    'powered_by': 'Powered by Advanced Face Recognition & Blockchain Technology',
    'voter_photo': 'Voter Photo',
    'digital_voter_ecard': 'Digital Voter E-Card',
    'download_official_card': 'Download your official voter identification card',
    'download_ecard': 'Download E-Card',
    'voter_id': 'Voter ID',
    'voting_schedule': 'Voting Schedule',
    'election_timeline': 'Election timeline',
    'period': 'Period',
    'time': 'Time',
    'verification_status': 'Verification Status',
    'authentication_complete': 'Authentication complete',
    'quick_actions': 'Quick Actions',
    'system_controls': 'System controls',
    'view_map': 'View Map',
    'vote_submitted_successfully': 'Vote Submitted Successfully!',
    'view_election_results': 'View Election Results',
    'results_available_after_voting': 'Results Available After Voting Ends',
    'voting_currently_closed': 'Voting Currently Closed',
    'ready_to_vote': 'Ready to Vote!',
    'cast_your_vote': 'Cast your vote for the candidate of your choice',
    'lets_vote_now': "Let's Vote Now",
    'complete_otp_first': 'Complete OTP verification first, then verify your face',
    'email_login': 'Email Login',
    'mobile_login': 'Mobile Login',
    'state_election_commission': 'State Election Commission, Karnataka',
    'election_results': 'Election Results',
    'view_live_results': 'View live voting results',
    'view_results': 'View Results',
    'admin_username': 'Admin Username',
    'admin_password': 'Admin Password',
    'multiple_faces_detected': 'Multiple Faces Detected!',
    'one_person_only': 'Only one person should be present during voting. Please ensure you are alone and try again.',
    'understood': 'Understood',
    'vote_recorded': 'Your vote has been recorded. A confirmation email has been sent to your registered email address.',
    'continue': 'Continue',
    'invalid_credentials': 'Invalid credentials.'
  },
  
  kn: {
    // Common
    'login': 'ಲಾಗಿನ್',
    'register': 'ನೋಂದಣಿ',
    'logout': 'ಲಾಗ್ ಔಟ್',
    'submit': 'ಸಲ್ಲಿಸಿ',
    'back': 'ಹಿಂದೆ',
    'refresh': 'ರಿಫ್ರೆಶ್',
    'location': 'ಸ್ಥಳ',
    'name': 'ಹೆಸರು',
    'email': 'ಇಮೇಲ್',
    'mobile': 'ಮೊಬೈಲ್',
    'password': 'ಪಾಸ್ವರ್ಡ್',
    'class': 'ವರ್ಗ',
    'roll_number': 'ರೋಲ್ ಸಂಖ್ಯೆ',
    'full_name': 'ಪೂರ್ಣ ಹೆಸರು',
    'username': 'ಬೇರೆರ ಹೆಸರು',
    'generate': 'ಉತ್ಪನ್ನ ಮಾಡಿ',
    'date_of_birth': 'ಜನ್ಮ ದಿನಾಂಕ',
    'age': 'ವಯಸ್ಸು',
    'gender': 'ಲಿಂಗ',
    'select_gender': 'ಲಿಂಗ ಆಯ್ಕೆ ಮಾಡಿ',
    'male': 'ಪುರುಷ',
    'female': 'ಮಹಿಳೆ',
    'others': 'ಇತರೆ',
    'candidate_name': 'ಅಭ್ಯರ್ಥಿ ಹೆಸರು',
    'party_name': 'ಪಕ್ಷದ ಹೆಸರು',
    'phone_number': 'ಫೋನ್ ಸಂಖ್ಯೆ',
    'description': 'ವಿವರಣೆ',
    'profile_photo': 'ಪ್ರೊಫೈಲ್ ಫೋಟೋ',
    'party_symbol': 'ಪಕ್ಷದ ಚಿಹ್ನೆ',
    'otp_code': 'OTP ಕೋಡ್',
    'email_mobile': 'ಇಮೇಲ್/ಮೊಬೈಲ್',
    
    // Login/Registration
    'voter_login': 'ಮತದಾರ ಲಾಗಿನ್',
    'voter_registration': 'ಮತದಾರ ನೋಂದಣಿ',
    'student_login': 'ವಿದ್ಯಾರ್ಥಿ ಲಾಗಿನ್',
    'student_registration': 'ವಿದ್ಯಾರ್ಥಿ ನೋಂದಣಿ',
    'face_login': 'ಮುಖ ಲಾಗಿನ್',
    'verify_otp': 'OTP ಪರಿಶೀಲಿಸಿ',
    'enter_otp': 'OTP ನಮೂದಿಸಿ',
    'lets_vote': 'ಮತ ಚಲಾಯಿಸೋಣ',
    'already_voted': 'ಈಗಾಗಲೇ ಮತ ಚಲಾಯಿಸಲಾಗಿದೆ',
    'voting_closed': 'ಮತದಾನ ಮುಚ್ಚಲಾಗಿದೆ',
    'create_profile': 'ಪ್ರೊಫೈಲ್ ರಚಿಸಿ',
    'take_photo': 'ಫೋಟೋ ತೆಗೆಯಿರಿ',
    'dont_have_account': 'ಖಾತೆ ಇಲ್ಲವಾ? ಹೊಸ ಪ್ರೊಫೈಲ್ ರಚಿಸಿ',
    'profile_created': 'ಪ್ರೊಫೈಲ್ ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಲಾಗಿದೆ!',
    'go_to_login': 'ಲಾಗಿನ್ ಗೆ ಹೋಗಿ',
    'click_button_location': 'ಸ್ಥಳ ಪಡೆಯಲು ಬಟನ್ ಕ್ಲಿಕ್ ಮಾಡಿ',
    
    // Voter Details
    'authentication_successful': 'ದೃಢೀಕರಣ ಯಶಸ್ವಿಯಾಗಿದೆ!',
    'welcome_voting_system': 'ಮತದಾನ ವ್ಯವಸ್ಥೆಗೆ ಸ್ವಾಗತ',
    'voting_schedule': 'ಮತದಾನ ವೇಳಾಪಟ್ಟಿ',
    'otp_verified': 'OTP ಪರಿಶೀಲಿಸಲಾಗಿದೆ',
    'face_verified': 'ಮುಖ ಪರಿಶೀಲಿಸಲಾಗಿದೆ',
    'view_results': 'ಫಲಿತಾಂಶಗಳನ್ನು ವೀಕ್ಷಿಸಿ',
    'wait_for_results': 'ಫಲಿತಾಂಶಗಳಿಗಾಗಿ ಕಾಯಿರಿ',
    
    // Results
    'election_results': 'ಚುನಾವಣಾ ಫಲಿತಾಂಶಗಳು',
    'winner': 'ವಿಜೇತ',
    'votes': 'ಮತಗಳು',
    'time_remaining': 'ಉಳಿದ ಸಮಯ',
    'voting_ended': 'ಮತದಾನ ಮುಗಿದಿದೆ!',
    
    // Dashboard
    'election_system': 'ಮುಖ ಲಾಗಿನ್ ಚುನಾವಣಾ ವ್ಯವಸ್ಥೆ',
    'secure_voting': 'ಸುರಕ್ಷಿತ ಡಿಜಿಟಲ್ ಮತದಾನ ವೇದಿಕೆ',
    'secure_auth': 'ಸುರಕ್ಷಿತ ದೃಢೀಕರಣ',
    'otp_face_verify': 'OTP + ಮುಖ ಪರಿಶೀಲನೆ',
    'location_tracking': 'ಸ್ಥಳ ಟ್ರ್ಯಾಕಿಂಗ್',
    'geo_verification': 'ಭೌಗೋಳಿಕ ಸ್ಥಳ ಪರಿಶೀಲನೆ',
    'scheduled_voting': 'ನಿಗದಿತ ಮತದಾನ',
    'time_controlled': 'ಸಮಯ-ನಿಯಂತ್ರಿತ ಚುನಾವಣೆಗಳು',
    'admin_login': 'ನಿರ್ವಾಹಕ ಲಾಗಿನ್',
    'register_now': 'ಈಗ ನೋಂದಣಿ ಮಾಡಿ',
    'powered_by': 'ಸುಧಾರಿತ ಮುಖ ಗುರುತಿಸುವಿಕೆ ಮತ್ತು ಬ್ಲಾಕ್ಚೈನ್ ತಂತ್ರಜ್ಞಾನದಿಂದ ಚಾಲಿತ',
    'voter_photo': 'ಮತದಾರ ಫೋಟೋ',
    'digital_voter_ecard': 'ಡಿಜಿಟಲ್ ಮತದಾರ ಇ-ಕಾರ್ಡ್',
    'download_official_card': 'ನಿಮ್ಮ ಅಧಿಕೃತ ಮತದಾರ ಓಳಖ ಕಾರ್ಡ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ',
    'download_ecard': 'ಇ-ಕಾರ್ಡ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ',
    'voter_id': 'ಮತದಾರ ಓಳಖ',
    'voting_schedule': 'ಮತದಾನ ವೇಳಾಪಟ್ಟಿ',
    'election_timeline': 'ಚುನಾವಣಾ ಸಮಯಸೀಮೆ',
    'period': 'ಅವಧಿ',
    'time': 'ಸಮಯ',
    'verification_status': 'ಪರಿಶೀಲನಾ ಸ್ಥಿತಿ',
    'authentication_complete': 'ದೃಢೀಕರಣ ಪೂರ್ಣಗೋಂಡಿದೆ',
    'quick_actions': 'ತ್ವರಿತ ಕ್ರಿಯೆಗಳು',
    'system_controls': 'ಸಿಸ್ಟಂ ನಿಯಂತ್ರಣಗಳು',
    'view_map': 'ನಕ್ಷೆ ನೋಡಿ',
    'vote_submitted_successfully': 'ಮತ ಯಶಸ್ವಿಯಾಗಿ ಸಲ್ಲಿಸಲಾಗಿದೆ!',
    'view_election_results': 'ಚುನಾವಣಾ ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ',
    'results_available_after_voting': 'ಮತದಾನ ಮುಗಿದ ಬೆನ್ನ ಫಲಿತಾಂಶಗಳು ಲಭ್ಯ',
    'voting_currently_closed': 'ಮತದಾನ ಈಗ ಮುಚ್ಚಲಾಗಿದೆ',
    'ready_to_vote': 'ಮತ ಚಲಾಯಿಸಲು ಸಿದ್ಧ!',
    'cast_your_vote': 'ನಿಮ್ಮ ಆಯ್ಕೆಯ ಅಭ್ಯರ್ಥಿಗೆ ನಿಮ್ಮ ಮತವನ್ನು ಚಲಾಯಿಸಿ',
    'lets_vote_now': 'ಈಗ ಮತ ಚಲಾಯಿಸೋಣ',
    'complete_otp_first': 'ಮುಂದೆ OTP ಪರಿಶೀಲನೆಯನ್ನು ಪೂರ್ಣಗೋಂಡಿಸಿ, ಅನಂತರ ನಿಮ್ಮ ಮುಖವನ್ನು ಪರಿಶೀಲಿಸಿ',
    'email_login': 'ಇಮೇಲ್ ಲಾಗಿನ್',
    'mobile_login': 'ಮೊಬೈಲ್ ಲಾಗಿನ್',
    'state_election_commission': 'ರಾಜ್ಯ ನಿರ್ವಾಚನಾ ಆಯೋಗ, ಕರ್ನಾಟಕ',
    'election_results': 'ಚುನಾವಣಾ ಫಲಿತಾಂಶಗಳು',
    'view_live_results': 'ಲೈವ್ ಮತದಾನ ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ',
    'view_results': 'ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ',
    'admin_username': 'ನಿರ್ವಾಹಕ ಬೇರೆರ ಹೆಸರು',
    'admin_password': 'ನಿರ್ವಾಹಕ ಪಾಸ್ವರ್ಡ್',
    'multiple_faces_detected': 'ಅನೇಕ ಮುಖಗಳು ಕಂಡುಬಂದಿವೆ!',
    'one_person_only': 'ಮತದಾನದ ಸಮಯದಲ್ಲಿ ಒಬ್ಬ ವ್ಯಕ್ತಿ ಮಾತ್ರ ಇರಬೇಕು. ದಯವಿಟ್ಟು ನೀವು ಒಂಟಿಗೆ ಇದ್ದೀರಿ ಎಂದು ಖಾತ್ರಿಪಡಿಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',
    'understood': 'ಅರ್ಥವಾಯಿತು',
    'vote_recorded': 'ನಿಮ್ಮ ಮತವನ್ನು ನೋಂದಾಯಿಸಲಾಗಿದೆ. ನಿಮ್ಮ ನೋಂದಾಯಿಸಿದ ಇಮೇಲ್ ವಿಲಾಸಕ್ಕೆ ನಿರ್ಧಾರಣಾ ಇಮೇಲ್ ಕಳುಹಿಸಲಾಗಿದೆ.',
    'continue': 'ಮುಂದುವರಿಸಿ',
    'invalid_credentials': 'ಅಮಾನ್ಯ ಪ್ರಮಾಣ ಪತ್ರಗಳು.'
  },
  
  hi: {
    // Common
    'login': 'लॉगिन',
    'register': 'पंजीकरण',
    'logout': 'लॉग आउट',
    'submit': 'जमा करें',
    'back': 'वापस',
    'refresh': 'रीफ्रेश',
    'location': 'स्थान',
    'name': 'नाम',
    'email': 'ईमेल',
    'mobile': 'मोबाइल',
    'password': 'पासवर्ड',
    'class': 'कक्षा',
    'roll_number': 'रोल नंबर',
    'full_name': 'पूरा नाम',
    'username': 'यूजरनेम',
    'generate': 'जेनरेट करें',
    'date_of_birth': 'जन्म तिथि',
    'age': 'उम्र',
    'gender': 'लिंग',
    'select_gender': 'लिंग चुनें',
    'male': 'पुरुष',
    'female': 'महिला',
    'others': 'अन्य',
    'candidate_name': 'उम्मीदवार का नाम',
    'party_name': 'पार्टी का नाम',
    'phone_number': 'फोन नंबर',
    'description': 'विवरण',
    'profile_photo': 'प्रोफाइल फोटो',
    'party_symbol': 'पार्टी का चिह्न',
    'otp_code': 'OTP कोड',
    'email_mobile': 'ईमेल/मोबाइल',
    
    // Login/Registration
    'voter_login': 'मतदाता लॉगिन',
    'voter_registration': 'मतदाता पंजीकरण',
    'student_login': 'छात्र लॉगिन',
    'student_registration': 'छात्र पंजीकरण',
    'face_login': 'फेस लॉगिन',
    'verify_otp': 'OTP सत्यापित करें',
    'enter_otp': 'OTP दर्ज करें',
    'lets_vote': 'वोट करें',
    'already_voted': 'पहले से वोट किया',
    'voting_closed': 'मतदान बंद',
    'create_profile': 'प्रोफाइल बनाएं',
    'take_photo': 'फोटो लें',
    'dont_have_account': 'खाता नहीं है? नया प्रोफाइल बनाएं',
    'profile_created': 'प्रोफाइल सफलतापूर्वक बनाया गया!',
    'go_to_login': 'लॉगिन पर जाएं',
    'click_button_location': 'स्थान पाने के लिए बटन दबाएं',
    
    // Voter Details
    'authentication_successful': 'प्रमाणीकरण सफल!',
    'welcome_voting_system': 'मतदान प्रणाली में आपका स्वागत है',
    'voting_schedule': 'मतदान कार्यक्रम',
    'otp_verified': 'OTP सत्यापित',
    'face_verified': 'चेहरा सत्यापित',
    'view_results': 'परिणाम देखें',
    'wait_for_results': 'परिणाम की प्रतीक्षा करें',
    
    // Results
    'election_results': 'चुनाव परिणाम',
    'winner': 'विजेता',
    'votes': 'वोट',
    'time_remaining': 'शेष समय',
    'voting_ended': 'मतदान समाप्त!',
    
    // Dashboard
    'election_system': 'फेस लॉगिन चुनाव प्रणाली',
    'secure_voting': 'सुरक्षित डिजिटल मतदान प्लेटफॉर्म',
    'secure_auth': 'सुरक्षित प्रमाणीकरण',
    'otp_face_verify': 'OTP + चेहरा सत्यापन',
    'location_tracking': 'स्थान ट्रैकिंग',
    'geo_verification': 'भू-स्थान सत्यापन',
    'scheduled_voting': 'निर्धारित मतदान',
    'time_controlled': 'समय-नियंत्रित चुनाव',
    'admin_login': 'एडमिन लॉगिन',
    'register_now': 'अभी पंजीकरण करें',
    'powered_by': 'उन्नत चेहरा पहचान और ब्लॉकचेन प्रौद्योगिकी द्वारा संचालित',
    'voter_photo': 'मतदाता फोटो',
    'digital_voter_ecard': 'डिजिटल मतदाता ई-कार्ड',
    'download_official_card': 'अपना आधिकारिक मतदाता पहचान पत्र डाउनलोड करें',
    'download_ecard': 'ई-कार्ड डाउनलोड करें',
    'voter_id': 'मतदाता पहचान',
    'voting_schedule': 'मतदान कार्यक्रम',
    'election_timeline': 'चुनाव समयसीमा',
    'period': 'अवधि',
    'time': 'समय',
    'verification_status': 'सत्यापन स्थिति',
    'authentication_complete': 'प्रमाणीकरण पूर्ण',
    'quick_actions': 'त्वरित कार्य',
    'system_controls': 'सिस्टम नियंत्रण',
    'view_map': 'मानचित्र देखें',
    'vote_submitted_successfully': 'वोट सफलतापूर्वक जमा किया गया!',
    'view_election_results': 'चुनाव परिणाम देखें',
    'results_available_after_voting': 'मतदान समाप्ति के बाद परिणाम उपलब्ध',
    'voting_currently_closed': 'मतदान वर्तमान में बंद',
    'ready_to_vote': 'वोट करने के लिए तैयार!',
    'cast_your_vote': 'अपनी पसंद के उम्मीदवार को अपना वोट दें',
    'lets_vote_now': 'अभी वोट करें',
    'complete_otp_first': 'पहले OTP सत्यापन पूरा करें, फिर अपने चेहरे की पुष्टि करें',
    'email_login': 'ईमेल लॉगिन',
    'mobile_login': 'मोबाइल लॉगिन',
    'state_election_commission': 'राज्य चुनाव आयोग, कर्नाटक',
    'election_results': 'चुनाव परिणाम',
    'view_live_results': 'लाइव मतदान परिणाम देखें',
    'view_results': 'परिणाम देखें',
    'admin_username': 'एडमिन यूजरनेम',
    'admin_password': 'एडमिन पासवर्ड',
    'multiple_faces_detected': 'कई चेहरे मिले!',
    'one_person_only': 'मतदान के दौरान केवल एक व्यक्ति होना चाहिए। कृपया सुनिश्चित करें कि आप अकेले हैं और फिर से कोशिश करें।',
    'understood': 'समझ गया',
    'vote_recorded': 'आपका वोट दर्ज किया गया है। आपके पंजीकृत ईमेल पते पर एक पुष्टिकरण ईमेल भेजा गया है।',
    'continue': 'जारी रखें',
    'invalid_credentials': 'अमान्य प्रमाण पत्र।'
  }
};

// Current language
let currentLang = localStorage.getItem('language') || 'en';

// Translation function
function t(key) {
  return translations[currentLang][key] || translations['en'][key] || key;
}

// Change language
function changeLanguage(lang) {
  currentLang = lang;
  localStorage.setItem('language', lang);
  updatePageText();
}

// Update all text on page
function updatePageText() {
  document.querySelectorAll('[data-translate]').forEach(element => {
    const key = element.getAttribute('data-translate');
    if (element.tagName === 'INPUT' && (element.type === 'text' || element.type === 'email' || element.type === 'password' || element.type === 'tel')) {
      element.placeholder = t(key);
    } else if (element.tagName === 'OPTION') {
      element.textContent = t(key);
    } else {
      element.textContent = t(key);
    }
  });
  
  // Force update for any missed elements
  setTimeout(() => {
    document.querySelectorAll('[data-translate]').forEach(element => {
      const key = element.getAttribute('data-translate');
      if (element.tagName === 'INPUT' && (element.type === 'text' || element.type === 'email' || element.type === 'password' || element.type === 'tel')) {
        element.placeholder = t(key);
      } else if (element.tagName === 'OPTION') {
        element.textContent = t(key);
      } else {
        element.textContent = t(key);
      }
    });
  }, 100);
}

// Initialize language on page load
document.addEventListener('DOMContentLoaded', function() {
  // Set the language selector to current language
  const langSelector = document.querySelector('select[onchange="changeLanguage(this.value)"]');
  if (langSelector) {
    langSelector.value = currentLang;
  }
  updatePageText();
});