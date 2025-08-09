import React, { useContext } from 'react';
import './App.css';
import { CiMicrophoneOn } from "react-icons/ci";
import { MdStop, MdVolumeOff } from "react-icons/md";
import { DataContext } from './context/DataContext';

function App() {
  const { 
    startRecognition, 
    stopProcessing, 
    isListening, 
    isProcessing, 
    lastResponse 
  } = useContext(DataContext);

  // Alternative: Use public folder paths if imports fail
  const va = '/assets/ai.png';
  const logo = '/assets/logo.png';
  const aiVoiceGif = '/assets/aiVoice.gif';
  const speakGif = '/assets/speak.gif';

  // Choose the right image/gif based on state
  const getAvatarSrc = () => {
    if (isListening) return aiVoiceGif;
    if (isProcessing) return speakGif;
    return va;
  };

  // Add dynamic status text with emojis
  const getStatusText = () => {
    if (isListening) return '🎙️ Listening...';
    if (isProcessing) return '🧠 Processing...';
    return '⚡ Ready';
  };

  return (
    <div className='main'>
      {/* Header with logo */}
      <div className="header">
        <img src={logo} alt="Syfer Logo" className="logo" />
        <h1 className="title">Syfer</h1>
      </div>

      {/* Main AI Avatar */}
      <div className="avatar-container">
        <img 
          src={getAvatarSrc()} 
          alt="AI Assistant" 
          id="syfer" 
          className={isListening ? 'listening' : isProcessing ? 'processing' : ''} 
        />
        <div className="status-indicator">
          {getStatusText()}
        </div>
      </div>

      <span className="greeting">I'm Syfer, Your AI assistant</span>

      {/* Control buttons */}
      <div className="controls">
        <button 
          onClick={startRecognition} 
          disabled={isListening || isProcessing}
          className="voice-btn"
        >
          {isListening ? "Listening..." : "Ask Me"} 
          <CiMicrophoneOn />
        </button>

        {(isListening || isProcessing) && (
          <button 
            onClick={stopProcessing} 
            className="stop-btn"
          >
            <MdStop /> Stop
          </button>
        )}

        <button className="mute-btn" title="Mute Voice Response">
          <MdVolumeOff />
        </button>
      </div>

      {/* Response area */}
      {lastResponse && (
        <div className="response">
          <div className="response-header">
            <img src={logo} alt="Syfer" className="response-logo" />
            <strong>Syfer:</strong>
          </div>
          <div className="response-text">{lastResponse}</div>
        </div>
      )}
    </div>
  );
}

export default App;





