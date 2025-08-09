class VoiceAssistant {
    constructor() {
        this.ws = null;
        this.isListening = false;
        this.isProcessing = false;
        this.reconnectAttempts = 0;
        this.maxReconnectAttempts = 5;
        this.initializeElements();
        this.connectWebSocket();
        this.setupEventListeners();
    }

    initializeElements() {
        this.voiceBtn = document.getElementById('voiceBtn');
        this.stopBtn = document.getElementById('stopBtn');
        this.textInput = document.getElementById('textInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.responseText = document.getElementById('responseText');
        this.pulseRing = document.getElementById('pulseRing');
        this.voiceToggle = document.getElementById('voiceToggle');
        this.statusIndicator = document.getElementById('statusIndicator');
        this.avatar = document.getElementById('avatar');
        this.avatarGlow = document.getElementById('avatarGlow');
    }

    connectWebSocket() {
        const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
        const wsUrl = `${protocol}//${window.location.host}/ws`;
        
        this.ws = new WebSocket(wsUrl);
        
        this.ws.onopen = () => {
            console.log('✅ Connected to voice assistant');
            this.updateStatus('Connected', 'connected');
            this.updateResponse('🎉 Connected! Ready to assist you.');
            this.reconnectAttempts = 0;
        };
        
        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.handleResponse(data);
        };
        
        this.ws.onclose = () => {
            console.log('❌ Disconnected from voice assistant');
            this.updateStatus('Disconnected', 'disconnected');
            this.updateResponse('⚠️ Connection lost. Attempting to reconnect...');
            this.attemptReconnect();
        };
        
        this.ws.onerror = (error) => {
            console.error('WebSocket error:', error);
            this.updateStatus('Error', 'disconnected');
        };
    }

    attemptReconnect() {
        if (this.reconnectAttempts < this.maxReconnectAttempts) {
            this.reconnectAttempts++;
            setTimeout(() => {
                console.log(`Reconnection attempt ${this.reconnectAttempts}`);
                this.connectWebSocket();
            }, 2000 * this.reconnectAttempts);
        }
    }

    updateStatus(text, className) {
        this.statusIndicator.textContent = text;
        this.statusIndicator.className = `status-indicator ${className}`;
    }

    setupEventListeners() {
        this.voiceBtn.addEventListener('click', () => {
            this.startVoiceInput();
        });

        this.stopBtn.addEventListener('click', () => {
            this.stopProcessing();
        });
        
        this.sendBtn.addEventListener('click', () => {
            this.sendTextInput();
        });
        
        this.textInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendTextInput();
            }
        });

        // Enhanced avatar interactions
        this.avatar.addEventListener('click', () => {
            if (!this.isListening && !this.isProcessing) {
                this.startVoiceInput();
            } else {
                this.stopProcessing();
            }
        });
    }

    startVoiceInput() {
        if (this.isListening || !this.ws || this.ws.readyState !== WebSocket.OPEN) {
            return;
        }
        
        this.isListening = true;
        this.isProcessing = false;
        this.updateUI();
        
        this.ws.send(JSON.stringify({
            type: 'start_listening'
        }));
    }

    stopProcessing() {
        if (this.ws && this.ws.readyState === WebSocket.OPEN) {
            this.ws.send(JSON.stringify({
                type: 'stop_processing'
            }));
        }
        
        this.isListening = false;
        this.isProcessing = false;
        this.updateUI();
        this.updateResponse('⏹️ Stopped processing');
    }

    updateUI() {
        // Update voice button
        if (this.isListening) {
            this.voiceBtn.classList.add('listening');
            this.voiceBtn.disabled = true;
            this.voiceBtn.querySelector('.btn-text').textContent = 'Listening...';
            this.pulseRing.style.opacity = '1';
        } else if (this.isProcessing) {
            this.voiceBtn.querySelector('.btn-text').textContent = 'Processing...';
            this.voiceBtn.disabled = true;
        } else {
            this.voiceBtn.classList.remove('listening');
            this.voiceBtn.disabled = false;
            this.voiceBtn.querySelector('.btn-text').textContent = 'Ask Me';
            this.pulseRing.style.opacity = '0';
        }

        // Update stop button visibility
        if (this.isListening || this.isProcessing) {
            this.stopBtn.style.display = 'flex';
        } else {
            this.stopBtn.style.display = 'none';
        }

        // Update avatar
        if (this.isListening) {
            this.avatar.classList.add('listening');
            this.avatarGlow.classList.add('active');
        } else {
            this.avatar.classList.remove('listening');
            this.avatarGlow.classList.remove('active');
        }
    }

    sendTextInput() {
        const text = this.textInput.value.trim();
        if (!text || !this.ws || this.ws.readyState !== WebSocket.OPEN) return;
        
        this.updateResponse('🤔 Processing your request...');
        
        const voiceEnabled = this.voiceToggle.checked;
        
        this.ws.send(JSON.stringify({
            type: 'text_input',
            text: text,
            voice_response: voiceEnabled
        }));
        
        this.textInput.value = '';
    }

    handleResponse(data) {
        if (data.type === 'response') {
            this.updateResponse(data.text);
            this.isListening = false;
            this.isProcessing = false;
            this.updateUI();
            
            // Play voice response if enabled
            if (data.audio_url && this.voiceToggle.checked) {
                this.playAudioResponse(data.audio_url);
            }
        } else if (data.type === 'processing') {
            this.isListening = false;
            this.isProcessing = true;
            this.updateUI();
            this.updateResponse('🧠 Processing your request...');
        }
    }

    playAudioResponse(audioUrl) {
        const audio = new Audio(audioUrl);
        audio.play().then(() => {
            console.log('✅ Audio playback started');
        }).catch(e => {
            console.error('❌ Audio playback failed:', e);
        });
    }

    updateResponse(text) {
        this.responseText.style.opacity = '0';
        setTimeout(() => {
            this.responseText.textContent = text;
            this.responseText.style.opacity = '1';
        }, 150);
    }
}

// Initialize the voice assistant when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new VoiceAssistant();
});




