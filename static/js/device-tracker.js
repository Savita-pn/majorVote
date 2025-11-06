// Device Tracker for Proctoring System
class DeviceTracker {
    constructor() {
        this.deviceInfo = {};
        this.collectDeviceInfo();
    }

    async collectDeviceInfo() {
        try {
            // Basic device information
            const browserInfo = this.getBrowserInfo();
            this.deviceInfo = {
                platform: this.getDetailedPlatform(),
                userAgent: navigator.userAgent,
                language: navigator.language,
                cookieEnabled: navigator.cookieEnabled,
                onLine: navigator.onLine,
                browser: browserInfo,
                screen: {
                    width: screen.width,
                    height: screen.height,
                    colorDepth: screen.colorDepth,
                    pixelDepth: screen.pixelDepth,
                    resolution: `${screen.width}x${screen.height}`
                },
                viewport: {
                    width: window.innerWidth,
                    height: window.innerHeight
                },
                timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
                timestamp: new Date().toISOString(),
                os: this.getOperatingSystem()
            };

            // Try to get network interfaces (limited in browsers for security)
            await this.getNetworkInfo();
            
            // Get public IP address
            await this.getPublicIP();
            
            // Get hardware information where available
            await this.getHardwareInfo();
            
            console.log('Device Info Collected:', this.deviceInfo);
        } catch (error) {
            console.error('Error collecting device info:', error);
        }
    }

    getBrowserInfo() {
        const userAgent = navigator.userAgent;
        let browser = 'Unknown';
        let version = 'Unknown';
        let engine = '';

        if (userAgent.indexOf('Firefox') > -1) {
            browser = 'Firefox';
            version = userAgent.match(/Firefox\/([0-9.]+)/)?.[1] || 'Unknown';
            engine = 'Gecko';
        } else if (userAgent.indexOf('Chrome') > -1 && userAgent.indexOf('Edge') === -1) {
            browser = 'Chrome';
            version = userAgent.match(/Chrome\/([0-9.]+)/)?.[1] || 'Unknown';
            engine = 'Blink';
        } else if (userAgent.indexOf('Safari') > -1 && userAgent.indexOf('Chrome') === -1) {
            browser = 'Safari';
            version = userAgent.match(/Version\/([0-9.]+)/)?.[1] || 'Unknown';
            engine = 'WebKit';
        } else if (userAgent.indexOf('Edge') > -1) {
            browser = 'Edge';
            version = userAgent.match(/Edge\/([0-9.]+)/)?.[1] || 'Unknown';
            engine = 'EdgeHTML';
        } else if (userAgent.indexOf('Edg') > -1) {
            browser = 'Edge Chromium';
            version = userAgent.match(/Edg\/([0-9.]+)/)?.[1] || 'Unknown';
            engine = 'Blink';
        }

        return {
            name: browser,
            version: version,
            engine: engine,
            fullString: `${browser} ${version}`,
            userAgent: userAgent
        };
    }

    async getNetworkInfo() {
        try {
            // Try to get network connection info (limited support)
            if ('connection' in navigator) {
                this.deviceInfo.connection = {
                    effectiveType: navigator.connection.effectiveType,
                    downlink: navigator.connection.downlink,
                    rtt: navigator.connection.rtt
                };
            }

            // Try WebRTC for local IP (may be blocked by browser security)
            await this.getLocalIP();
            
            // Try to get MAC address through network interfaces (very limited)
            await this.getMACAddress();
        } catch (error) {
            console.log('Network info collection limited:', error.message);
        }
    }

    async getLocalIP() {
        return new Promise((resolve) => {
            try {
                const rtc = new RTCPeerConnection({
                    iceServers: [{ urls: 'stun:stun.l.google.com:19302' }]
                });

                rtc.createDataChannel('');
                rtc.createOffer().then(offer => rtc.setLocalDescription(offer));

                rtc.onicecandidate = (event) => {
                    if (event.candidate) {
                        const candidate = event.candidate.candidate;
                        const ipMatch = candidate.match(/([0-9]{1,3}(\.[0-9]{1,3}){3})/);
                        if (ipMatch) {
                            this.deviceInfo.localIP = ipMatch[1];
                            rtc.close();
                            resolve(ipMatch[1]);
                        }
                    }
                };

                setTimeout(() => {
                    rtc.close();
                    resolve('Not Available');
                }, 3000);
            } catch (error) {
                resolve('Not Available');
            }
        });
    }

    async getPublicIP() {
        try {
            // Try multiple IP services for reliability
            const ipServices = [
                'https://api.ipify.org?format=json',
                'https://ipapi.co/json/',
                'https://jsonip.com',
                'https://api.my-ip.io/ip.json'
            ];

            for (const service of ipServices) {
                try {
                    const response = await fetch(service, { 
                        method: 'GET',
                        timeout: 5000 
                    });
                    
                    if (response.ok) {
                        const data = await response.json();
                        
                        // Handle different response formats
                        let ip = null;
                        if (data.ip) ip = data.ip;
                        else if (data.query) ip = data.query;
                        else if (data.IPv4) ip = data.IPv4;
                        
                        if (ip && this.isValidIPv4(ip)) {
                            this.deviceInfo.publicIP = ip;
                            return ip;
                        }
                    }
                } catch (serviceError) {
                    console.log(`IP service ${service} failed:`, serviceError.message);
                    continue;
                }
            }
            
            // Fallback: try text-based service
            try {
                const response = await fetch('https://api.ipify.org?format=text');
                if (response.ok) {
                    const ip = await response.text();
                    if (this.isValidIPv4(ip.trim())) {
                        this.deviceInfo.publicIP = ip.trim();
                        return ip.trim();
                    }
                }
            } catch (fallbackError) {
                console.log('Fallback IP service failed:', fallbackError.message);
            }
            
            return 'Unable to fetch';
        } catch (error) {
            console.error('Error getting public IP:', error);
            return 'Error fetching IP';
        }
    }

    isValidIPv4(ip) {
        const ipv4Regex = /^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$/;
        return ipv4Regex.test(ip);
    }

    getDetailedPlatform() {
        const platform = navigator.platform;
        const userAgent = navigator.userAgent;
        
        if (platform.includes('Win')) {
            if (userAgent.includes('Windows NT 10.0')) return 'Windows 11/10';
            if (userAgent.includes('Windows NT 6.3')) return 'Windows 8.1';
            if (userAgent.includes('Windows NT 6.1')) return 'Windows 7';
            return 'Windows';
        }
        if (platform.includes('Mac')) return 'macOS';
        if (platform.includes('Linux')) return 'Linux';
        if (platform.includes('iPhone')) return 'iOS';
        if (platform.includes('Android')) return 'Android';
        return platform;
    }

    getOperatingSystem() {
        const userAgent = navigator.userAgent;
        
        if (userAgent.includes('Windows NT 10.0')) return { name: 'Windows', version: '11/10' };
        if (userAgent.includes('Windows NT 6.3')) return { name: 'Windows', version: '8.1' };
        if (userAgent.includes('Windows NT 6.1')) return { name: 'Windows', version: '7' };
        if (userAgent.includes('Mac OS X')) {
            const match = userAgent.match(/Mac OS X ([0-9_]+)/);
            const version = match ? match[1].replace(/_/g, '.') : 'Unknown';
            return { name: 'macOS', version: version };
        }
        if (userAgent.includes('Linux')) return { name: 'Linux', version: 'Unknown' };
        if (userAgent.includes('Android')) {
            const match = userAgent.match(/Android ([0-9.]+)/);
            return { name: 'Android', version: match ? match[1] : 'Unknown' };
        }
        if (userAgent.includes('iPhone')) {
            const match = userAgent.match(/OS ([0-9_]+)/);
            const version = match ? match[1].replace(/_/g, '.') : 'Unknown';
            return { name: 'iOS', version: version };
        }
        
        return { name: 'Unknown', version: 'Unknown' };
    }

    async getMACAddress() {
        try {
            // Try multiple methods to get network information
            const networkInfo = {};
            
            // Method 1: Try WebRTC for network interfaces (limited)
            try {
                const interfaces = await this.getNetworkInterfaces();
                if (interfaces.length > 0) {
                    networkInfo.interfaces = interfaces;
                }
            } catch (e) {
                console.log('WebRTC network detection failed:', e.message);
            }
            
            // Method 2: Try navigator.mediaDevices for device enumeration
            if (navigator.mediaDevices && navigator.mediaDevices.enumerateDevices) {
                const devices = await navigator.mediaDevices.enumerateDevices();
                this.deviceInfo.mediaDevices = devices.map(device => ({
                    kind: device.kind,
                    label: device.label || 'Unknown Device',
                    deviceId: device.deviceId ? 'Present' : 'Not Available'
                }));
            }

            // Method 3: Generate hardware-based identifier
            const hardwareId = await this.generateHardwareId();
            
            this.deviceInfo.networkInterfaces = networkInfo.interfaces || {
                status: 'Browser Security Restricted',
                hardwareId: hardwareId,
                note: 'MAC address access blocked by browser security policy'
            };

            // Generate device fingerprint
            this.deviceInfo.deviceFingerprint = await this.generateDeviceFingerprint();
            
        } catch (error) {
            console.log('Network info collection limited:', error.message);
            this.deviceInfo.networkInterfaces = { 
                error: 'Access Restricted',
                reason: 'Browser security policy prevents MAC address access'
            };
        }
    }

    async getNetworkInterfaces() {
        return new Promise((resolve) => {
            const interfaces = [];
            
            // This is a placeholder - browsers don't expose actual MAC addresses
            // In enterprise environments, this might be possible with special permissions
            
            resolve(interfaces);
        });
    }

    async generateHardwareId() {
        try {
            const components = [
                navigator.hardwareConcurrency || 'unknown',
                navigator.deviceMemory || 'unknown',
                screen.width + 'x' + screen.height,
                screen.colorDepth,
                navigator.platform,
                new Date().getTimezoneOffset()
            ];
            
            const hardwareString = components.join('|');
            
            // Simple hash
            let hash = 0;
            for (let i = 0; i < hardwareString.length; i++) {
                const char = hardwareString.charCodeAt(i);
                hash = ((hash << 5) - hash) + char;
                hash = hash & hash;
            }
            
            return 'HW-' + Math.abs(hash).toString(16).toUpperCase();
        } catch (error) {
            return 'HW-UNKNOWN';
        }
    }

    async generateDeviceFingerprint() {
        try {
            // Create a unique fingerprint based on available device characteristics
            const canvas = document.createElement('canvas');
            const ctx = canvas.getContext('2d');
            ctx.textBaseline = 'top';
            ctx.font = '14px Arial';
            ctx.fillText('Device fingerprint', 2, 2);
            
            const fingerprint = [
                navigator.userAgent,
                navigator.language,
                screen.width + 'x' + screen.height,
                new Date().getTimezoneOffset(),
                canvas.toDataURL(),
                navigator.hardwareConcurrency || 'unknown',
                navigator.deviceMemory || 'unknown'
            ].join('|');

            // Simple hash function
            let hash = 0;
            for (let i = 0; i < fingerprint.length; i++) {
                const char = fingerprint.charCodeAt(i);
                hash = ((hash << 5) - hash) + char;
                hash = hash & hash; // Convert to 32-bit integer
            }
            
            return Math.abs(hash).toString(16);
        } catch (error) {
            return 'fingerprint-error';
        }
    }

    async getHardwareInfo() {
        try {
            // Hardware concurrency (CPU cores)
            if ('hardwareConcurrency' in navigator) {
                this.deviceInfo.cpuCores = navigator.hardwareConcurrency;
            }

            // Device memory (RAM) - limited browser support
            if ('deviceMemory' in navigator) {
                this.deviceInfo.deviceMemory = navigator.deviceMemory + ' GB';
            }

            // Battery API (deprecated in many browsers)
            if ('getBattery' in navigator) {
                try {
                    const battery = await navigator.getBattery();
                    this.deviceInfo.battery = {
                        charging: battery.charging,
                        level: Math.round(battery.level * 100) + '%'
                    };
                } catch (e) {
                    this.deviceInfo.battery = 'Not Available';
                }
            }

            // Gamepad API for connected controllers
            if ('getGamepads' in navigator) {
                const gamepads = navigator.getGamepads();
                this.deviceInfo.gamepads = Array.from(gamepads).filter(gp => gp).map(gp => gp.id);
            }

        } catch (error) {
            console.log('Hardware info collection limited:', error.message);
        }
    }

    getScreenResolution() {
        return `${screen.width}x${screen.height}`;
    }

    getDeviceInfo() {
        return this.deviceInfo;
    }

    // Method to send device info to server
    async sendToServer(endpoint = '/upload-proctoring-data') {
        try {
            const formData = new FormData();
            formData.append('deviceInfo', JSON.stringify(this.deviceInfo));
            formData.append('screenResolution', this.getScreenResolution());
            
            // Add public IP if available
            if (this.deviceInfo.publicIP) {
                formData.append('publicIP', this.deviceInfo.publicIP);
            }
            
            // Add username if available
            if (window.currentUser && window.currentUser.username) {
                formData.append('username', window.currentUser.username);
            }

            const response = await fetch(endpoint, {
                method: 'POST',
                body: formData
            });

            const result = await response.json();
            console.log('Device info sent to server:', result);
            return result;
        } catch (error) {
            console.error('Error sending device info:', error);
            return { success: false, error: error.message };
        }
    }

    // Monitor for device changes
    startMonitoring() {
        // Monitor screen resolution changes
        window.addEventListener('resize', () => {
            this.deviceInfo.viewport = {
                width: window.innerWidth,
                height: window.innerHeight
            };
        });

        // Monitor online/offline status
        window.addEventListener('online', () => {
            this.deviceInfo.onLine = true;
            console.log('Device came online');
        });

        window.addEventListener('offline', () => {
            this.deviceInfo.onLine = false;
            console.log('Device went offline');
        });

        // Monitor visibility changes (tab switching)
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                console.log('Tab switched away or window minimized');
                this.logViolation('Tab switched away from voting page');
            } else {
                console.log('Tab became visible again');
            }
        });
    }

    logViolation(violation) {
        const violationData = {
            violation: violation,
            timestamp: new Date().toISOString(),
            deviceInfo: this.deviceInfo
        };
        
        // Send violation to server or store locally
        console.warn('Security Violation:', violationData);
        
        // You can extend this to send to your proctoring system
        if (window.proctoringSystem) {
            window.proctoringSystem.addViolation(violationData);
        }
    }
}

// Initialize device tracker when page loads
window.addEventListener('DOMContentLoaded', () => {
    window.deviceTracker = new DeviceTracker();
    window.deviceTracker.startMonitoring();
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = DeviceTracker;
}