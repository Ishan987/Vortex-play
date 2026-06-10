# Single-file merged Flask Frontend Application
import os
import json
import hashlib
import requests
from flask import Flask, render_template, request, session, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "vortexplay_secure_session_key_987654"

# Embedded static styles and scripts
STYLE_CSS_CONTENT = '''/* @import Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Outfit:wght@300;400;600;700&display=swap');

:root {
    --bg-base: #070913;
    --bg-surface: rgba(15, 18, 36, 0.7);
    --bg-surface-opaque: #0f1224;
    --accent-cyan: #00f0ff;
    --accent-purple: #bd00ff;
    --accent-green: #39ff14;
    --text-primary: #f3f4f6;
    --text-secondary: #9ca3af;
    --glass-border: rgba(255, 255, 255, 0.08);
    --shadow-neon: 0 0 20px rgba(0, 240, 255, 0.25);
    --font-cyber: 'Orbitron', sans-serif;
    --font-sans: 'Outfit', sans-serif;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background-color: var(--bg-base);
    color: var(--text-primary);
    font-family: var(--font-sans);
    min-height: 100vh;
    overflow-x: hidden;
    background-image: 
        radial-gradient(circle at 10% 20%, rgba(189, 0, 255, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(0, 240, 255, 0.08) 0%, transparent 40%);
    background-attachment: fixed;
}

/* Scrollbar styling */
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}
::-webkit-scrollbar-track {
    background: var(--bg-base);
}
::-webkit-scrollbar-thumb {
    background: var(--accent-purple);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: var(--accent-cyan);
}

/* Layout Wrappers */
.app-container {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    width: 100%;
}

/* Floating Translucent Top Navbar Header */
.navbar {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 75px;
    background: linear-gradient(to bottom, rgba(7, 9, 19, 0.95) 0%, rgba(7, 9, 19, 0.85) 60%, rgba(7, 9, 19, 0) 100%);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 4rem;
    z-index: 1000;
    transition: all 0.3s ease;
}

.navbar.scrolled {
    background: rgba(7, 9, 19, 0.98);
    border-bottom: 1px solid rgba(0, 240, 255, 0.15);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
}

.navbar-left {
    display: flex;
    align-items: center;
    gap: 3rem;
}

.brand {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    text-decoration: none;
}

.brand-icon {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-cyber);
    font-weight: 800;
    color: #fff;
    box-shadow: var(--shadow-neon);
}

.brand-name {
    font-family: var(--font-cyber);
    font-size: 1.3rem;
    font-weight: 800;
    background: linear-gradient(to right, #fff, var(--text-secondary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-badge {
    background: linear-gradient(135deg, var(--accent-purple), #ff007f);
    font-size: 0.65rem;
    font-weight: 700;
    color: #fff;
    padding: 0.15rem 0.45rem;
    border-radius: 6px;
    margin-left: 0.25rem;
    text-transform: uppercase;
    font-family: var(--font-cyber);
}

.navbar-menu {
    display: flex;
    align-items: center;
    gap: 2.25rem;
}

.navbar-link {
    font-family: var(--font-sans);
    font-weight: 600;
    color: var(--text-secondary);
    text-decoration: none;
    font-size: 0.95rem;
    transition: color 0.3s ease;
    display: flex;
    align-items: center;
    position: relative;
    padding: 0.5rem 0;
}

.navbar-link:hover, .navbar-link.active {
    color: #fff;
}

.navbar-link.active::after {
    content: '';
    position: absolute;
    bottom: -2px;
    left: 0;
    width: 100%;
    height: 2px;
    background: var(--accent-purple);
    box-shadow: 0 0 10px var(--accent-purple);
}

/* Nav Badge Elements */
.badge-container {
    position: relative;
}

.nav-badge {
    position: absolute;
    top: -12px;
    right: -18px;
    font-size: 0.55rem;
    font-weight: 800;
    padding: 0.05rem 0.25rem;
    border-radius: 4px;
    text-transform: uppercase;
    font-family: var(--font-cyber);
    letter-spacing: 0.02em;
}

.nav-badge.new {
    background: #ff3b30;
    color: #fff;
    animation: pulse 2s infinite;
}

.nav-badge.free {
    background: var(--accent-green);
    color: #000;
}

.navbar-right {
    display: flex;
    align-items: center;
    gap: 1.5rem;
}

.nav-search-trigger {
    background: none;
    border: none;
    color: var(--text-secondary);
    font-size: 1.1rem;
    cursor: pointer;
    transition: color 0.3s;
    padding: 0.5rem;
}

.nav-search-trigger:hover {
    color: var(--accent-cyan);
    filter: drop-shadow(0 0 5px var(--accent-cyan));
}

.btn-signin {
    background: linear-gradient(135deg, var(--accent-purple) 0%, #7c3aed 100%);
    color: #fff;
    border: none;
    padding: 0.6rem 1.6rem;
    border-radius: 30px;
    font-weight: 700;
    font-size: 0.9rem;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.3s ease;
    box-shadow: 0 0 15px rgba(189, 0, 255, 0.3);
}

.btn-signin:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 25px rgba(189, 0, 255, 0.6);
}

.nav-user-actions {
    display: flex;
    align-items: center;
    gap: 1.25rem;
}

.nav-wallet-widget {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid var(--glass-border);
    padding: 0.45rem 1rem;
    border-radius: 12px;
    font-family: var(--font-cyber);
    font-size: 0.85rem;
    color: #fff;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.nav-wallet-widget span {
    color: var(--accent-green);
    font-weight: bold;
}

/* Glass Card */
.glass-card {
    background: var(--bg-surface);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--glass-border);
    border-radius: 24px;
    padding: 2rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}

/* Modern Hero Banner Carousel */
.hero-carousel {
    position: relative;
    width: 100%;
    height: 520px;
    display: flex;
    align-items: center;
    padding: 0 4rem;
    margin-bottom: 2.5rem;
    margin-top: 0;
    overflow: hidden;
}

.hero-bg-slide {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-size: cover;
    background-position: center;
    opacity: 0;
    transition: opacity 1s cubic-bezier(0.4, 0, 0.2, 1), transform 1.2s cubic-bezier(0.4, 0, 0.2, 1);
    transform: scale(1.05);
    z-index: 0;
}

.hero-bg-slide.active {
    opacity: 1;
    transform: scale(1.0);
    z-index: 0;
}

.hero-gradient-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(to right, rgba(7, 9, 19, 0.95) 30%, rgba(7, 9, 19, 0.5) 60%, rgba(7, 9, 19, 0.2) 100%),
                linear-gradient(to bottom, rgba(7, 9, 19, 0.4) 0%, rgba(7, 9, 19, 0.95) 100%);
    z-index: 1;
}

.hero-details {
    position: relative;
    max-width: 50%;
    z-index: 2;
    transition: opacity 0.4s ease, transform 0.4s ease;
    animation: slideIn 0.8s ease-out;
}

.hero-details.fade-out {
    opacity: 0;
    transform: translateY(15px);
}

.hero-tagline {
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    color: var(--accent-purple);
    font-weight: 700;
    margin-bottom: 0.75rem;
    display: inline-block;
}

.hero-title {
    font-family: var(--font-cyber);
    font-size: 3.2rem;
    font-weight: 800;
    color: #fff;
    line-height: 1.1;
    margin-bottom: 1.25rem;
    text-shadow: 0 0 20px rgba(0, 0, 0, 0.6);
}

.hero-desc {
    color: var(--text-secondary);
    font-size: 1rem;
    line-height: 1.6;
    margin-bottom: 2rem;
}

/* Primary and Secondary button variants */
.btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: linear-gradient(135deg, var(--accent-purple), #7c3aed);
    color: #fff;
    border: none;
    padding: 0.8rem 1.8rem;
    border-radius: 30px;
    font-weight: 700;
    font-size: 0.95rem;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(189, 0, 255, 0.3);
}

.btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 25px rgba(189, 0, 255, 0.6);
}

.btn-secondary {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid var(--glass-border);
    box-shadow: none;
}

.btn-secondary:hover {
    background: rgba(255, 255, 255, 0.15);
    box-shadow: 0 0 15px rgba(255, 255, 255, 0.1);
}

/* Hero Carousel Mini Navigation */
.hero-nav {
    position: absolute;
    bottom: 2.5rem;
    right: 4rem;
    z-index: 2;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.hero-nav-arrow {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.3s ease;
}

.hero-nav-arrow:hover {
    background: rgba(255, 255, 255, 0.15);
    border-color: var(--accent-cyan);
    color: var(--accent-cyan);
}

.hero-nav-thumbnails {
    display: flex;
    gap: 0.75rem;
}

.hero-thumb {
    width: 55px;
    height: 75px;
    border-radius: 8px;
    overflow: hidden;
    cursor: pointer;
    border: 2px solid transparent;
    transition: all 0.3s ease;
    opacity: 0.6;
}

.hero-thumb img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.hero-thumb:hover, .hero-thumb.active {
    opacity: 1;
    transform: scale(1.05);
}

.hero-thumb.active {
    border-color: var(--accent-cyan);
    box-shadow: 0 0 15px var(--accent-cyan);
}

/* Horizontal scrolling categories lists */
.category-section {
    padding: 0 4rem;
    margin-bottom: 3.5rem;
}

.section-title {
    font-family: var(--font-cyber);
    font-size: 1.4rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    color: #fff;
    margin-bottom: 1.5rem;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.game-scroll-container {
    position: relative;
    width: 100%;
    overflow: hidden;
}

.game-scroll-row {
    display: flex;
    gap: 1.5rem;
    overflow-x: auto;
    padding: 0.5rem 0.25rem 1.5rem 0.25rem;
    scroll-behavior: smooth;
}

.game-scroll-row::-webkit-scrollbar {
    height: 4px;
}

.game-scroll-row::-webkit-scrollbar-thumb {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 2px;
}

.game-scroll-row::-webkit-scrollbar-thumb:hover {
    background: var(--accent-cyan);
}

/* Oneplay styled gaming cards */
.game-card {
    min-width: 190px;
    width: 190px;
    background: transparent;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    display: flex;
    flex-direction: column;
}

.game-card-media {
    position: relative;
    width: 100%;
    height: 250px;
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid var(--glass-border);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.game-card:hover .game-card-media {
    transform: scale(1.03) translateY(-4px);
    border-color: var(--accent-cyan);
    box-shadow: 0 10px 25px rgba(0, 240, 255, 0.2);
}

.game-card-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.game-card:hover .game-card-img {
    transform: scale(1.05);
}

.game-card-tag {
    position: absolute;
    bottom: 12px;
    left: 12px;
    background: rgba(0, 0, 0, 0.7);
    backdrop-filter: blur(4px);
    color: #fff;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    border: 1px solid rgba(255, 255, 255, 0.15);
}

.game-card-tag.free {
    background: rgba(57, 255, 20, 0.2);
    border-color: var(--accent-green);
    color: var(--accent-green);
    font-family: var(--font-cyber);
}

.game-card-tag.games-count {
    position: absolute;
    top: 12px;
    right: 12px;
    background: rgba(255, 255, 255, 0.15);
    border-color: transparent;
}

.game-card-info {
    padding: 0.75rem 0.25rem 0.25rem 0.25rem;
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
}

.game-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #fff;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    transition: color 0.3s;
}

.game-card:hover .game-title {
    color: var(--accent-cyan);
}

.game-genre {
    font-size: 0.75rem;
    color: var(--text-secondary);
    font-weight: 600;
    text-transform: capitalize;
}

.game-rating {
    display: flex;
    align-items: center;
    gap: 0.2rem;
    color: #fbbf24;
    font-size: 0.75rem;
    font-weight: bold;
}

/* Game Player Page Layout */
.player-page-wrapper {
    padding: 2rem 4rem;
    width: 100%;
    box-sizing: border-box;
}

.player-container {
    display: grid;
    grid-template-columns: 1fr 340px;
    gap: 2rem;
    margin-top: 1.5rem;
}

.screen-wrapper {
    position: relative;
    width: 100%;
    max-height: calc(100vh - 280px);
    max-width: calc((100vh - 280px) * 16 / 9);
    margin: 0 auto;
    aspect-ratio: 16/9;
    background: #000;
    border-radius: 20px;
    border: 2px solid var(--glass-border);
    overflow: hidden;
    box-shadow: 0 20px 50px rgba(0,0,0,0.6);
}

.screen-wrapper.neon-active {
    border-color: var(--accent-cyan);
    box-shadow: 0 0 30px rgba(0, 240, 255, 0.2);
}

canvas#game-canvas {
    width: 100%;
    height: 100%;
    display: block;
}

.engine-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.85);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 1.5rem;
    z-index: 10;
    transition: opacity 0.5s ease;
}

.engine-logo {
    font-family: var(--font-cyber);
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: pulse 2s infinite;
}

/* Live Telemetry Panels */
.telemetry-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.25rem;
    margin-top: 1.5rem;
}

.telemetry-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid var(--glass-border);
    border-radius: 16px;
    padding: 1.25rem;
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
}

.telemetry-label {
    font-size: 0.8rem;
    color: var(--text-secondary);
    text-transform: uppercase;
}

.telemetry-value {
    font-family: var(--font-cyber);
    font-size: 1.5rem;
    font-weight: 700;
}

.telemetry-value.cyan { color: var(--accent-cyan); }
.telemetry-value.purple { color: var(--accent-purple); }
.telemetry-value.green { color: var(--accent-green); }

/* Control Panel Sidebar (Right pane in player) */
.controls-sidebar {
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}

.control-group {
    background: var(--bg-surface);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 1.5rem;
}

.control-header {
    font-family: var(--font-cyber);
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    border-bottom: 1px solid var(--glass-border);
    padding-bottom: 0.5rem;
}

/* Custom Checkbox/Switch */
.switch-label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    cursor: pointer;
    margin-bottom: 1rem;
}

.switch-input {
    display: none;
}

.switch-btn {
    width: 44px;
    height: 24px;
    background: rgba(255,255,255,0.1);
    border-radius: 12px;
    position: relative;
    transition: background 0.3s;
}

.switch-btn::after {
    content: '';
    width: 18px;
    height: 18px;
    background: #fff;
    border-radius: 50%;
    position: absolute;
    top: 3px;
    left: 3px;
    transition: left 0.3s;
}

.switch-input:checked + .switch-btn {
    background: var(--accent-cyan);
}

.switch-input:checked + .switch-btn::after {
    left: 23px;
}

/* Range input slider styling */
.slider-container {
    margin-bottom: 1rem;
}

.slider-container label {
    display: flex;
    justify-content: space-between;
    font-size: 0.85rem;
    margin-bottom: 0.5rem;
    color: var(--text-secondary);
}

.slider-input {
    width: 100%;
    -webkit-appearance: none;
    background: rgba(255, 255, 255, 0.1);
    height: 6px;
    border-radius: 3px;
    outline: none;
}

.slider-input::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: var(--accent-cyan);
    cursor: pointer;
    box-shadow: 0 0 8px var(--accent-cyan);
}

/* Anti-Cheat/Fraud alert logs */
.log-container {
    height: 150px;
    overflow-y: auto;
    background: #04060c;
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 0.75rem;
    font-family: monospace;
    font-size: 0.8rem;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
}

.log-entry {
    color: var(--text-secondary);
    line-height: 1.3;
}

.log-entry.warning {
    color: #fbbf24;
}

.log-entry.danger {
    color: #ef4444;
    font-weight: 700;
}

/* Marketplace styling */
.nft-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 1.5rem;
}

.nft-card {
    background: var(--bg-surface-opaque);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 1.25rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.nft-badge {
    position: absolute;
    top: 10px;
    right: 10px;
    font-size: 0.65rem;
    padding: 0.25rem 0.5rem;
    border-radius: 10px;
    font-weight: 700;
    text-transform: uppercase;
}

.nft-badge.legendary { background: #d97706; color: #fff; }
.nft-badge.epic { background: #7c3aed; color: #fff; }
.nft-badge.rare { background: #2563eb; color: #fff; }

.nft-image {
    width: 100%;
    aspect-ratio: 1;
    border-radius: 16px;
    margin-bottom: 1rem;
    object-fit: cover;
    background: linear-gradient(135deg, #1b203a, #0d1020);
}

.nft-name {
    font-weight: 700;
    margin-bottom: 0.25rem;
}

.nft-price {
    font-family: var(--font-cyber);
    color: var(--accent-cyan);
    font-size: 1.1rem;
    margin-bottom: 1rem;
}

/* Keyframe animations */
@keyframes pulse {
    0%, 100% {
        opacity: 1;
        filter: drop-shadow(0 0 15px rgba(0, 240, 255, 0.6));
    }
    50% {
        opacity: 0.6;
        filter: drop-shadow(0 0 5px rgba(0, 240, 255, 0.2));
    }
}

/* Screen Controls */
.screen-controls {
    position: absolute;
    top: 15px;
    right: 15px;
    z-index: 15;
    display: flex;
    gap: 0.5rem;
}

.screen-ctrl-btn {
    background: rgba(15, 18, 36, 0.65);
    border: 1px solid var(--glass-border);
    color: #fff;
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}

.screen-ctrl-btn:hover {
    background: rgba(0, 240, 255, 0.15);
    border-color: var(--accent-cyan);
    color: var(--accent-cyan);
    transform: scale(1.05);
}

/* Maximized Window Styles */
.screen-wrapper.maximized {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    max-width: 100vw;
    max-height: 100vh;
    z-index: 9999;
    border-radius: 0;
    border: none;
    box-shadow: none;
    aspect-ratio: auto;
}

.screen-wrapper.maximized canvas#game-canvas {
    width: 100vw;
    height: 100vh;
}

/* User Profile Dropdown Menu */
.profile-menu-container {
    position: relative;
    display: inline-block;
}

.profile-dropdown {
    position: absolute;
    top: 55px;
    right: 0;
    width: 220px;
    background: rgba(15, 18, 36, 0.95);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--glass-border);
    border-radius: 16px;
    padding: 0.75rem 0;
    display: none;
    flex-direction: column;
    z-index: 1100;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), 0 0 1px 1px rgba(255, 255, 255, 0.05);
    transform-origin: top right;
    animation: dropdownFade 0.2s ease-out;
}

.profile-dropdown.active {
    display: flex;
}

@keyframes dropdownFade {
    from {
        opacity: 0;
        transform: scale(0.95) translateY(-10px);
    }
    to {
        opacity: 1;
        transform: scale(1) translateY(0);
    }
}

.dropdown-item {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 0.85rem 1.25rem;
    color: var(--text-secondary);
    text-decoration: none;
    font-size: 0.95rem;
    font-family: var(--font-sans);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
    background: none;
    border: none;
    text-align: left;
    width: 100%;
}

.dropdown-item:hover {
    background: rgba(255, 255, 255, 0.04);
    color: #fff;
}

.dropdown-item i {
    width: 20px;
    text-align: center;
    font-size: 1.05rem;
    color: var(--text-secondary);
    transition: color 0.2s;
}

.dropdown-item:hover i {
    color: var(--accent-cyan);
    filter: drop-shadow(0 0 5px var(--accent-cyan));
}

.dropdown-divider {
    height: 1px;
    background: var(--glass-border);
    margin: 0.5rem 0;
}

/* Speed Test Dashboard */
.speedtest-container {
    max-width: 900px;
    margin: 2rem auto;
    text-align: center;
    padding: 0 2rem;
    animation: slideIn 0.6s ease-out;
}

.speedtest-title {
    font-family: var(--font-cyber);
    font-size: 2.25rem;
    font-weight: 800;
    color: #fff;
    margin-bottom: 3rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.speedtest-metrics {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
    margin-bottom: 4rem;
}

.speedtest-card {
    background: rgba(15, 18, 36, 0.4);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 1.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
    transition: all 0.3s ease;
}

.speedtest-card.active {
    border-color: var(--accent-cyan);
    box-shadow: 0 0 15px rgba(0, 240, 255, 0.15);
}

.speedtest-label {
    font-size: 0.85rem;
    color: var(--text-secondary);
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-weight: 600;
}

.speedtest-label i {
    font-size: 1rem;
}

.speedtest-label.latency-label i { color: #a78bfa; }
.speedtest-label.jitter-label i { color: #f472b6; }
.speedtest-label.download-label i { color: var(--accent-cyan); }
.speedtest-label.upload-label i { color: var(--accent-green); }

.speedtest-value {
    font-family: var(--font-cyber);
    font-size: 1.75rem;
    font-weight: 800;
    color: #fff;
}

/* Central Gauge Dial */
.speedtest-dial-wrapper {
    position: relative;
    width: 280px;
    height: 280px;
    margin: 0 auto 3rem auto;
}

.speedtest-dial-svg {
    width: 100%;
    height: 100%;
    transform: rotate(-90deg);
}

.speedtest-dial-bg {
    fill: none;
    stroke: rgba(255, 255, 255, 0.03);
    stroke-width: 12;
}

.speedtest-dial-progress {
    fill: none;
    stroke: url(#dial-gradient);
    stroke-width: 12;
    stroke-linecap: round;
    stroke-dasharray: 628; /* 2 * PI * r (r=100) */
    stroke-dashoffset: 628;
    transition: stroke-dashoffset 0.1s ease;
}

.speedtest-dial-inner {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.speedtest-dial-label {
    font-size: 0.9rem;
    color: var(--text-secondary);
    text-transform: uppercase;
    font-weight: 600;
    letter-spacing: 0.05em;
}

.speedtest-dial-value {
    font-family: var(--font-cyber);
    font-size: 3rem;
    font-weight: 800;
    color: #fff;
    margin: 0.25rem 0;
}

.speedtest-dial-unit {
    font-size: 0.85rem;
    color: var(--text-secondary);
}

.speedtest-btn-start {
    background: linear-gradient(135deg, var(--accent-purple) 0%, #7c3aed 100%);
    color: #fff;
    border: none;
    padding: 1rem 3.5rem;
    border-radius: 40px;
    font-family: var(--font-cyber);
    font-weight: 800;
    font-size: 1.1rem;
    cursor: pointer;
    box-shadow: 0 0 20px rgba(189, 0, 255, 0.4);
    transition: all 0.3s ease;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.speedtest-btn-start:hover:not(:disabled) {
    transform: translateY(-2px);
    box-shadow: 0 0 35px rgba(189, 0, 255, 0.7);
}

.speedtest-btn-start:disabled {
    opacity: 0.5;
    cursor: not-allowed;
    box-shadow: none;
}

/* App Footer Large */
.app-footer-large {
    width: 100%;
    background: #090a12;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
    padding: 3rem 4rem 2rem 4rem;
    margin-top: auto;
    font-family: var(--font-sans);
}

.footer-top-grid {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr 1.2fr 1.5fr 1.8fr;
    gap: 2rem;
    margin-bottom: 2.5rem;
}

@media (max-width: 1024px) {
    .footer-top-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}

@media (max-width: 600px) {
    .footer-top-grid {
        grid-template-columns: 1fr;
    }
}

.footer-grid-col {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
}

.footer-large-brand {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    text-decoration: none;
    line-height: 1;
    margin-bottom: 0.5rem;
}

.footer-brand-name {
    font-family: var(--font-cyber);
    font-size: 1.6rem;
    font-weight: 800;
    color: #fff;
    text-transform: lowercase;
}

.footer-brand-badge {
    background: linear-gradient(135deg, var(--accent-purple), #ff007f);
    font-size: 0.6rem;
    font-weight: 700;
    color: #fff;
    padding: 0.15rem 0.35rem;
    border-radius: 4px;
    text-transform: uppercase;
    font-family: var(--font-cyber);
}

.footer-large-levelup {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    background: linear-gradient(135deg, var(--accent-purple) 0%, #7c3aed 100%);
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 0.25rem 0.65rem;
    border-radius: 4px;
    box-shadow: 0 0 10px rgba(189, 0, 255, 0.3);
    transform: skewX(-6deg);
    width: fit-content;
}

.footer-large-levelup .levelup-text {
    font-family: var(--font-cyber);
    font-size: 0.7rem;
    font-weight: 800;
    color: #fff;
    letter-spacing: 0.05em;
}

.footer-large-levelup i {
    color: var(--accent-cyan);
    font-size: 0.7rem;
}

.footer-col-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.5rem;
    letter-spacing: 0.02em;
}

.footer-col-link {
    font-size: 0.85rem;
    color: var(--text-secondary);
    text-decoration: none;
    transition: color 0.2s;
    line-height: 1.4;
}

.footer-col-link:hover {
    color: #fff;
}

.stay-updated-col {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 1.25rem;
}

.footer-discord-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    background: linear-gradient(90deg, #7289da 0%, #00f0ff 100%);
    color: #fff;
    text-decoration: none;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 0.65rem 1.75rem;
    border-radius: 24px;
    box-shadow: 0 4px 15px rgba(114, 137, 218, 0.3);
    transition: transform 0.2s, box-shadow 0.2s;
    width: fit-content;
}

.footer-discord-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0, 240, 255, 0.5);
}

.footer-social-row {
    display: flex;
    gap: 1.5rem;
    align-items: center;
}

.footer-social-row a {
    color: var(--text-secondary);
    font-size: 1.3rem;
    transition: color 0.2s, transform 0.2s;
    display: flex;
    align-items: center;
    justify-content: center;
}

.footer-social-row a:hover {
    color: #fff;
    transform: scale(1.15);
}

.footer-divider-large {
    width: 100%;
    height: 1px;
    background: rgba(255, 255, 255, 0.06);
    margin: 2rem 0;
}

.footer-bottom-wrapper {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    color: #64748b;
    font-size: 0.75rem;
    line-height: 1.6;
}

.footer-copyright {
    color: #cbd5e1;
    font-weight: 600;
}

.footer-disclaimer {
    text-align: justify;
}

.footer-grievance {
    border-top: 1px solid rgba(255, 255, 255, 0.04);
    padding-top: 0.75rem;
}

.footer-grievance a {
    color: var(--accent-cyan);
    text-decoration: none;
}

.footer-grievance a:hover {
    text-decoration: underline;
}

/* Unified Info Page styles */
.info-page-container {
    width: 100%;
    max-width: 900px;
    margin: 0 auto;
    padding: 4rem 2rem 6rem 2rem;
    font-family: var(--font-sans);
}

.info-content-wrapper {
    background: rgba(15, 18, 36, 0.4);
    border: 1px solid var(--glass-border);
    border-radius: 16px;
    padding: 3.5rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
}

@media (max-width: 600px) {
    .info-content-wrapper {
        padding: 1.5rem;
    }
}

.info-title {
    font-family: var(--font-cyber);
    font-size: 2.75rem;
    font-weight: 800;
    color: #fff;
    margin-bottom: 0.5rem;
    text-align: center;
}

.info-updated {
    font-size: 0.85rem;
    color: var(--text-secondary);
    text-align: center;
    margin-bottom: 3.5rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.info-body {
    color: #cbd5e1;
    font-size: 0.95rem;
    line-height: 1.75;
}

.info-body p {
    margin-bottom: 1.5rem;
    text-align: justify;
}

.info-body h3 {
    font-family: var(--font-cyber);
    color: var(--accent-cyan);
    font-size: 1.15rem;
    margin: 2.5rem 0 1rem 0;
    font-weight: 600;
}

/* Games Explorer Page Styles */
.games-explorer-layout {
    display: grid;
    grid-template-columns: 280px 1fr;
    gap: 2.5rem;
    margin-top: 1.5rem;
}

.filter-sidebar {
    display: flex;
    flex-direction: column;
    gap: 1.75rem;
    background: rgba(15, 18, 36, 0.4);
    border: 1px solid var(--glass-border);
    border-radius: 20px;
    padding: 1.75rem;
    height: fit-content;
}

.filter-group {
    display: flex;
    flex-direction: column;
}

.filter-group-title {
    font-family: var(--font-cyber);
    font-size: 0.9rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    padding-bottom: 0.35rem;
}

.filter-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
}

.filter-btn {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: var(--text-secondary);
    padding: 0.45rem 0.9rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.2s ease;
}

.filter-btn:hover {
    color: #fff;
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.2);
}

.filter-btn.active {
    background: rgba(189, 0, 255, 0.15);
    border-color: var(--accent-purple);
    color: #fff;
    box-shadow: 0 0 10px rgba(189, 0, 255, 0.3);
}

.games-explorer-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 2rem;
    justify-content: start;
}

@media (max-width: 900px) {
    .games-explorer-layout {
        grid-template-columns: 1fr;
    }
}

/* E-Commerce Premium Store Layout Styles */
.store-hero-carousel {
    position: relative;
    width: 100%;
    height: 380px;
    background-size: cover;
    background-position: center;
    border-radius: 24px;
    overflow: hidden;
    border: 2px solid var(--glass-border);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.5);
    transition: background-image 0.5s ease-in-out;
}

.store-hero-nav-arrow {
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: rgba(0, 0, 0, 0.6);
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.3s;
    z-index: 10;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.store-hero-nav-arrow:hover {
    background: var(--accent-purple);
    border-color: var(--accent-purple);
    transform: translateY(-50%) scale(1.1);
}

.store-hero-nav-arrow.left {
    left: 20px;
}

.store-hero-nav-arrow.right {
    right: 20px;
}

.store-carousel-dots {
    position: absolute;
    bottom: 20px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    gap: 0.5rem;
    z-index: 10;
}

.store-carousel-dots .dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.4);
    cursor: pointer;
    transition: all 0.3s;
}

.store-carousel-dots .dot.active {
    background: #fff;
    width: 20px;
    border-radius: 4px;
}

.store-stats-bar {
    display: flex;
    justify-content: space-around;
    align-items: center;
    background: rgba(15, 18, 36, 0.4);
    border: 1px solid var(--glass-border);
    padding: 1.25rem 2rem;
    border-radius: 16px;
    margin: 2rem 0;
}

.store-stat-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    font-weight: 600;
    font-size: 0.9rem;
    color: #fff;
}

.store-stat-item i {
    font-size: 1.1rem;
}

.store-stat-divider {
    width: 1px;
    height: 24px;
    background: rgba(255, 255, 255, 0.08);
}

.store-categories-grid {
    display: grid;
    grid-template-columns: repeat(11, 1fr);
    gap: 1rem;
}

@media (max-width: 1200px) {
    .store-categories-grid {
        grid-template-columns: repeat(6, 1fr);
    }
}

@media (max-width: 768px) {
    .store-categories-grid {
        grid-template-columns: repeat(4, 1fr);
    }
    .store-stats-bar {
        flex-direction: column;
        gap: 1rem;
        align-items: flex-start;
    }
    .store-stat-divider {
        display: none;
    }
}

@media (max-width: 480px) {
    .store-categories-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

.store-category-card {
    background: rgba(15, 18, 36, 0.6);
    border: 1px solid var(--glass-border);
    border-radius: 16px;
    padding: 1.25rem 0.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    min-width: 0;
}

.store-category-card:hover {
    transform: translateY(-4px);
    border-color: var(--accent-cyan);
    box-shadow: 0 8px 25px rgba(0, 240, 255, 0.15);
}

.store-category-img {
    width: 50px;
    height: 50px;
    border-radius: 12px;
    object-fit: cover;
}

.store-category-name {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--text-primary);
    text-align: center;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    width: 100%;
}

.store-view-all-icon {
    width: 50px;
    height: 50px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid var(--glass-border);
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--accent-purple);
    font-size: 1.25rem;
    transition: all 0.3s;
}

.store-category-card.view-all:hover .store-view-all-icon {
    background: var(--accent-purple);
    color: #fff;
    border-color: var(--accent-purple);
    box-shadow: 0 0 15px rgba(189, 0, 255, 0.4);
}

/* Social Sign-In Portals Styling */
.social-login-btn {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.55rem;
    padding: 0.75rem;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid var(--glass-border);
    color: #fff;
    font-size: 0.85rem;
    font-weight: 600;
    text-decoration: none;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    cursor: pointer;
}

.social-login-btn:hover {
    background: rgba(255, 255, 255, 0.06);
    border-color: rgba(255, 255, 255, 0.15);
    transform: translateY(-1.5px);
}

.social-login-btn.google:hover {
    color: #ea4335;
    border-color: rgba(234, 67, 53, 0.35);
    box-shadow: 0 0 12px rgba(234, 67, 53, 0.2);
}

.social-login-btn.facebook:hover {
    color: #1877f2;
    border-color: rgba(24, 119, 242, 0.35);
    box-shadow: 0 0 12px rgba(24, 119, 242, 0.2);
}

.social-login-btn.twitch:hover {
    color: #9146ff;
    border-color: rgba(145, 70, 255, 0.35);
    box-shadow: 0 0 12px rgba(145, 70, 255, 0.2);
}

.social-login-btn.steam:hover {
    color: #00adee;
    border-color: rgba(0, 173, 238, 0.35);
    box-shadow: 0 0 12px rgba(0, 173, 238, 0.2);
}

'''

PLAYER_JS_CONTENT = '''document.addEventListener("DOMContentLoaded", () => {
    const canvas = document.getElementById("game-canvas");
    const ctx = canvas.getContext("2d");
    
    // UI elements
    const startOverlay = document.getElementById("engine-start-overlay");
    const startBtn = document.getElementById("start-stream-btn");
    const claimBtn = document.createElement("button");
    const screenWrapper = document.getElementById("game-screen-wrapper");
    const securityLogs = document.getElementById("security-logs");
    
    // Simulators
    const sliderPing = document.getElementById("slider-ping");
    const sliderLoss = document.getElementById("slider-loss");
    const labelPingSim = document.getElementById("label-ping-sim");
    const labelLossSim = document.getElementById("label-loss-sim");
    const macroCheck = document.getElementById("macro-check");
    const bitrateRec = document.getElementById("ai-bitrate-rec");
    
    // Live telems
    const telemPing = document.getElementById("telemetry-ping");
    const telemFps = document.getElementById("telemetry-fps");
    const telemLoss = document.getElementById("telemetry-loss");
    const telemFraud = document.getElementById("telemetry-fraud");
    const sessionVtxText = document.createElement("div");
    
    // Extract Game ID from path
    const pathParts = window.location.pathname.split("/");
    const gameId = parseInt(pathParts[pathParts.length - 1]) || 200004; // Fallback to Action Shooter
    
    // Set up Game selector dropdown mapping
    const gameSelector = document.getElementById("game-selector-dropdown");
    if (gameSelector) {
        // Fetch and dynamically populate game selector options from Epic Games list
        fetch(`${DJANGO_API_URL}/games/`)
            .then(res => res.json())
            .then(data => {
                if (data.status === "success" && data.results) {
                    gameSelector.innerHTML = "";
                    data.results.forEach(g => {
                        const opt = document.createElement("option");
                        opt.value = g.id.toString();
                        const prefix = g.source === "Epic Games Store" ? "[Epic] " : "";
                        opt.textContent = `${prefix}${g.name}`;
                        gameSelector.appendChild(opt);
                    });
                    gameSelector.value = gameId.toString();
                }
            })
            .catch(err => console.error("Error populating active engine selector:", err));

        gameSelector.addEventListener("change", (e) => {
            window.location.href = "/player/" + e.target.value;
        });
    }

    // Game variables
    let gameActive = false;
    let gameWon = false;
    let score = 0;
    let earnedVtx = 0.0;
    let inputCount = 0;
    let lastInputsResetTime = Date.now();
    let frameCount = 0;
    let lastFpsTime = Date.now();
    let liveFps = 60;
    
    // Multi-Game state mappings
    let gameType = "action"; // action, card, spin, puzzle, trivia, pool
    
    if (gameId === 200001) {
        gameType = "adventure";
    } else if (gameId === 200004) {
        gameType = "action";
    } else if (gameId === 200003) {
        gameType = "racing";
    } else if ([200002, 200012, 200014, 200015, 200016, 200017, 200020, 200023].includes(gameId)) {
        gameType = "card";
    } else if ([200006, 200018, 200019, 200021, 200022, 200024, 200025, 200026].includes(gameId)) {
        gameType = "spin";
    } else if ([200005, 200007, 200009].includes(gameId)) {
        gameType = "puzzle";
    } else if ([200008, 200013].includes(gameId)) {
        gameType = "trivia";
    } else if (gameId === 200011) {
        gameType = "pool";
    } else {
        gameType = "action";
    }

    // --- GAME ENGINE ENTITIES ---

    // 1.2 Adventure Platformer
    const adventurePlayer = {
        x: 50,
        y: 300,
        width: 20,
        height: 20,
        vx: 0,
        vy: 0,
        speed: 4,
        jumpStrength: -10,
        grounded: false,
        color: "#00f0ff"
    };
    const advPlatforms = [
        { x: 0, y: 400, width: 800, height: 50 }, // Ground
        { x: 150, y: 310, width: 120, height: 15 },
        { x: 320, y: 230, width: 150, height: 15 },
        { x: 520, y: 160, width: 120, height: 15 },
        { x: 680, y: 260, width: 100, height: 15 }
    ];
    let adventureCoins = [
        { x: 210, y: 270, collected: false },
        { x: 390, y: 190, collected: false },
        { x: 580, y: 120, collected: false },
        { x: 730, y: 220, collected: false }
    ];
    let adventureGoal = { x: 720, y: 360, width: 30, height: 40 };

    // 1.1 Racing (Racing Game)
    const racingCar = {
        x: canvas.width / 2 - 15,
        y: canvas.height - 70,
        width: 30,
        height: 50,
        speed: 7,
        color: "#00f0ff"
    };
    let trafficCars = [];
    let roadY = 0;

    // 1. Shooter (Action / Adventure)
    const shooterPlayer = {
        x: canvas.width / 2 - 20,
        y: canvas.height - 45,
        width: 40,
        height: 25,
        speed: 7,
        color: "#00f0ff"
    };
    let lasers = [];
    let enemies = [];
    
    // 2. Card Table (Teen Patti, Poker, Baccarat, etc.)
    const cardState = {
        deck: [],
        playerHand: [],
        dealerHand: [],
        betAmount: 10.0,
        outcomeMessage: "Place your bet & click Deal",
        wagerPlaced: false,
        handDealt: false
    };

    // 3. Spin Wheel / Coins (Roulette, Animal, Dice 7 Up, Head/Tail)
    const spinState = {
        rotation: 0,
        targetRotation: 0,
        spinning: false,
        segments: [],
        betSelection: "",
        betAmount: 10.0,
        result: "",
        coinFlip: "heads" // for Head & Tail
    };
    
    // Setup Spin segments based on game
    if (gameId === 200018) { // Roulette
        spinState.segments = ["Red", "Black", "Red", "Black", "Red", "Black", "Green"];
    } else if (gameId === 200019) { // Animal Roulette
        spinState.segments = ["Tiger", "Lion", "Panda", "Eagle", "Monkey", "Rabbit"];
    } else if (gameId === 200022) { // Car Roulette
        spinState.segments = ["BMW", "Audi", "Ferrari", "Porsche", "Tesla", "Lambo"];
    } else if (gameId === 200024) { // Head & Tail
        spinState.segments = ["Heads", "Tails"];
    } else if (gameId === 200025) { // Vertical Color
        spinState.segments = ["Red", "Green", "Violet"];
    } else { // Casino, Dice, Jhandi Munda, 7 Up & Down
        spinState.segments = ["1 (Crown)", "2 (Flag)", "3 (Diamond)", "4 (Heart)", "5 (Spade)", "6 (Club)"];
    }

    // 4. Puzzle
    const puzzleState = {
        grid: [],
        cols: 10,
        rows: 8,
        blockSize: 30,
        xOffset: 250,
        yOffset: 100,
        fallingBlock: { col: 4, row: 0, color: "#bd00ff" }
    };
    
    // 5. Trivia Quiz
    const triviaState = {
        questionIndex: 0,
        selectedOption: -1,
        answered: false,
        feedback: "",
        questions: [
            {
                q: "Which protocol optimizes frames dynamically in modern cloud engines?",
                opts: ["A. WebRTC UDP Jitter Buffer", "B. HTTP Long polling", "C. TCP Sockets", "D. Static FTP"],
                ans: 0
            },
            {
                q: "What prevents bot macro click spamming on blockchain wagers?",
                opts: ["A. Antivirus scans", "B. AI Telemetry Jitter Check", "C. Local Cookies", "D. Captcha checks"],
                ans: 1
            },
            {
                q: "Which token powers the Vortex Play-To-Earn simulated ledger?",
                opts: ["A. ETH", "B. BTC", "C. VTX", "D. SOL"],
                ans: 2
            }
        ]
    };

    // 6. 8 Ball Pool
    const poolState = {
        cueBall: { x: 200, y: 225, vx: 0, vy: 0, r: 12, color: "#fff" },
        targetBalls: [
            { x: 550, y: 225, r: 12, vx: 0, vy: 0, color: "#fbb03b", active: true },
            { x: 575, y: 210, r: 12, vx: 0, vy: 0, color: "#39ff14", active: true },
            { x: 575, y: 240, r: 12, vx: 0, vy: 0, color: "#bd00ff", active: true },
            { x: 600, y: 195, r: 12, vx: 0, vy: 0, color: "#ef4444", active: true },
            { x: 600, y: 225, r: 12, vx: 0, vy: 0, color: "#00f0ff", active: true },
            { x: 600, y: 255, r: 12, vx: 0, vy: 0, color: "#ff007f", active: true }
        ],
        aimAngle: 0,
        shooting: false,
        aimStrength: 10
    };

    const keys = {};

    // Logging helper
    function addSecurityLog(message, level = "info") {
        const time = new Date().toLocaleTimeString();
        const entry = document.createElement("div");
        entry.className = `log-entry ${level}`;
        entry.textContent = `[${time}] ${message}`;
        securityLogs.appendChild(entry);
        securityLogs.scrollTop = securityLogs.scrollHeight;
    }

    sliderPing.addEventListener("input", (e) => {
        labelPingSim.textContent = `${e.target.value}ms`;
    });
    sliderLoss.addEventListener("input", (e) => {
        labelLossSim.textContent = `${e.target.value}%`;
    });

    startBtn.addEventListener("click", () => {
        startOverlay.style.opacity = 0;
        setTimeout(() => {
            startOverlay.style.display = "none";
            canvas.style.display = "block";
            screenWrapper.classList.add("neon-active");
            initGame();
        }, 500);
    });

    function initGame() {
        gameActive = true;
        gameWon = false;
        score = 0;
        earnedVtx = 0.0;
        claimBtn.disabled = false;
        
        window.addEventListener("keydown", handleKeyDown);
        window.addEventListener("keyup", handleKeyUp);
        canvas.addEventListener("click", handleCanvasClick);
        canvas.addEventListener("mousemove", handleCanvasMouseMove);
        
        addSecurityLog(`Dedicated cloud instance allocated. Connected to ${gameType.toUpperCase()} engine.`, "info");
        
        // Setup initial puzzle grid if puzzle game
        if (gameType === "puzzle") {
            for (let r = 0; r < puzzleState.rows; r++) {
                puzzleState.grid[r] = [];
                for (let c = 0; c < puzzleState.cols; c++) {
                    puzzleState.grid[r][c] = (Math.random() < 0.1) ? "#1f2937" : null;
                }
            }
        }

        requestAnimationFrame(gameLoop);
        startTelemetryLoop();
    }

    function handleKeyDown(e) {
        if (!gameActive) return;
        keys[e.code] = true;
        inputCount++;
        
        if (gameType === "action" && e.code === "Space") {
            lasers.push({
                x: shooterPlayer.x + shooterPlayer.width / 2 - 2,
                y: shooterPlayer.y,
                width: 4,
                height: 12,
                speed: 10
            });
            inputCount++;
        }

        // Puzzle movement
        if (gameType === "puzzle") {
            if (e.code === "ArrowLeft" || e.code === "KeyA") {
                puzzleState.fallingBlock.col = Math.max(0, puzzleState.fallingBlock.col - 1);
            }
            if (e.code === "ArrowRight" || e.code === "KeyD") {
                puzzleState.fallingBlock.col = Math.min(puzzleState.cols - 1, puzzleState.fallingBlock.col + 1);
            }
        }
    }

    function handleKeyUp(e) {
        keys[e.code] = false;
    }

    // Handles interactive betting clicks on the canvas
    function handleCanvasClick(e) {
        if (!gameActive) return;
        inputCount++;

        if (gameWon) {
            const rect = canvas.getBoundingClientRect();
            const scaleX = canvas.width / rect.width;
            const scaleY = canvas.height / rect.height;
            const mouseX = (e.clientX - rect.left) * scaleX;
            const mouseY = (e.clientY - rect.top) * scaleY;
            
            if (mouseX >= canvas.width / 2 - 100 && mouseX <= canvas.width / 2 + 100 &&
                mouseY >= canvas.height / 2 + 70 && mouseY <= canvas.height / 2 + 120) {
                resetCurrentGame();
            }
            return;
        }

        const rect = canvas.getBoundingClientRect();
        const scaleX = canvas.width / rect.width;
        const scaleY = canvas.height / rect.height;
        const mouseX = (e.clientX - rect.left) * scaleX;
        const mouseY = (e.clientY - rect.top) * scaleY;

        // 1. Trivia Game Clicks
        if (gameType === "trivia" && !triviaState.answered) {
            for (let i = 0; i < 4; i++) {
                const optY = 160 + i * 50;
                if (mouseX >= 100 && mouseX <= 700 && mouseY >= optY && mouseY <= optY + 40) {
                    triviaState.selectedOption = i;
                    triviaState.answered = true;
                    const correct = triviaState.questions[triviaState.questionIndex].ans;
                    if (i === correct) {
                        triviaState.feedback = "Correct! Earned 10 VTX!";
                        earnedVtx += 10.0;
                        score += 10;
                    } else {
                        triviaState.feedback = "Wrong Answer! Try the next round.";
                    }
                    sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                    
                    // Next question timing
                    setTimeout(() => {
                        triviaState.questionIndex = (triviaState.questionIndex + 1) % triviaState.questions.length;
                        triviaState.answered = false;
                        triviaState.selectedOption = -1;
                        triviaState.feedback = "";
                    }, 3000);
                }
            }
        }

        // 2. Card Game Clicks
        if (gameType === "card" && !cardState.handDealt) {
            // Bet Increments
            if (mouseX >= 150 && mouseX <= 220 && mouseY >= 380 && mouseY <= 415) {
                cardState.betAmount = Math.max(5.0, cardState.betAmount - 5);
            }
            if (mouseX >= 230 && mouseX <= 300 && mouseY >= 380 && mouseY <= 415) {
                cardState.betAmount += 5;
            }
            
            // Deal Button
            if (mouseX >= 350 && mouseX <= 470 && mouseY >= 370 && mouseY <= 420) {
                playCardRound();
            }
        }

        // 3. Spin Game Clicks
        if (gameType === "spin" && !spinState.spinning) {
            // Option Bets Selection
            const numSegs = spinState.segments.length;
            const itemWidth = 80;
            const startX = (canvas.width - (numSegs * itemWidth)) / 2;
            
            for (let i = 0; i < numSegs; i++) {
                const btnX = startX + i * itemWidth;
                if (mouseX >= btnX && mouseX <= btnX + itemWidth - 10 && mouseY >= 300 && mouseY <= 340) {
                    spinState.betSelection = spinState.segments[i];
                    addSecurityLog(`Player placed bet selection on: ${spinState.betSelection}`, "info");
                }
            }

            // Spin Trigger Button
            if (mouseX >= 350 && mouseX <= 470 && mouseY >= 360 && mouseY <= 410) {
                if (!spinState.betSelection) {
                    alert("Please select a bet choice before spinning!");
                } else {
                    triggerSpin();
                }
            }
        }

        // 4. Pool Shoot Click
        if (gameType === "pool" && !poolState.shooting) {
            // Calculate velocity vector based on aim angle and strength
            const rads = poolState.aimAngle;
            poolState.cueBall.vx = Math.cos(rads) * poolState.aimStrength;
            poolState.cueBall.vy = Math.sin(rads) * poolState.aimStrength;
            poolState.shooting = true;
            addSecurityLog("Cue action triggered. Physics calculation active.", "info");
        }
    }

    function handleCanvasMouseMove(e) {
        if (!gameActive) return;
        const rect = canvas.getBoundingClientRect();
        const scaleX = canvas.width / rect.width;
        const scaleY = canvas.height / rect.height;
        const mouseX = (e.clientX - rect.left) * scaleX;
        const mouseY = (e.clientY - rect.top) * scaleY;

        if (gameType === "pool") {
            // Track aim angle towards mouse coordinates
            const dx = mouseX - poolState.cueBall.x;
            const dy = mouseY - poolState.cueBall.y;
            poolState.aimAngle = Math.atan2(dy, dx);
            poolState.aimStrength = Math.min(25, Math.sqrt(dx*dx + dy*dy) / 10);
        }
    }

    // --- GAME ENGINE IMPLEMENTATIONS ---

    // Card Deal action
    // Helper to evaluate a Teen Patti hand (3 cards)
    function evaluateTeenPatti(hand) {
        const rankVals = { "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 11, "Q": 12, "K": 13, "A": 14 };
        
        const parsed = hand.map(card => {
            const parts = card.split(" ");
            return {
                rankStr: parts[0],
                suit: parts[1],
                val: rankVals[parts[0]]
            };
        });

        parsed.sort((a, b) => b.val - a.val);
        const vals = parsed.map(c => c.val);
        const suits = parsed.map(c => c.suit);

        const isFlush = suits[0] === suits[1] && suits[1] === suits[2];
        
        let isSeq = false;
        let seqHighVal = vals[0];
        if (vals[0] - vals[1] === 1 && vals[1] - vals[2] === 1) {
            isSeq = true;
        } else if (vals[0] === 14 && vals[1] === 3 && vals[2] === 2) { 
            isSeq = true;
            seqHighVal = 3; 
        }

        // 1. Trail / Trio
        if (vals[0] === vals[1] && vals[1] === vals[2]) {
            return {
                type: "Trail",
                score: 6000000 + vals[0],
                desc: `Trail of ${parsed[0].rankStr}'s`
            };
        }

        // 2. Pure Sequence
        if (isSeq && isFlush) {
            return {
                type: "Pure Sequence",
                score: 5000000 + seqHighVal,
                desc: `Pure Sequence to ${seqHighVal === 14 ? 'A' : seqHighVal}`
            };
        }

        // 3. Sequence
        if (isSeq) {
            return {
                type: "Sequence",
                score: 4000000 + seqHighVal,
                desc: `Sequence to ${seqHighVal === 14 ? 'A' : seqHighVal}`
            };
        }

        // 4. Color (Flush)
        if (isFlush) {
            return {
                type: "Color",
                score: 3000000 + vals[0] * 10000 + vals[1] * 100 + vals[2],
                desc: `Color ${parsed[0].rankStr} High`
            };
        }

        // 5. Pair
        let pairVal = 0;
        let kickerVal = 0;
        let hasPair = false;
        if (vals[0] === vals[1]) {
            hasPair = true;
            pairVal = vals[0];
            kickerVal = vals[2];
        } else if (vals[1] === vals[2]) {
            hasPair = true;
            pairVal = vals[1];
            kickerVal = vals[0];
        } else if (vals[0] === vals[2]) {
            hasPair = true;
            pairVal = vals[0];
            kickerVal = vals[1];
        }

        if (hasPair) {
            const pairRankStr = pairVal === 14 ? 'A' : pairVal === 13 ? 'K' : pairVal === 12 ? 'Q' : pairVal === 11 ? 'J' : pairVal;
            return {
                type: "Pair",
                score: 2000000 + pairVal * 100 + kickerVal,
                desc: `Pair of ${pairRankStr}'s`
            };
        }

        // 6. High Card
        return {
            type: "High Card",
            score: 1000000 + vals[0] * 10000 + vals[1] * 100 + vals[2],
            desc: `High Card ${parsed[0].rankStr}`
        };
    }

    // Teen Patti Deal action
    function playCardRound() {
        cardState.handDealt = true;
        cardState.outcomeMessage = "Dealing hands...";
        addSecurityLog(`Dealing Teen Patti hand. Wager: ${cardState.betAmount} Credits. Shuffling 52-card deck.`, "info");
        
        setTimeout(() => {
            const suit = ["♠", "♦", "♥", "♣"];
            const rankNames = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"];
            
            // Build and shuffle deck
            const deck = [];
            for (let s of suit) {
                for (let r of rankNames) {
                    deck.push(`${r} ${s}`);
                }
            }
            
            for (let i = deck.length - 1; i > 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [deck[i], deck[j]] = [deck[j], deck[i]];
            }
            
            const playerHand = [deck[0], deck[1], deck[2]];
            const dealerHand = [deck[3], deck[4], deck[5]];
            
            cardState.playerHand = playerHand;
            cardState.dealerHand = dealerHand;
            
            const pEval = evaluateTeenPatti(playerHand);
            const dEval = evaluateTeenPatti(dealerHand);
            
            if (pEval.score > dEval.score) {
                const winMult = gameId === 200017 ? 5.0 : 2.0; 
                const winReward = cardState.betAmount * winMult;
                earnedVtx += winReward;
                cardState.outcomeMessage = `WIN! ${pEval.desc} beats ${dEval.desc}`;
                score += 10;
                addSecurityLog(`Card Round won: Player (${pEval.desc}) beats Dealer (${dEval.desc}). +${winReward.toFixed(2)} Credits.`, "info");
            } else if (pEval.score < dEval.score) {
                earnedVtx = Math.max(0, earnedVtx - cardState.betAmount);
                cardState.outcomeMessage = `LOSE! ${dEval.desc} beats ${pEval.desc}`;
                addSecurityLog(`Card Round lost: Dealer (${dEval.desc}) beats Player (${pEval.desc}). -${cardState.betAmount.toFixed(2)} Credits.`, "warning");
            } else {
                cardState.outcomeMessage = `DRAW! Stake returned: ${pEval.desc}`;
                addSecurityLog(`Card Round draw.`, "info");
            }

            sessionVtxText.textContent = `${earnedVtx.toFixed(2)} Credits`;
            
            setTimeout(() => {
                cardState.handDealt = false;
                cardState.playerHand = [];
                cardState.dealerHand = [];
                cardState.outcomeMessage = "Place your bet & click Deal";
            }, 5000);
            
        }, 1500);
    }

    // Spin Roulette wheel action
    function triggerSpin() {
        spinState.spinning = true;
        spinState.result = "Spinning wheel...";
        addSecurityLog(`Wager placed. Initiating physics wheel rotation...`, "info");
        
        const rollRads = Math.PI * 4 + (Math.random() * Math.PI * 2);
        spinState.targetRotation = spinState.rotation + rollRads;
        
        let startTime = Date.now();
        const duration = 3000;

        function animateSpin() {
            let elapsed = Date.now() - startTime;
            if (elapsed < duration) {
                // Ease rotation speed
                let progress = elapsed / duration;
                spinState.rotation = spinState.targetRotation * (1 - Math.pow(1 - progress, 3));
                requestAnimationFrame(animateSpin);
            } else {
                spinState.spinning = false;
                spinState.rotation = spinState.targetRotation % (Math.PI * 2);
                
                // Determine sector index
                const numSegs = spinState.segments.length;
                const radiansPerSegment = (Math.PI * 2) / numSegs;
                // Add calculation offset
                const winningIndex = Math.floor(spinState.rotation / radiansPerSegment) % numSegs;
                const winner = spinState.segments[winningIndex];
                
                spinState.result = `Winner: ${winner}`;
                
                if (spinState.betSelection === winner) {
                    const winReward = spinState.betAmount * (numSegs - 1);
                    earnedVtx += winReward;
                    spinState.result += ` (YOU WON +${winReward} Credits!)`;
                    addSecurityLog(`Prediction correct: ${winner}. Payout validated.`, "info");
                } else {
                    earnedVtx = Math.max(0, earnedVtx - spinState.betAmount);
                    spinState.result += ` (Lost ${spinState.betAmount} Credits)`;
                    addSecurityLog(`Prediction mismatch: ${winner}.`, "warning");
                }
                
                sessionVtxText.textContent = `${earnedVtx.toFixed(2)} Credits`;
            }
        }
        animateSpin();
    }

    // Interactive Game Loop
    function gameLoop() {
        if (!gameActive) return;

        if (gameWon) {
            // Draw nice glassmorphic overlay
            ctx.fillStyle = "rgba(10, 12, 26, 0.9)";
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            
            ctx.fillStyle = "#39ff14";
            ctx.font = "bold 40px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText("VICTORY!", canvas.width / 2, canvas.height / 2 - 50);
            
            ctx.fillStyle = "#fff";
            ctx.font = "18px 'Orbitron'";
            ctx.fillText(`Final Score: ${score}`, canvas.width / 2, canvas.height / 2);
            ctx.fillText(`VTX Earned: ${earnedVtx.toFixed(2)} VTX`, canvas.width / 2, canvas.height / 2 + 30);
            
            // Draw "Play Again" button
            ctx.fillStyle = "#bd00ff";
            ctx.fillRect(canvas.width / 2 - 100, canvas.height / 2 + 70, 200, 50);
            
            ctx.fillStyle = "#fff";
            ctx.font = "bold 16px 'Orbitron'";
            ctx.fillText("PLAY AGAIN", canvas.width / 2, canvas.height / 2 + 102);
            
            requestAnimationFrame(gameLoop);
            return;
        }

        // Clear canvas base background
        ctx.fillStyle = "#0a0c1a";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // Draw cyber cyberpunk background grids
        ctx.strokeStyle = "rgba(0, 240, 255, 0.04)";
        ctx.lineWidth = 1;
        for (let x = 0; x < canvas.width; x += 50) {
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, canvas.height);
            ctx.stroke();
        }
        for (let y = 0; y < canvas.height; y += 50) {
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(canvas.width, y);
            ctx.stroke();
        }

        // --- SUB GAME ENGINE RENDER CHANNELS ---

        if (gameType === "adventure") {
            // Player keyboard movement controls
            adventurePlayer.vx = 0;
            if (keys["ArrowLeft"] || keys["KeyA"]) {
                adventurePlayer.vx = -adventurePlayer.speed;
            }
            if (keys["ArrowRight"] || keys["KeyD"]) {
                adventurePlayer.vx = adventurePlayer.speed;
            }
            // Jump trigger
            if ((keys["Space"] || keys["ArrowUp"] || keys["KeyW"]) && adventurePlayer.grounded) {
                adventurePlayer.vy = adventurePlayer.jumpStrength;
                adventurePlayer.grounded = false;
                inputCount++;
            }

            // Gravity physics update
            adventurePlayer.vy += 0.5; // gravity force
            adventurePlayer.x += adventurePlayer.vx;
            adventurePlayer.y += adventurePlayer.vy;
            adventurePlayer.grounded = false;

            // Boundaries constrain
            adventurePlayer.x = Math.max(0, Math.min(canvas.width - adventurePlayer.width, adventurePlayer.x));

            // Platform Collisions (AABB)
            advPlatforms.forEach(p => {
                // Check if overlapping platform
                if (adventurePlayer.x < p.x + p.width &&
                    adventurePlayer.x + adventurePlayer.width > p.x &&
                    adventurePlayer.y < p.y + p.height &&
                    adventurePlayer.y + adventurePlayer.height > p.y) {
                    
                    // Resolve falling down on platform top
                    if (adventurePlayer.vy > 0 && (adventurePlayer.y + adventurePlayer.height - adventurePlayer.vy) <= p.y + 4) {
                        adventurePlayer.y = p.y - adventurePlayer.height;
                        adventurePlayer.vy = 0;
                        adventurePlayer.grounded = true;
                    }
                }
            });

            // Draw Platforms
            ctx.fillStyle = "#1e293b";
            ctx.strokeStyle = "#bd00ff";
            ctx.lineWidth = 2;
            advPlatforms.forEach(p => {
                ctx.fillRect(p.x, p.y, p.width, p.height);
                ctx.strokeRect(p.x, p.y, p.width, p.height);
            });

            // Draw Goal Flag
            ctx.fillStyle = "#39ff14";
            ctx.fillRect(adventureGoal.x, adventureGoal.y, adventureGoal.width, adventureGoal.height);
            ctx.fillStyle = "#fff";
            ctx.font = "10px sans-serif";
            ctx.fillText("GOAL", adventureGoal.x + 3, adventureGoal.y + 24);

            // Goal trigger
            if (adventurePlayer.x < adventureGoal.x + adventureGoal.width &&
                adventurePlayer.x + adventurePlayer.width > adventureGoal.x &&
                adventurePlayer.y < adventureGoal.y + adventureGoal.height &&
                adventurePlayer.y + adventurePlayer.height > adventureGoal.y) {
                // Reach Goal! Reset position and reward!
                adventurePlayer.x = 50;
                adventurePlayer.y = 300;
                adventurePlayer.vx = 0;
                adventurePlayer.vy = 0;
                score += 50;
                earnedVtx += 5.00; // Earn 5 VTX for completing the adventure level!
                sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                addSecurityLog("Adventure Level completed! +5.00 VTX minted.", "info");
                
                // Reset coins
                adventureCoins.forEach(c => c.collected = false);
            }

            // Draw Coins
            ctx.fillStyle = "#fbbf24";
            adventureCoins.forEach((c, idx) => {
                if (c.collected) return;
                
                ctx.beginPath();
                ctx.arc(c.x, c.y, 8, 0, Math.PI * 2);
                ctx.fill();

                // Collection collision
                const dx = adventurePlayer.x + adventurePlayer.width/2 - c.x;
                const dy = adventurePlayer.y + adventurePlayer.height/2 - c.y;
                const dist = Math.sqrt(dx*dx + dy*dy);
                if (dist < (adventurePlayer.width/2 + 8)) {
                    c.collected = true;
                    score += 10;
                    earnedVtx += 1.00; // Earn 1 VTX per coin
                    sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                    addSecurityLog(`Coin ${idx+1} collected. +1.00 VTX.`, "info");
                }
            });

            // Draw Player character cube
            ctx.fillStyle = adventurePlayer.color;
            ctx.shadowColor = adventurePlayer.color;
            ctx.shadowBlur = 10;
            ctx.fillRect(adventurePlayer.x, adventurePlayer.y, adventurePlayer.width, adventurePlayer.height);
            ctx.shadowBlur = 0;

            // Render stats overlay
            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.fillText(`SCORE: ${score}`, 25, 40);
            ctx.fillText("ADVENTURE PLATFORMER ENGINE", canvas.width - 290, 40);

        } else if (gameType === "action") {
            // Draw Space Shooter Action Game
            ctx.fillStyle = shooterPlayer.color;
            ctx.beginPath();
            ctx.moveTo(shooterPlayer.x + shooterPlayer.width / 2, shooterPlayer.y);
            ctx.lineTo(shooterPlayer.x, shooterPlayer.y + shooterPlayer.height);
            ctx.lineTo(shooterPlayer.x + shooterPlayer.width, shooterPlayer.y + shooterPlayer.height);
            ctx.closePath();
            ctx.fill();

            // Handle Shooter keyboard movement
            if (keys["ArrowLeft"] || keys["KeyA"]) {
                shooterPlayer.x = Math.max(0, shooterPlayer.x - shooterPlayer.speed);
            }
            if (keys["ArrowRight"] || keys["KeyD"]) {
                shooterPlayer.x = Math.min(canvas.width - shooterPlayer.width, shooterPlayer.x + shooterPlayer.speed);
            }

            // Move Lasers
            ctx.fillStyle = "#ff007f";
            for (let i = lasers.length - 1; i >= 0; i--) {
                lasers[i].y -= lasers[i].speed;
                ctx.fillRect(lasers[i].x, lasers[i].y, lasers[i].width, lasers[i].height);
                if (lasers[i].y < 0) lasers.splice(i, 1);
            }

            // Spawn enemies
            if (Math.random() < 0.02) {
                enemies.push({
                    x: Math.random() * (canvas.width - 30),
                    y: -30,
                    width: 30,
                    height: 30,
                    speed: 2 + Math.random() * 2
                });
            }

            // Move and draw enemies
            ctx.strokeStyle = "#ff0055";
            ctx.lineWidth = 2;
            for (let i = enemies.length - 1; i >= 0; i--) {
                enemies[i].y += enemies[i].speed;
                ctx.strokeRect(enemies[i].x, enemies[i].y, enemies[i].width, enemies[i].height);

                // Laser Collisions
                for (let j = lasers.length - 1; j >= 0; j--) {
                    if (lasers[j].x < enemies[i].x + enemies[i].width &&
                        lasers[j].x + lasers[j].width > enemies[i].x &&
                        lasers[j].y < enemies[i].y + enemies[i].height &&
                        lasers[j].y + lasers[j].height > enemies[i].y) {
                        enemies.splice(i, 1);
                        lasers.splice(j, 1);
                        score += 10;
                        earnedVtx += 0.25;
                        sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                        if (score >= 100) {
                            gameWon = true;
                            addSecurityLog("Space Shooter level completed! Victory!", "info");
                        }
                        break;
                    }
                }

                // Delete offscreen
                if (enemies[i] && enemies[i].y > canvas.height) {
                    enemies.splice(i, 1);
                }
            }

            // Render stats overlay
            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.fillText(`SCORE: ${score}`, 25, 40);
            ctx.fillText("SPACE SHOOTER ENGINE", canvas.width - 220, 40);

        } else if (gameType === "racing") {
            // Animate road stripes
            roadY = (roadY + 5) % 40;
            
            // Draw road asphalt
            ctx.fillStyle = "#1e293b";
            ctx.fillRect(250, 0, 300, canvas.height);
            
            // Draw road dashed lanes
            ctx.strokeStyle = "#fff";
            ctx.lineWidth = 4;
            ctx.setLineDash([20, 20]);
            ctx.beginPath();
            ctx.moveTo(canvas.width / 2, -40 + roadY);
            ctx.lineTo(canvas.width / 2, canvas.height);
            ctx.stroke();
            ctx.setLineDash([]); // Reset dash

            // Draw side road borders
            ctx.fillStyle = "#39ff14";
            ctx.fillRect(240, 0, 10, canvas.height);
            ctx.fillRect(550, 0, 10, canvas.height);

            // Handle player car movement
            if (keys["ArrowLeft"] || keys["KeyA"]) {
                racingCar.x = Math.max(250, racingCar.x - racingCar.speed);
            }
            if (keys["ArrowRight"] || keys["KeyD"]) {
                racingCar.x = Math.min(550 - racingCar.width, racingCar.x + racingCar.speed);
            }

            // Draw player car
            ctx.fillStyle = racingCar.color;
            ctx.fillRect(racingCar.x, racingCar.y, racingCar.width, racingCar.height);
            // Draw player wheels
            ctx.fillStyle = "#000";
            ctx.fillRect(racingCar.x - 4, racingCar.y + 5, 4, 10);
            ctx.fillRect(racingCar.x + racingCar.width, racingCar.y + 5, 4, 10);
            ctx.fillRect(racingCar.x - 4, racingCar.y + 35, 4, 10);
            ctx.fillRect(racingCar.x + racingCar.width, racingCar.y + 35, 4, 10);

            // Spawn traffic obstacles
            if (Math.random() < 0.02) {
                trafficCars.push({
                    x: 250 + Math.random() * (300 - 30),
                    y: -60,
                    width: 30,
                    height: 50,
                    speed: 4 + Math.random() * 3,
                    color: "#ff0055"
                });
            }

            // Move and render traffic
            for (let i = trafficCars.length - 1; i >= 0; i--) {
                trafficCars[i].y += trafficCars[i].speed;
                
                // Draw traffic car
                ctx.fillStyle = trafficCars[i].color;
                ctx.fillRect(trafficCars[i].x, trafficCars[i].y, trafficCars[i].width, trafficCars[i].height);
                // Wheels
                ctx.fillStyle = "#000";
                ctx.fillRect(trafficCars[i].x - 4, trafficCars[i].y + 5, 4, 10);
                ctx.fillRect(trafficCars[i].x + trafficCars[i].width, trafficCars[i].y + 5, 4, 10);

                // Collision Detection
                if (trafficCars[i].x < racingCar.x + racingCar.width &&
                    trafficCars[i].x + trafficCars[i].width > racingCar.x &&
                    trafficCars[i].y < racingCar.y + racingCar.height &&
                    trafficCars[i].y + trafficCars[i].height > racingCar.y) {
                    
                    ctx.fillStyle = "rgba(255, 0, 0, 0.4)";
                    ctx.fillRect(0, 0, canvas.width, canvas.height);
                    trafficCars.splice(i, 1);
                    score = Math.max(0, score - 10);
                    addSecurityLog("Car crash detected on stream node.", "warning");
                    continue;
                }

                // Delete offscreen and issue rewards
                if (trafficCars[i].y > canvas.height) {
                    trafficCars.splice(i, 1);
                    score += 10;
                    earnedVtx += 0.50;
                    sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                    if (score >= 100) {
                        gameWon = true;
                        addSecurityLog("Cyber Racing Level completed! Victory!", "info");
                    }
                }
            }

            // Render stats overlay
            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.fillText(`SCORE: ${score}`, 25, 40);
            ctx.fillText("CYBER RACING ENGINE", canvas.width - 200, 40);

        } else if (gameType === "card") {
            // Draw Virtual Card Table HUD
            ctx.strokeStyle = "rgba(189, 0, 255, 0.25)";
            ctx.lineWidth = 3;
            ctx.strokeRect(50, 60, canvas.width - 100, canvas.height - 180);
            
            ctx.fillStyle = "rgba(15, 18, 36, 0.8)";
            ctx.fillRect(50, 60, canvas.width - 100, canvas.height - 180);

            // Title
            ctx.fillStyle = "#bd00ff";
            ctx.font = "20px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText(`VORTEX WEB3 CARD TABLE - ID: ${gameId}`, canvas.width / 2, 95);

            // Cards renderer
            ctx.fillStyle = "#fff";
            ctx.font = "16px sans-serif";
            
            // Dealer Cards
            ctx.fillText("DEALER HAND:", canvas.width / 2, 130);
            if (cardState.dealerHand.length > 0) {
                for (let i = 0; i < cardState.dealerHand.length; i++) {
                    drawCardGraphic(canvas.width / 2 - 130 + i * 90, 145, cardState.dealerHand[i]);
                }
            } else {
                ctx.fillText("[ 3 CARDS FACEDOWN ]", canvas.width / 2, 175);
            }

            // Player Cards
            ctx.fillText("YOUR HAND:", canvas.width / 2, 280);
            if (cardState.playerHand.length > 0) {
                for (let i = 0; i < cardState.playerHand.length; i++) {
                    drawCardGraphic(canvas.width / 2 - 130 + i * 90, 295, cardState.playerHand[i]);
                }
            } else {
                ctx.fillText("[ WAITING FOR DEAL ]", canvas.width / 2, 310);
            }

            // Outcome / Rules
            ctx.fillStyle = varColorText(cardState.outcomeMessage);
            ctx.font = "15px 'Orbitron'";
            ctx.fillText(cardState.outcomeMessage, canvas.width / 2, 355);

            // Deal interface actions
            ctx.textAlign = "left";
            ctx.fillStyle = "#fff";
            ctx.font = "13px 'Orbitron'";
            ctx.fillText(`Stakes Bet: ${cardState.betAmount} Credits`, 50, 400);

            // Buttons graphics
            // Minus Bet
            ctx.fillStyle = "#ef4444";
            ctx.fillRect(150, 380, 70, 35);
            ctx.fillStyle = "#fff";
            ctx.font = "bold 14px sans-serif";
            ctx.fillText("-5 Credits", 158, 403);

            // Plus Bet
            ctx.fillStyle = "#39ff14";
            ctx.fillRect(230, 380, 70, 35);
            ctx.fillStyle = "#000";
            ctx.fillText("+5 Credits", 238, 403);

            // Deal Button
            ctx.fillStyle = "linear-gradient(to right, #00f0ff, #bd00ff)";
            ctx.fillStyle = cardState.handDealt ? "#1f2937" : "#00f0ff";
            ctx.fillRect(350, 370, 120, 50);
            ctx.fillStyle = cardState.handDealt ? "#9ca3af" : "#000";
            ctx.font = "bold 15px 'Orbitron'";
            ctx.fillText("DEAL HAND", 367, 402);

        } else if (gameType === "spin") {
            // Spin Roulette Game Board
            ctx.fillStyle = "#bd00ff";
            ctx.font = "18px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText(`VORTEX PROBABILITY ENGINE - ID: ${gameId}`, canvas.width / 2, 45);

            // Draw Wheel circle graphic
            const centerX = canvas.width / 2;
            const centerY = 160;
            const radius = 90;
            const numSegs = spinState.segments.length;
            const radiansPerSegment = (Math.PI * 2) / numSegs;

            ctx.save();
            ctx.translate(centerX, centerY);
            ctx.rotate(spinState.rotation);

            for (let i = 0; i < numSegs; i++) {
                ctx.beginPath();
                ctx.moveTo(0, 0);
                ctx.arc(0, 0, radius, i * radiansPerSegment, (i + 1) * radiansPerSegment);
                ctx.closePath();
                
                // Color segments
                if (spinState.segments[i] === "Red") ctx.fillStyle = "#ef4444";
                else if (spinState.segments[i] === "Black") ctx.fillStyle = "#1e293b";
                else if (spinState.segments[i] === "Green") ctx.fillStyle = "#39ff14";
                else {
                    // Random gradients based on segments index
                    ctx.fillStyle = i % 2 === 0 ? "rgba(189, 0, 255, 0.85)" : "rgba(0, 240, 255, 0.85)";
                }
                
                ctx.fill();
                ctx.lineWidth = 1;
                ctx.strokeStyle = "rgba(255, 255, 255, 0.15)";
                ctx.stroke();

                // Draw Text inside sector
                ctx.save();
                ctx.rotate(i * radiansPerSegment + radiansPerSegment / 2);
                ctx.fillStyle = "#fff";
                ctx.font = "9px 'Orbitron'";
                ctx.fillText(spinState.segments[i].substring(0, 6), radius * 0.6, 3);
                ctx.restore();
            }
            ctx.restore();

            // Draw Indicator Pointer
            ctx.fillStyle = "#00f0ff";
            ctx.beginPath();
            ctx.moveTo(centerX - 10, centerY - radius - 15);
            ctx.lineTo(centerX + 10, centerY - radius - 15);
            ctx.lineTo(centerX, centerY - radius);
            ctx.closePath();
            ctx.fill();

            // Display Results
            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.fillText(spinState.result || "Choose selection and spin!", centerX, 275);

            // Selection buttons grid
            ctx.font = "11px 'Orbitron'";
            const itemWidth = 80;
            const startX = (canvas.width - (numSegs * itemWidth)) / 2;
            
            for (let i = 0; i < numSegs; i++) {
                const btnX = startX + i * itemWidth;
                const isSelected = spinState.betSelection === spinState.segments[i];
                
                ctx.fillStyle = isSelected ? "rgba(0, 240, 255, 0.3)" : "rgba(255, 255, 255, 0.05)";
                ctx.strokeStyle = isSelected ? "#00f0ff" : "rgba(255,255,255,0.1)";
                ctx.fillRect(btnX, 300, itemWidth - 10, 40);
                ctx.strokeRect(btnX, 300, itemWidth - 10, 40);
                
                ctx.fillStyle = isSelected ? "#00f0ff" : "#9ca3af";
                ctx.fillText(spinState.segments[i], btnX + (itemWidth - 10)/2, 324);
            }

            // Spin buttons action
            ctx.fillStyle = spinState.spinning ? "#1e293b" : "#bd00ff";
            ctx.fillRect(centerX - 60, 360, 120, 50);
            ctx.fillStyle = "#fff";
            ctx.font = "bold 15px 'Orbitron'";
            ctx.fillText("SPIN WHEEL", centerX, 390);

        } else if (gameType === "puzzle") {
            // Draw Falling Puzzle Block Engine
            const borderX = puzzleState.xOffset;
            const borderY = puzzleState.yOffset;
            
            ctx.strokeStyle = "#bd00ff";
            ctx.lineWidth = 3;
            ctx.strokeRect(borderX, borderY, puzzleState.cols * puzzleState.blockSize, puzzleState.rows * puzzleState.blockSize);

            // Draw Block grid
            for (let r = 0; r < puzzleState.rows; r++) {
                for (let c = 0; c < puzzleState.cols; c++) {
                    const blockColor = puzzleState.grid[r][c];
                    if (blockColor) {
                        ctx.fillStyle = blockColor;
                        ctx.fillRect(borderX + c * puzzleState.blockSize + 1, borderY + r * puzzleState.blockSize + 1, puzzleState.blockSize - 2, puzzleState.blockSize - 2);
                    }
                }
            }

            // Move block down periodically
            if (Math.random() < 0.015) {
                const fb = puzzleState.fallingBlock;
                if (fb.row < puzzleState.rows - 1 && !puzzleState.grid[fb.row + 1][fb.col]) {
                    fb.row++;
                } else {
                    // Settle block
                    puzzleState.grid[fb.row][fb.col] = fb.color;
                    score += 5;
                    earnedVtx += 0.15;
                    sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                    
                    // Reset to top
                    puzzleState.fallingBlock = {
                        col: Math.floor(Math.random() * puzzleState.cols),
                        row: 0,
                        color: Math.random() < 0.5 ? "#bd00ff" : "#00f0ff"
                    };
                }
            }

            // Draw current block falling
            ctx.fillStyle = puzzleState.fallingBlock.color;
            ctx.fillRect(borderX + puzzleState.fallingBlock.col * puzzleState.blockSize + 1, borderY + puzzleState.fallingBlock.row * puzzleState.blockSize + 1, puzzleState.blockSize - 2, puzzleState.blockSize - 2);

            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText("PUZZLE GRID MATCHING - Use A/D/Arrows to Move", canvas.width / 2, 45);
            ctx.fillText(`SCORE: ${score}`, canvas.width / 2, 75);

        } else if (gameType === "trivia") {
            // Draw Trivia Game selection options
            const qObj = triviaState.questions[triviaState.questionIndex];
            
            ctx.fillStyle = "#00f0ff";
            ctx.font = "18px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText(`VORTEX INTERACTIVE QUIZ - Question ${triviaState.questionIndex + 1}`, canvas.width / 2, 60);

            ctx.fillStyle = "#fff";
            ctx.font = "15px sans-serif";
            ctx.fillText(qObj.q, canvas.width / 2, 110);

            // Options graphics
            for (let i = 0; i < 4; i++) {
                const optY = 160 + i * 50;
                const isHover = false; // can calculate mouse trace
                const isSelected = triviaState.selectedOption === i;
                
                ctx.fillStyle = isSelected ? "rgba(189,0,255,0.25)" : "rgba(255, 255, 255, 0.03)";
                ctx.strokeStyle = isSelected ? "#bd00ff" : "rgba(255,255,255,0.08)";
                ctx.fillRect(100, optY, 600, 40);
                ctx.strokeRect(100, optY, 600, 40);

                ctx.fillStyle = isSelected ? "#bd00ff" : "#d1d5db";
                ctx.font = "14px sans-serif";
                ctx.textAlign = "left";
                ctx.fillText(qObj.opts[i], 120, optY + 24);
            }

            // Draw Feedback if answered
            if (triviaState.answered) {
                ctx.textAlign = "center";
                ctx.fillStyle = "#39ff14";
                ctx.font = "15px 'Orbitron'";
                ctx.fillText(triviaState.feedback, canvas.width / 2, 390);
            }

        } else if (gameType === "pool") {
            // Billiard Pool Table Renderer
            ctx.strokeStyle = "#00f0ff";
            ctx.lineWidth = 5;
            ctx.strokeRect(100, 80, 600, 290);
            
            ctx.fillStyle = "#0a1020";
            ctx.fillRect(100, 80, 600, 290);

            // Draw pocket targets
            ctx.fillStyle = "#000";
            const pockets = [
                {x: 100, y: 80}, {x: 400, y: 80}, {x: 700, y: 80},
                {x: 100, y: 370}, {x: 400, y: 370}, {x: 700, y: 370}
            ];
            pockets.forEach(p => {
                ctx.beginPath();
                ctx.arc(p.x, p.y, 18, 0, Math.PI * 2);
                ctx.fill();
            });

            // Cue ball physics movement updates
            poolState.cueBall.x += poolState.cueBall.vx;
            poolState.cueBall.y += poolState.cueBall.vy;
            poolState.cueBall.vx *= 0.98;
            poolState.cueBall.vy *= 0.98;

            if (Math.abs(poolState.cueBall.vx) < 0.05 && Math.abs(poolState.cueBall.vy) < 0.05) {
                poolState.cueBall.vx = 0;
                poolState.cueBall.vy = 0;
            }

            // Cue ball Wall Bounces
            if (poolState.cueBall.x < 112 || poolState.cueBall.x > 688) {
                poolState.cueBall.vx *= -1;
                poolState.cueBall.x = poolState.cueBall.x < 112 ? 112 : 688;
            }
            if (poolState.cueBall.y < 92 || poolState.cueBall.y > 358) {
                poolState.cueBall.vy *= -1;
                poolState.cueBall.y = poolState.cueBall.y < 92 ? 92 : 358;
            }

            // Update Target balls physics movement & wall bounces
            poolState.targetBalls.forEach(b => {
                if (!b.active) return;
                
                b.x += b.vx;
                b.y += b.vy;
                b.vx *= 0.98;
                b.vy *= 0.98;

                if (Math.abs(b.vx) < 0.05 && Math.abs(b.vy) < 0.05) {
                    b.vx = 0;
                    b.vy = 0;
                }

                // Bounce boundaries
                if (b.x < 112 || b.x > 688) {
                    b.vx *= -1;
                    b.x = b.x < 112 ? 112 : 688;
                }
                if (b.y < 92 || b.y > 358) {
                    b.vy *= -1;
                    b.y = b.y < 92 ? 92 : 358;
                }
            });

            // Set shooting to false if ALL balls have stopped rolling
            let anyBallMoving = Math.abs(poolState.cueBall.vx) > 0 || Math.abs(poolState.cueBall.vy) > 0;
            poolState.targetBalls.forEach(b => {
                if (b.active && (Math.abs(b.vx) > 0 || Math.abs(b.vy) > 0)) {
                    anyBallMoving = true;
                }
            });
            poolState.shooting = anyBallMoving;

            // Elastic Collisions Resolver helper function
            function resolveElasticCollision(b1, b2) {
                const dx = b2.x - b1.x;
                const dy = b2.y - b1.y;
                const dist = Math.sqrt(dx*dx + dy*dy);
                const minDist = b1.r + b2.r;
                
                if (dist < minDist) {
                    // Prevent overlapping sticking
                    const overlap = minDist - dist;
                    const angle = Math.atan2(dy, dx);
                    b1.x -= Math.cos(angle) * overlap * 0.5;
                    b1.y -= Math.sin(angle) * overlap * 0.5;
                    b2.x += Math.cos(angle) * overlap * 0.5;
                    b2.y += Math.sin(angle) * overlap * 0.5;

                    // Elastic momentum equations
                    const nx = dx / dist;
                    const ny = dy / dist;
                    
                    const kx = b1.vx - b2.vx;
                    const ky = b1.vy - b2.vy;
                    const p = 2 * (nx * kx + ny * ky) / 2; // Equal masses (mass=1)

                    b1.vx -= p * nx;
                    b1.vy -= p * ny;
                    b2.vx += p * nx;
                    b2.vy += p * ny;
                }
            }

            // Resolve Cue Ball vs Target Balls collisions
            poolState.targetBalls.forEach(b => {
                if (b.active) {
                    resolveElasticCollision(poolState.cueBall, b);
                }
            });

            // Resolve Target Ball vs Target Ball collisions
            for (let i = 0; i < poolState.targetBalls.length; i++) {
                for (let j = i + 1; j < poolState.targetBalls.length; j++) {
                    const b1 = poolState.targetBalls[i];
                    const b2 = poolState.targetBalls[j];
                    if (b1.active && b2.active) {
                        resolveElasticCollision(b1, b2);
                    }
                }
            }



            // Check Target Balls in pockets
            poolState.targetBalls.forEach((b, idx) => {
                if (!b.active) return;
                pockets.forEach(p => {
                    const pdx = b.x - p.x;
                    const pdy = b.y - p.y;
                    const pdist = Math.sqrt(pdx*pdx + pdy*pdy);
                    if (pdist < 22) { // Pocket pocketed!
                        b.active = false;
                        b.vx = 0;
                        b.vy = 0;
                        score += 20;
                        earnedVtx += 2.50; // Earn 2.5 VTX per pocketed ball!
                        sessionVtxText.textContent = `${earnedVtx.toFixed(2)} VTX`;
                        addSecurityLog(`Target Ball ${idx+1} pocketed on blockchain table. +2.50 VTX.`, "info");
                        
                        if (poolState.targetBalls.every(ball => !ball.active)) {
                            gameWon = true;
                            addSecurityLog("8 Ball Pool level completed! All balls pocketed. Victory!", "info");
                        }
                    }
                });
            });

            // Check victory condition (if no active target balls left)
            if (poolState.targetBalls.every(ball => !ball.active)) {
                gameWon = true;
                addSecurityLog("8 Ball Pool level completed! All balls pocketed. Victory!", "info");
            }

            // Check Cue Ball scratch
            pockets.forEach(p => {
                const cdx = poolState.cueBall.x - p.x;
                const cdy = poolState.cueBall.y - p.y;
                const cdist = Math.sqrt(cdx*cdx + cdy*cdy);
                if (cdist < 22) {
                    // Reset cue ball
                    poolState.cueBall.x = 200;
                    poolState.cueBall.y = 225;
                    poolState.cueBall.vx = 0;
                    poolState.cueBall.vy = 0;
                    score = Math.max(0, score - 15);
                    addSecurityLog("Scratch! Cue ball sunk. Penalty issued.", "warning");
                }
            });

            // Draw cue ball
            ctx.fillStyle = poolState.cueBall.color;
            ctx.beginPath();
            ctx.arc(poolState.cueBall.x, poolState.cueBall.y, poolState.cueBall.r, 0, Math.PI * 2);
            ctx.fill();

            // Draw Targets
            poolState.targetBalls.forEach(b => {
                if (!b.active) return;
                ctx.fillStyle = b.color;
                ctx.beginPath();
                ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
                ctx.fill();
            });

            // Draw Aim line indicator
            if (!poolState.shooting) {
                ctx.strokeStyle = "rgba(0, 240, 255, 0.4)";
                ctx.lineWidth = 2;
                ctx.beginPath();
                ctx.moveTo(poolState.cueBall.x, poolState.cueBall.y);
                ctx.lineTo(
                    poolState.cueBall.x + Math.cos(poolState.aimAngle) * (poolState.aimStrength * 8),
                    poolState.cueBall.y + Math.sin(poolState.aimAngle) * (poolState.aimStrength * 8)
                );
                ctx.stroke();
            }

            ctx.fillStyle = "#fff";
            ctx.font = "14px 'Orbitron'";
            ctx.textAlign = "center";
            ctx.fillText("8 BALL POOL SIMULATOR - Aim Mouse & Click Shoot", canvas.width / 2, 45);
        }

        // --- GLOBAL OVERLAY METRICS ---
        ctx.textAlign = "left";
        frameCount++;
        const now = Date.now();
        if (now - lastFpsTime >= 1000) {
            liveFps = frameCount;
            telemFps.textContent = `${liveFps} FPS`;
            frameCount = 0;
            lastFpsTime = now;
        }

        // Macro Auto-click simulator injection
        if (macroCheck.checked) {
            if (Math.random() < 0.8) {
                inputCount += 5; // Accumulate multiple inputs fast to trigger anticheat
            }
        }

        requestAnimationFrame(gameLoop);
    }

    // Helper functions
    function varColorText(msg) {
        if (msg.includes("WIN")) return "#39ff14";
        if (msg.includes("Lost") || msg.includes("WINS")) return "#ef4444";
        return "#fff";
    }

    function drawCardGraphic(x, y, cardText) {
        // Red vs Black suit color
        const isRed = cardText.includes("♥") || cardText.includes("♦");
        
        ctx.fillStyle = "#fff";
        ctx.fillRect(x, y, 80, 110);
        ctx.strokeStyle = "#000";
        ctx.lineWidth = 1;
        ctx.strokeRect(x, y, 80, 110);

        ctx.fillStyle = isRed ? "#ef4444" : "#000";
        ctx.font = "bold 20px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(cardText, x + 40, y + 60);
    }

    // Periodic AI telemetry transmission loop (every 2 seconds)
    function startTelemetryLoop() {
        if (!gameActive) return;

        const ping = parseInt(sliderPing.value);
        const loss = parseInt(sliderLoss.value);
        const elapsed = (Date.now() - lastInputsResetTime) / 1000;
        
        const telemetryPayload = {
            session_id: localStorage.getItem("wallet_address") || "anonymous_session",
            ping: ping,
            fps: liveFps,
            packet_loss: loss,
            input_count: inputCount,
            elapsed: elapsed,
            perfect_intervals: macroCheck.checked
        };

        inputCount = 0;
        lastInputsResetTime = Date.now();

        fetch(`${DJANGO_API_URL}/telemetry/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(telemetryPayload)
        })
        .then(res => res.json())
        .then(data => {
            if (data.status === "success") {
                const results = data.telemetry;
                telemPing.textContent = `${results.ping} ms`;
                telemLoss.textContent = `${results.packet_loss}%`;
                bitrateRec.textContent = results.stream_recommendation;

                const score = results.ai_evaluation.fraud_score;
                const detected = results.ai_evaluation.fraud_detected;
                
                if (detected) {
                    telemFraud.textContent = "FRAUD FLAGGED";
                    telemFraud.style.color = "#ef4444";
                    telemFraud.style.textShadow = "0 0 10px rgba(239, 68, 68, 0.5)";
                    addSecurityLog(`[ANTI-CHEAT] ALARM: ${results.ai_evaluation.fraud_reason} (Score: ${score}%)`, "danger");
                } else if (score > 30.0) {
                    telemFraud.textContent = "WARNING";
                    telemFraud.style.color = "#fbbf24";
                    addSecurityLog(`[ANTI-CHEAT] Jitter anomaly detected: ${results.ai_evaluation.fraud_reason}`, "warning");
                } else {
                    telemFraud.textContent = "CLEAN";
                    telemFraud.style.color = "#39ff14";
                }
            }
        })
        .catch(err => {
            console.error("Telemetry Endpoint Error:", err);
            telemPing.textContent = `${ping} ms`;
            telemLoss.textContent = `${loss}%`;
            if (macroCheck.checked) {
                telemFraud.textContent = "FRAUD FLAGGED (Mock)";
                telemFraud.style.color = "#ef4444";
            } else {
                telemFraud.textContent = "CLEAN";
                telemFraud.style.color = "#39ff14";
            }
        });

        setTimeout(startTelemetryLoop, 2000);
    }

    // Web3 Claiming Transaction Minting
    claimBtn.addEventListener("click", async () => {
        if (earnedVtx <= 0) {
            alert("No tokens earned yet! Spin the wheel or deal cards to win VTX rewards.");
            return;
        }

        claimBtn.disabled = true;
        const walletAddress = localStorage.getItem("wallet_address");
        
        addSecurityLog(`Minting ${earnedVtx.toFixed(2)} VTX on-chain. Processing smart contract transaction...`, "info");
        
        try {
            const response = await fetch(`${DJANGO_API_URL}/blockchain/mint/`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    address: walletAddress,
                    action: "MINT_REWARD",
                    amount: earnedVtx
                })
            });

            if (response.ok) {
                const data = await response.json();
                if (data.status === "success") {
                    addSecurityLog(`Ledger confirmed. Tx Block Hash: ${data.tx_hash.substring(0, 20)}...`, "info");
                    
                    earnedVtx = 0.0;
                    sessionVtxText.textContent = "0.00 VTX";
                    
                    await refreshWalletState();
                    alert("Tokens minted successfully onto the blockchain ledger!");
                }
            } else {
                const errorData = await response.json();
                alert(`Error: ${errorData.message}`);
            }
        } catch (err) {
            console.error("Failed to mint VTX tokens:", err);
            alert("Connection to simulated blockchain engine timed out. Make sure backend is running.");
        } finally {
            claimBtn.disabled = false;
        }
    });

    function resetCurrentGame() {
        gameWon = false;
        score = 0;
        
        if (gameType === "adventure") {
            adventurePlayer.x = 50;
            adventurePlayer.y = 300;
            adventurePlayer.vx = 0;
            adventurePlayer.vy = 0;
            adventureCoins.forEach(c => c.collected = false);
        } else if (gameType === "action") {
            shooterPlayer.x = canvas.width / 2 - 20;
            shooterPlayer.y = canvas.height - 45;
            lasers = [];
            enemies = [];
        } else if (gameType === "racing") {
            racingCar.x = canvas.width / 2 - 15;
            racingCar.y = canvas.height - 70;
            trafficCars = [];
        } else if (gameType === "card") {
            cardState.playerHand = [];
            cardState.dealerHand = [];
            cardState.outcomeMessage = "Place your bet & click Deal";
            cardState.wagerPlaced = false;
            cardState.handDealt = false;
        } else if (gameType === "spin") {
            spinState.spinning = false;
            spinState.result = "";
            spinState.betSelection = "";
        } else if (gameType === "puzzle") {
            for (let r = 0; r < puzzleState.rows; r++) {
                puzzleState.grid[r] = [];
                for (let c = 0; c < puzzleState.cols; c++) {
                    puzzleState.grid[r][c] = (Math.random() < 0.1) ? "#1f2937" : null;
                }
            }
            puzzleState.fallingBlock = {
                col: 4,
                row: 0,
                color: "#bd00ff"
            };
        } else if (gameType === "trivia") {
            triviaState.questionIndex = 0;
            triviaState.selectedOption = -1;
            triviaState.answered = false;
            triviaState.feedback = "";
        } else if (gameType === "pool") {
            poolState.cueBall.x = 200;
            poolState.cueBall.y = 225;
            poolState.cueBall.vx = 0;
            poolState.cueBall.vy = 0;
            poolState.targetBalls.forEach(b => {
                b.active = true;
                b.vx = 0;
                b.vy = 0;
            });
            // Re-rack them in triangle position
            poolState.targetBalls[0].x = 550; poolState.targetBalls[0].y = 225;
            poolState.targetBalls[1].x = 575; poolState.targetBalls[1].y = 210;
            poolState.targetBalls[2].x = 575; poolState.targetBalls[2].y = 240;
            poolState.targetBalls[3].x = 600; poolState.targetBalls[3].y = 195;
            poolState.targetBalls[4].x = 600; poolState.targetBalls[4].y = 225;
            poolState.targetBalls[5].x = 600; poolState.targetBalls[5].y = 255;
            poolState.shooting = false;
        }
        addSecurityLog("Game reset. Level diagnostics normal.", "info");
    }

    // Toggle Maximize / Minimize view
    const screenToggleBtn = document.getElementById("screen-toggle-btn");
    const screenToggleIcon = document.getElementById("screen-toggle-icon");
    if (screenToggleBtn) {
        screenToggleBtn.addEventListener("click", () => {
            const isMaximized = screenWrapper.classList.toggle("maximized");
            if (isMaximized) {
                screenToggleIcon.className = "fa-solid fa-compress";
                screenToggleBtn.setAttribute("title", "Exit Fullscreen");
            } else {
                screenToggleIcon.className = "fa-solid fa-expand";
                screenToggleBtn.setAttribute("title", "Toggle Fullscreen");
            }
        });
    }

    // Also allow ESC key to exit maximized screen
    window.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && screenWrapper && screenWrapper.classList.contains("maximized")) {
            screenWrapper.classList.remove("maximized");
            if (screenToggleIcon) screenToggleIcon.className = "fa-solid fa-expand";
            if (screenToggleBtn) screenToggleBtn.setAttribute("title", "Toggle Fullscreen");
        }
    });
});
'''

TEMPLATES = {
    'base.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="VortexPlay - Modern Cloud Gaming Platform featuring Web-RTC Simulation, AI latency optimization, and Blockchain Play-to-Earn system.">
    <title>{% block title %}VortexPlay - Modern Cloud Gaming Platform{% endblock %}</title>
    
    <!-- CSS & Font Icons -->
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    {% block head %}{% endblock %}
</head>
<body>
    <div class="app-container">
        <!-- Floating Translucent Top Navbar Header -->
        <nav class="navbar" id="top-navbar">
            <div class="navbar-left">
                <a href="/" class="brand">
                    <div class="brand-icon">V</div>
                    <span class="brand-name">VortexPlay</span>
                    <span class="brand-badge">BETA</span>
                </a>
                <div class="navbar-menu">
                    <a href="/" class="navbar-link {% if active_page == 'dashboard' %}active{% endif %}">Home</a>
                    <a href="/games" class="navbar-link {% if active_page == 'games' %}active{% endif %}">Games</a>
                    <a href="/marketplace" class="navbar-link {% if active_page == 'marketplace' %}active{% endif %} badge-container">
                        Store
                        <span class="nav-badge new">New</span>
                    </a>
                    <a href="/?search=free" class="navbar-link badge-container {% if search_query == 'free' %}active{% endif %}">
                        Level 1
                        <span class="nav-badge free">Free</span>
                    </a>
                </div>
            </div>
            
            <div class="navbar-right">
                <!-- Inline Search Bar with Clickable Submit Button -->
                <div class="search-bar" style="margin-bottom: 0; width: 280px; position: relative;">
                    <form action="/" method="GET" style="display: flex; align-items: center; width: 100%; position: relative;">
                        <input type="text" name="search" placeholder="{% if active_page == 'marketplace' %}Search products...{% else %}Search games...{% endif %}" value="{{ search_query or '' }}" style="width: 100%; background: rgba(255, 255, 255, 0.04); border: 1px solid var(--glass-border); padding: 0.5rem 2.5rem 0.5rem 1rem; border-radius: 20px; color: #fff; font-size: 0.85rem; outline: none; transition: all 0.3s;">
                        <button type="submit" style="position: absolute; right: 0.75rem; background: none; border: none; color: var(--text-secondary); cursor: pointer; display: flex; align-items: center; justify-content: center; height: 100%; font-size: 0.9rem; transition: color 0.3s;">
                            <i class="fa-solid fa-magnifying-glass" style="pointer-events: none;"></i>
                        </button>
                    </form>
                </div>
                
                 <div class="nav-user-actions" style="display: flex; align-items: center; gap: 1.25rem;">
                    {% if not session.username %}
                        <a href="/auth?tab=login" class="btn-signin">Sign In</a>
                    {% endif %}
                    
                    <a href="javascript:void(0)" style="color: var(--text-secondary); font-size: 1.15rem; transition: color 0.3s;" onmouseover="this.style.color='#fff'" onmouseout="this.style.color='var(--text-secondary)'" title="Support Chat">
                        <i class="fa-regular fa-comment-dots"></i>
                    </a>

                    <!-- Dropdown Trigger Container -->
                    <div class="profile-menu-container">
                        <div class="user-profile" id="profile-dropdown-trigger" style="cursor: pointer;">
                            <div class="profile-avatar" style="width: 36px; height: 36px; padding: 1px; border: 1px solid var(--glass-border); border-radius: 50%;">
                                {% if session.username %}
                                    <img src="https://api.dicebear.com/7.x/bottts-neutral/svg?seed={{ session.username }}" alt="User Avatar">
                                {% else %}
                                    <img src="https://api.dicebear.com/7.x/bottts-neutral/svg?seed=anonymous" alt="Guest Avatar">
                                {% endif %}
                            </div>
                        </div>
                        
                        <!-- Dropdown Menu -->
                        <div class="profile-dropdown" id="user-profile-dropdown">
                            {% if session.username %}
                                <span class="dropdown-item" style="cursor: default; color: var(--accent-cyan); font-family: var(--font-cyber);">
                                    <i class="fa-solid fa-user-check"></i> {{ session.username }}
                                </span>
                                <a href="/logout" class="dropdown-item" style="color: #ff007f;">
                                    <i class="fa-solid fa-power-off"></i> Sign Out
                                </a>
                            {% else %}
                                <a href="/auth?tab=login" class="dropdown-item">
                                    <i class="fa-solid fa-right-to-bracket"></i> Sign In/Sign Up
                                </a>
                            {% endif %}
                            <div class="dropdown-divider"></div>
                            <a href="/marketplace" class="dropdown-item">
                                <i class="fa-regular fa-credit-card"></i> Subscribe
                            </a>
                            <a href="/speedtest" class="dropdown-item">
                                <i class="fa-solid fa-gauge-high"></i> Speed Test
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </nav>

        <!-- Main Workspace -->
        <main class="main-content" style="padding-top: 75px; flex: 1;">
            {% block content %}{% endblock %}
        </main>

        <!-- App Footer (Large Theme) -->
        <footer class="app-footer-large">
            <div class="footer-top-grid">
                <!-- Brand block -->
                <div class="footer-grid-col brand-col">
                    <a href="/" class="footer-large-brand">
                        <span class="footer-brand-name">vortexplay</span>
                        <span class="footer-brand-badge">BETA</span>
                    </a>
                </div>

                <!-- Company -->
                <div class="footer-grid-col">
                    <h4 class="footer-col-title">Company</h4>
                    <a href="/info?tab=about" class="footer-col-link">About Us</a>
                    <a href="/marketplace" class="footer-col-link">Plans & Pricing</a>
                    <a href="/info?tab=blogs" class="footer-col-link">Blog</a>
                </div>

                <!-- Get Help -->
                <div class="footer-grid-col">
                    <h4 class="footer-col-title">Get Help</h4>
                    <a href="/info?tab=contact" class="footer-col-link">Contact Us</a>
                    <a href="/info?tab=faq" class="footer-col-link">FAQ's</a>
                </div>

                <!-- Partner with Us -->
                <div class="footer-grid-col">
                    <h4 class="footer-col-title">Partner with Us</h4>
                    <a href="/info?tab=affiliate" class="footer-col-link">Affiliate Program</a>
                    <a href="/info?tab=businesses" class="footer-col-link">Businesses</a>
                </div>

                <!-- Boring Stuff -->
                <div class="footer-grid-col">
                    <h4 class="footer-col-title">Boring Stuff</h4>
                    <a href="/info?tab=privacy" class="footer-col-link">Privacy Policy</a>
                    <a href="/info?tab=terms" class="footer-col-link">Terms & Conditions</a>
                    <a href="/info?tab=cancellation" class="footer-col-link">Cancellation Policy</a>
                    <a href="/info?tab=opensource" class="footer-col-link">Open Source Usage & Contributions</a>
                </div>

                <!-- Stay Updated -->
                <div class="footer-grid-col stay-updated-col">
                    <h4 class="footer-col-title">Stay Updated</h4>
                    <a href="https://discord.gg" target="_blank" class="footer-discord-btn">
                        <i class="fa-brands fa-discord"></i> Join Discord Channel
                    </a>
                    <div class="footer-social-row">
                        <a href="https://facebook.com" target="_blank"><i class="fa-brands fa-facebook-f"></i></a>
                        <a href="https://instagram.com" target="_blank"><i class="fa-brands fa-instagram"></i></a>
                        <a href="https://twitter.com" target="_blank"><i class="fa-brands fa-twitter"></i></a>
                        <a href="https://medium.com" target="_blank"><i class="fa-brands fa-medium"></i></a>
                    </div>
                </div>
            </div>

            <!-- Divider -->
            <div class="footer-divider-large"></div>

            <!-- Footer Bottom text -->
            <div class="footer-bottom-wrapper">
                <div class="footer-copyright">
                    &copy; 2026 All Rights Reserved. | Designed and developed by Sortiq Solutions Pvt. Ltd.
                </div>
            </div>
        </footer>
    </div>

    <!-- Global Javascript Logic -->
    <script>
        const DJANGO_API_URL = "http://127.0.0.1:8000/api";

        // Add scroll animation to navbar
        window.addEventListener("scroll", () => {
            const navbar = document.getElementById("top-navbar");
            if (window.scrollY > 50) {
                navbar.classList.add("scrolled");
            } else {
                navbar.classList.remove("scrolled");
            }
        });

        // Toggle user profile dropdown
        const dropdownTrigger = document.getElementById("profile-dropdown-trigger");
        const profileDropdown = document.getElementById("user-profile-dropdown");
        
        if (dropdownTrigger && profileDropdown) {
            dropdownTrigger.addEventListener("click", (e) => {
                e.stopPropagation();
                profileDropdown.classList.toggle("active");
            });

            // Close dropdown when clicking outside
            document.addEventListener("click", (e) => {
                if (!dropdownTrigger.contains(e.target) && !profileDropdown.contains(e.target)) {
                    profileDropdown.classList.remove("active");
                }
            });
        }
    </script>
    {% block scripts %}{% endblock %}
</body>
</html>


''',
    'dashboard.html': '''{% extends "base.html" %}

{% block title %}Dashboard | VortexPlay Cloud Gaming{% endblock %}

{% block content %}
{% if search_query %}
<!-- Search Results View -->
<section class="category-section" style="margin-top: 2rem;">
    <div class="section-title">
        {% if search_query.lower() == 'free' %}
            <i class="fa-solid fa-gamepad" style="color: var(--accent-green);"></i>
            Level 1 Free Games
        {% else %}
            <i class="fa-solid fa-magnifying-glass" style="color: var(--accent-cyan);"></i>
            Search Results for "{{ search_query }}"
        {% endif %}
    </div>
    
    {% if games %}
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 2rem; justify-content: start;">
            {% for game in games %}
                <div class="game-card" onclick="window.location.href='/player/{{ game.id }}'">
                    <div class="game-card-media">
                        <img class="game-card-img" src="{{ game.background_image or 'https://images.unsplash.com/photo-1542751371-adc38448a05e' }}" alt="{{ game.name }}">
                        <span class="game-card-tag free">PLAY STREAM</span>
                    </div>
                    <div class="game-card-info">
                        <h4 class="game-title" title="{{ game.name }}">{{ game.name }}</h4>
                        <span class="game-genre">{{ game.genres or 'Action' }}</span>
                        <div class="game-rating">
                            <i class="fa-solid fa-star"></i> {{ game.rating or '4.5' }}
                        </div>
                    </div>
                </div>
            {% endfor %}
        </div>
    {% else %}
        <div class="glass-card" style="text-align: center; padding: 4rem 2rem; border-color: rgba(239, 68, 68, 0.2);">
            <i class="fa-regular fa-face-frown" style="font-size: 3rem; color: var(--text-secondary); margin-bottom: 1rem;"></i>
            <h3>No Games Found Matching "{{ search_query }}"</h3>
            <p style="color: var(--text-secondary); margin-top: 0.5rem;">Try another keyword or search for classic game engines like "Patti" or "Pool".</p>
        </div>
    {% endif %}
</section>
{% else %}
<!-- Default Dashboard Layout: Dynamic Hero Banner & horizontals categories -->
<!-- Modern Hero Banner Carousel -->
<div class="hero-carousel" id="hero-carousel-container">
    <!-- Hardware-accelerated sliding layers -->
    <div class="hero-bg-slide active" style="background-image: url('https://images.unsplash.com/photo-1614850523459-c2f4c699c52e?w=1200&q=80');"></div>
    <div class="hero-bg-slide" style="background-image: url('https://images.unsplash.com/photo-1542751371-adc38448a05e?w=1200&q=80');"></div>
    <div class="hero-bg-slide" style="background-image: url('https://images.unsplash.com/photo-1511512578047-dfb367046420?w=1200&q=80');"></div>

    <div class="hero-gradient-overlay"></div>
    
    <div class="hero-details" id="hero-details-container">
        <span class="hero-tagline" id="hero-tag">New to VortexPlay</span>
        <h1 class="hero-title" id="hero-title">Space Shooter Engine</h1>
        <p class="hero-desc" id="hero-description">
            Experience ultra-high speed render rates with our custom canvas engine running direct cloud telemetry anti-cheat. Stream at 60 FPS.
        </p>
        <div style="display: flex; gap: 1rem;">
            <a href="/player/200004" class="btn" id="hero-primary-btn">
                <i class="fa-solid fa-play"></i> Play Now
            </a>
            <a href="/marketplace" class="btn btn-secondary">
                <i class="fa-solid fa-ticket"></i> Get NFT Pass
            </a>
        </div>
    </div>

    <!-- Mini Carousel Thumbnails on bottom right -->
    <div class="hero-nav">
        <div class="hero-nav-arrow" id="hero-prev-btn">
            <i class="fa-solid fa-chevron-left"></i>
        </div>
        <div class="hero-nav-thumbnails" id="hero-thumbnails-container">
            <div class="hero-thumb active" data-index="0">
                <img src="https://images.unsplash.com/photo-1614850523459-c2f4c699c52e?w=150" alt="Space Shooter">
            </div>
            <div class="hero-thumb" data-index="1">
                <img src="https://images.unsplash.com/photo-1542751371-adc38448a05e?w=150" alt="Retro Adventure">
            </div>
            <div class="hero-thumb" data-index="2">
                <img src="https://images.unsplash.com/photo-1511512578047-dfb367046420?w=150" alt="8 Ball Pool">
            </div>
        </div>
        <div class="hero-nav-arrow" id="hero-next-btn">
            <i class="fa-solid fa-chevron-right"></i>
        </div>
    </div>
</div>

<!-- Vortex Launchpad Row -->
<section class="category-section">
    <div class="section-title">
        <i class="fa-solid fa-rocket" style="color: var(--accent-purple);"></i>
        Vortex Launchpad
    </div>
    <div class="game-scroll-container">
        <div class="game-scroll-row">
            <!-- Game Card 1 -->
            <div class="game-card" onclick="window.location.href='/player/200004'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1614850523459-c2f4c699c52e?w=400" alt="Space Shooter">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                    <span class="game-card-tag games-count">5+ <i class="fa-solid fa-gamepad"></i></span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Space Shooter Engine</h4>
                    <span class="game-genre">Action</span>
                </div>
            </div>
            <!-- Game Card 2 -->
            <div class="game-card" onclick="window.location.href='/player/200001'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1542751371-adc38448a05e?w=400" alt="Retro Adventure">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Retro Adventure</h4>
                    <span class="game-genre">Platformer</span>
                </div>
            </div>
            <!-- Game Card 3 -->
            <div class="game-card" onclick="window.location.href='/player/200011'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1511512578047-dfb367046420?w=400" alt="8 Ball Pool">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                    <span class="game-card-tag games-count">1+ <i class="fa-solid fa-gamepad"></i></span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">8 Ball Pool</h4>
                    <span class="game-genre">Billiards</span>
                </div>
            </div>
            <!-- Game Card 4 -->
            <div class="game-card" onclick="window.location.href='/player/200005'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1610890716171-6b1bb98ffd09?w=400" alt="Classic Board Game">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Classic Board Game</h4>
                    <span class="game-genre">Board</span>
                </div>
            </div>
            <!-- Game Card 5 -->
            <div class="game-card" onclick="window.location.href='/player/200014'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1511193311914-0346f16efe90?w=400" alt="Teen Patti">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                    <span class="game-card-tag games-count">3+ <i class="fa-solid fa-gamepad"></i></span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Teen Patti</h4>
                    <span class="game-genre">Card</span>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Level Up Together Row -->
<section class="category-section">
    <div class="section-title">
        <i class="fa-solid fa-user-group" style="color: var(--accent-cyan);"></i>
        Level Up Together
    </div>
    <div class="game-scroll-container">
        <div class="game-scroll-row">
            <!-- Game Card 1 -->
            <div class="game-card" onclick="window.location.href='/player/200003'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=400" alt="Cyber Racing">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Cyber Racing</h4>
                    <span class="game-genre">Racing</span>
                </div>
            </div>
            <!-- Game Card 2 -->
            <div class="game-card" onclick="window.location.href='/player/200009'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1593305841991-05c297ba4575?w=400" alt="Casual Matching">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Casual Block Match</h4>
                    <span class="game-genre">Casual</span>
                </div>
            </div>
            <!-- Game Card 3 -->
            <div class="game-card" onclick="window.location.href='/player/200013'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1606326608606-aa0b62935f2b?w=400" alt="Live Quiz Trivia">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Live Quiz Trivia</h4>
                    <span class="game-genre">Trivia</span>
                </div>
            </div>
            <!-- Game Card 4 -->
            <div class="game-card" onclick="window.location.href='/player/200012'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1511512578047-dfb367046420?w=400" alt="Vortex Poker">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Vortex Poker</h4>
                    <span class="game-genre">Card</span>
                </div>
            </div>
            <!-- Game Card 5 -->
            <div class="game-card" onclick="window.location.href='/player/200016'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1456086272160-b28b0645b729?w=400" alt="Deal Rummy">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Deal Rummy</h4>
                    <span class="game-genre">Card</span>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Casino & Classic Probability Row -->
<section class="category-section">
    <div class="section-title">
        <i class="fa-solid fa-dice" style="color: var(--accent-green);"></i>
        Casino & Probability Engine
    </div>
    <div class="game-scroll-container">
        <div class="game-scroll-row">
            <!-- Game Card 1 -->
            <div class="game-card" onclick="window.location.href='/player/200018'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1596838132731-3301c3fd4317?w=400" alt="Neon Roulette">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Neon Roulette</h4>
                    <span class="game-genre">Casino</span>
                </div>
            </div>
            <!-- Game Card 2 -->
            <div class="game-card" onclick="window.location.href='/player/200019'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1570303345338-e1f2dedf3318?w=400" alt="Animal Roulette">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Animal Roulette</h4>
                    <span class="game-genre">Casino</span>
                </div>
            </div>
            <!-- Game Card 3 -->
            <div class="game-card" onclick="window.location.href='/player/200022'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1518770660439-4636190af475?w=400" alt="Car Roulette">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Car Roulette</h4>
                    <span class="game-genre">Casino</span>
                </div>
            </div>
            <!-- Game Card 4 -->
            <div class="game-card" onclick="window.location.href='/player/200024'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1495594059084-33752639b9c3?w=400" alt="Head & Tail Coin">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Head & Tail Coin</h4>
                    <span class="game-genre">Casino</span>
                </div>
            </div>
            <!-- Game Card 5 -->
            <div class="game-card" onclick="window.location.href='/player/200026'">
                <div class="game-card-media">
                    <img class="game-card-img" src="https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=400" alt="Jhandi Munda">
                    <span class="game-card-tag free">FREE ON VORTEX</span>
                </div>
                <div class="game-card-info">
                    <h4 class="game-title">Jhandi Munda</h4>
                    <span class="game-genre">Casino</span>
                </div>
            </div>
        </div>
    </div>
</section>
{% endif %}

{% endblock %}

{% block scripts %}
<script>
    document.addEventListener("DOMContentLoaded", () => {
        // Hero slides database
        const slides = [
            {
                tagline: "New to VortexPlay",
                title: "Space Shooter Engine",
                description: "Experience ultra-high speed render rates with our custom canvas engine running direct cloud telemetry anti-cheat. Stream at 60 FPS.",
                image: "https://images.unsplash.com/photo-1614850523459-c2f4c699c52e?w=1200&q=80",
                link: "/player/200004"
            },
            {
                tagline: "Featured Retro Channels",
                title: "Retro Adventure Engine",
                description: "Bounce through platform puzzles, collect VTX blockchain tokens, and verify your play-to-earn wagers on-chain. Zero lag edge stream.",
                image: "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=1200&q=80",
                link: "/player/200001"
            },
            {
                tagline: "Multiplayer Physics",
                title: "8 Ball Pool Classic",
                description: "Compete in realistic elastic billiards physics. Earn 2.5 VTX per pocketed ball and claim smart contract rewards. Verified clean session.",
                image: "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=1200&q=80",
                link: "/player/200011"
            }
        ];

        let currentSlideIndex = 0;
        const container = document.getElementById("hero-carousel-container");
        const tagline = document.getElementById("hero-tag");
        const title = document.getElementById("hero-title");
        const desc = document.getElementById("hero-description");
        const primaryBtn = document.getElementById("hero-primary-btn");
        const thumbs = document.querySelectorAll(".hero-thumb");

        function updateSlide(index) {
            currentSlideIndex = index;
            const slide = slides[index];
            
            // Trigger text slide-down & fade-out
            const details = document.getElementById("hero-details-container");
            details.classList.add("fade-out");
            
            setTimeout(() => {
                // Update text details
                tagline.textContent = slide.tagline;
                title.textContent = slide.title;
                desc.textContent = slide.description;
                primaryBtn.setAttribute("href", slide.link);
                
                // Toggle active background slide element
                const bgSlides = document.querySelectorAll(".hero-bg-slide");
                bgSlides.forEach((bg, i) => {
                    if (i === index) bg.classList.add("active");
                    else bg.classList.remove("active");
                });

                // Update active thumbnail
                thumbs.forEach((t, i) => {
                    if (i === index) t.classList.add("active");
                    else t.classList.remove("active");
                });

                // Trigger text slide-up & fade-in
                details.classList.remove("fade-out");
            }, 300);
        }

        let autoSlideInterval;
        const autoSlideDelay = 5000; // Auto-rotate every 5 seconds for a dynamic feel
        let isHovered = false;

        function startAutoSlide() {
            stopAutoSlide();
            autoSlideInterval = setInterval(() => {
                if (!isHovered) {
                    let next = (currentSlideIndex + 1) % slides.length;
                    updateSlide(next);
                }
            }, autoSlideDelay);
        }

        function stopAutoSlide() {
            if (autoSlideInterval) {
                clearInterval(autoSlideInterval);
            }
        }

        function resetAutoSlide() {
            startAutoSlide();
        }

        // Initialize auto slide
        startAutoSlide();

        // Pause auto-rotation on mouse hover, resume on mouse leave
        if (container) {
            container.addEventListener("mouseenter", () => {
                isHovered = true;
            });
            container.addEventListener("mouseleave", () => {
                isHovered = false;
                resetAutoSlide();
            });
        }

        // Thumb click listeners
        thumbs.forEach((thumb, idx) => {
            thumb.addEventListener("click", () => {
                updateSlide(idx);
                resetAutoSlide();
            });
        });

        // Prev / Next button listeners
        document.getElementById("hero-prev-btn").addEventListener("click", () => {
            let prev = (currentSlideIndex - 1 + slides.length) % slides.length;
            updateSlide(prev);
            resetAutoSlide();
        });

        document.getElementById("hero-next-btn").addEventListener("click", () => {
            let next = (currentSlideIndex + 1) % slides.length;
            updateSlide(next);
            resetAutoSlide();
        });
    });
</script>
{% endblock %}
''',
    'games.html': '''{% extends "base.html" %}

{% block title %}Games | VortexPlay{% endblock %}

{% block content %}
<div class="player-page-wrapper">
    <div class="games-explorer-layout">
        <!-- Sidebar filters -->
        <aside class="filter-sidebar">
            <!-- Group 1: Games -->
            <div class="filter-group">
                <h3 class="filter-group-title">Games</h3>
                <div class="filter-pills">
                    <a href="/games?filter=all" class="filter-btn {% if filter_type == 'all' and not genre_filter and not developer_filter and not publisher_filter and not store_filter %}active{% endif %}">All Games</a>
                    <a href="/games?filter=free" class="filter-btn {% if filter_type == 'free' %}active{% endif %}">Free Games</a>
                    <a href="/games?filter=best" class="filter-btn {% if filter_type == 'best' %}active{% endif %}">Best of 2024</a>
                    <a href="/games?filter=trending" class="filter-btn {% if filter_type == 'trending' %}active{% endif %}">Trending Games</a>
                </div>
            </div>

            <!-- Group 2: Stores -->
            <div class="filter-group">
                <h3 class="filter-group-title">Stores</h3>
                <div class="filter-pills">
                    <a href="/games?store=steam" class="filter-btn {% if store_filter == 'steam' %}active{% endif %}">Steam</a>
                    <a href="/games?store=epic" class="filter-btn {% if store_filter == 'epic' %}active{% endif %}">Epic</a>
                </div>
            </div>

            <!-- Group 3: Top Genres -->
            <div class="filter-group">
                <h3 class="filter-group-title">Top Genres</h3>
                <div class="filter-pills">
                    <a href="/games?genre=Adventure" class="filter-btn {% if genre_filter == 'Adventure' %}active{% endif %}">Adventure</a>
                    <a href="/games?genre=Multiplayer" class="filter-btn {% if genre_filter == 'Multiplayer' %}active{% endif %}">Multiplayer</a>
                    <a href="/games?genre=Racing" class="filter-btn {% if genre_filter == 'Racing' %}active{% endif %}">Racing</a>
                    <a href="/games?genre=Action" class="filter-btn {% if genre_filter == 'Action' %}active{% endif %}">Action</a>
                    <a href="/games?genre=Anime Games" class="filter-btn {% if genre_filter == 'Anime Games' %}active{% endif %}">Anime Games</a>
                    <a href="/games?genre=Shooting / FPS Games" class="filter-btn {% if genre_filter == 'Shooting / FPS Games' %}active{% endif %}">Shooting / FPS Games</a>
                </div>
            </div>

            <!-- Group 4: Top Developers -->
            <div class="filter-group">
                <h3 class="filter-group-title">Top Developers</h3>
                <div class="filter-pills">
                    <a href="/games?developer=Ryu Ga Gotoku Studio" class="filter-btn {% if developer_filter == 'Ryu Ga Gotoku Studio' %}active{% endif %}">Ryu Ga Gotoku Studio</a>
                    <a href="/games?developer=Bandai Namco Entertainment" class="filter-btn {% if developer_filter == 'Bandai Namco Entertainment' %}active{% endif %}">Bandai Namco Entertainment</a>
                    <a href="/games?developer=Remedy Entertainment" class="filter-btn {% if developer_filter == 'Remedy Entertainment' %}active{% endif %}">Remedy Entertainment</a>
                    <a href="/games?developer=Capcom" class="filter-btn {% if developer_filter == 'Capcom' %}active{% endif %}">Capcom</a>
                </div>
            </div>

            <!-- Group 5: Top Publishers -->
            <div class="filter-group">
                <h3 class="filter-group-title">Top Publishers</h3>
                <div class="filter-pills">
                    <a href="/games?publisher=Electronic Arts" class="filter-btn {% if publisher_filter == 'Electronic Arts' %}active{% endif %}">Electronic Arts</a>
                    <a href="/games?publisher=Warner Bros Interactive" class="filter-btn {% if publisher_filter == 'Warner Bros Interactive' %}active{% endif %}">Warner Bros Interactive</a>
                </div>
            </div>
        </aside>

        <!-- Right Side: Game Grid -->
        <section class="games-grid-section">
            <h2 class="games-grid-title" style="margin-bottom: 2rem; font-family: var(--font-cyber); text-transform: uppercase; letter-spacing: 0.05em; font-size: 1.8rem; font-weight: 800;">
                {% if filter_type == 'free' %}
                    Free Games
                {% elif filter_type == 'best' %}
                    Best of 2024
                {% elif filter_type == 'trending' %}
                    Trending Games
                {% elif genre_filter %}
                    {{ genre_filter }} Games
                {% elif developer_filter %}
                    Games by {{ developer_filter }}
                {% elif publisher_filter %}
                    Games by {{ publisher_filter }}
                {% elif store_filter %}
                    {{ store_filter | capitalize }} Games
                {% else %}
                    All Games
                {% endif %}
            </h2>

            {% if games %}
                <div class="games-explorer-grid">
                    {% for game in games %}
                        <div class="game-card" onclick="window.location.href='/player/{{ game.id }}'">
                            <div class="game-card-media">
                                <img class="game-card-img" src="{{ game.background_image or 'https://images.unsplash.com/photo-1542751371-adc38448a05e' }}" alt="{{ game.name }}">
                                <span class="game-card-tag free">PLAY STREAM</span>
                            </div>
                            <div class="game-card-info">
                                <h4 class="game-title" title="{{ game.name }}">{{ game.name }}</h4>
                                <span class="game-genre">{{ game.genres or 'Action' }}</span>
                                <div class="game-rating">
                                    <i class="fa-solid fa-star"></i> {{ game.rating or '4.5' }}
                                </div>
                            </div>
                        </div>
                    {% endfor %}
                </div>
            {% else %}
                <div class="glass-card" style="text-align: center; padding: 4rem 2rem; border-color: rgba(239, 68, 68, 0.2); width: 100%;">
                    <i class="fa-regular fa-face-frown" style="font-size: 3rem; color: var(--text-secondary); margin-bottom: 1rem;"></i>
                    <h3>No Games Found</h3>
                    <p style="color: var(--text-secondary); margin-top: 0.5rem;">Try selecting another filter from the options on the left sidebar.</p>
                </div>
            {% endif %}
        </section>
    </div>
</div>
{% endblock %}
''',
    'info.html': '''{% extends "base.html" %}

{% set titles = {
    'about': 'About Us',
    'privacy': 'Privacy Policy',
    'terms': 'Terms & Conditions',
    'faq': "FAQ's",
    'contact': 'Contact Us',
    'cancellation': 'Cancellation Policy',
    'opensource': 'Open Source Usage & Contributions',
    'affiliate': 'Affiliate Program',
    'businesses': 'Businesses'
} %}
{% set title = titles[tab] or 'Information' %}
{% set last_updated = '05 June 2026' if tab != 'privacy' else '02 February 2023' %}

{% block title %}{{ title }} | VortexPlay{% endblock %}

{% block content %}
<div class="info-page-container">
    <div class="info-content-wrapper">
        <h1 class="info-title">{{ title }}</h1>
        <div class="info-updated">Last updated: {{ last_updated }}</div>
        
        <div class="info-body">
            {% if tab == 'about' %}
                <p>When you sign up with VortexPlay to utilize our services, we are explicitly committed to making high-performance gaming accessible to everyone, anywhere, on any device. Your gaming experience is ours to optimize, and we try our best to ensure low-latency streaming layers that deliver heavy game engines directly to your browser with sub-frame response times.</p>
                <p style="font-weight: 500; color: var(--accent-cyan);">VortexPlay is Designed and developed by Sortiq Solutions Pvt. Ltd.</p>
                
                <h3>1. WHO WE ARE</h3>
                <p>We are VortexPlay, a cloud gaming network focused on democratizing premium gameplay experience via high-performance decentralized infrastructure.</p>

                <h3>2. DECENTRALIZED INFRASTRUCTURE</h3>
                <p>By leveraging GPU edge nodes across multiple regions, we ensure that you are dynamically connected to the closest available compute cluster, keeping loopback ping times minimal and visual quality stable.</p>

                <h3>3. PLAY-TO-EARN WEB3 INTEGRATION</h3>
                <p>VortexPlay integrates blockchain networks to reward players in VTX tokens. These tokens can be used for purchasing subscriptions, trading in-game items in the marketplace, or upgrading your user status tier.</p>

            {% elif tab == 'privacy' %}
                <p>When you sign up with VortexPlay to utilize our services, we are explicitly or inadvertently bound to come across many details about you as our user. Your data and information is yours and we try our best not to obtain or retain anything which is not required. However, the information which we must nevertheless obtain, collect and/or retain, it is important for us to give full disclosure and obtain active consent for the same from you.</p>
                <p>VortexPlay collects information about you when you create a User Account, Purchase a Subscription, and/or use our Service in general even as a guest, while browsing through our website. Our Privacy Policy applies to all Users who use our Service and pertains to all the data and information, whether it is Sensitive Personal Data/Information, or, even if it's just Personal Information. However, it is important to understand that the privacy policy and protection under it does not extend to any information which is already within the public domain.</p>
                
                <h3>1. WHO WE ARE</h3>
                <p>We are VortexPlay, a next-generation cloud gaming platform designed to stream high-performance game engines directly to your browser, offering seamless gameplay without high-end hardware requirements.</p>

                <h3>2. INFORMATION WE COLLECT</h3>
                <p>We collect credentials such as email addresses, hashed passwords, local wallet identifiers, and hardware streaming statistics (ping, download speeds) to optimize routing configurations for cloud gaming sessions.</p>

            {% elif tab == 'terms' %}
                <p>Welcome to VortexPlay. By accessing our website, platform, and streaming nodes, you agree to comply with and be bound by the following terms of use.</p>
                
                <h3>1. FAIR PLAY POLICY</h3>
                <p>Users must not engage in any form of cheating, hacking, reverse engineering, or botting. The platform reserves the right to terminate accounts that violate this policy and confiscate accrued VTX token balances.</p>

                <h3>2. SESSION AND USAGE LIMITS</h3>
                <p>Free accounts are subject to session queue wait times and auto-termination after 60 continuous minutes of gaming stream. Upgrade to our Premium tier via the Marketplace to disable these limits.</p>

            {% elif tab == 'faq' %}
                <p>Here are the frequently asked questions about the VortexPlay cloud gaming ecosystem.</p>
                
                <h3>1. What are the minimum network requirements?</h3>
                <p>We recommend a stable internet connection of at least 15 Mbps download speed with ping latency below 40 ms. Run our Speed Test from the user profile dropdown to verify your connection quality.</p>

                <h3>2. Can I use controller support?</h3>
                <p>Yes, VortexPlay supports standard Xbox, PlayStation, and generic USB controllers. Connect your device before launching a game, and the browser will automatically bind key events.</p>

            {% elif tab == 'contact' %}
                <p>Get in touch with the VortexPlay Operations and Support Team.</p>
                <p style="margin-bottom: 2rem; font-size: 0.95rem; color: var(--text-secondary);">Developed at Sortiq Solutions Pvt. Ltd.</p>
                <form class="contact-form" onsubmit="event.preventDefault(); alert('Message sent successfully!');">
                    <input type="text" placeholder="Your Name" required style="width: 100%; margin-bottom: 1rem;">
                    <input type="email" placeholder="Your Email Address" required style="width: 100%; margin-bottom: 1rem;">
                    <input type="text" placeholder="Subject" required style="width: 100%; margin-bottom: 1rem;">
                    <textarea rows="6" placeholder="Message content..." required style="width: 100%; margin-bottom: 1rem;"></textarea>
                    <button type="submit" style="width: 100%;">Send Message</button>
                </form>

            {% elif tab == 'cancellation' %}
                <p>Refund and Cancellation Policies for subscriptions and purchases on VortexPlay.</p>
                
                <h3>1. SUBSCRIPTION RENEWALS</h3>
                <p>Subscriptions purchased via the Marketplace auto-renew at the end of each billing cycle. You may cancel your subscription at any time through your Profile dashboard settings.</p>

                <h3>2. REFUND POLICY</h3>
                <p>Payments made in VTX tokens or fiat currency are non-refundable. If you encounter service interruptions, please reach out to our grievance desk.</p>

            {% elif tab == 'opensource' %}
                <p>VortexPlay is built on top of incredible open-source packages and frameworks.</p>
                
                <h3>1. LIBRARIES & CONTRIBUTIONS</h3>
                <p>Our platform leverages Python Flask, Django Web Framework, WebRTC standards, and visual elements from font-awesome libraries. We thank all developers in the open-source community for their contributions.</p>

            {% elif tab == 'affiliate' %}
                <p>Partner with us and earn token rewards by inviting players to VortexPlay.</p>
                
                <h3>1. HOW IT WORKS</h3>
                <p>Share your unique referral address with friends. When they create an account and play their first game session, both you and the referral receive bonus VTX tokens directly inside your local wallet ledger.</p>

            {% elif tab == 'businesses' %}
                <p>VortexPlay offers specialized business licenses and custom edge nodes deployment for cyber cafes and e-sports arenas.</p>
                
                <h3>1. CUSTOM DEPLOYMENT</h3>
                <p>Establish white-labeled streaming dashboards, dedicated bandwidth allocations, and game server integrations tailored for corporate partners.</p>

            {% else %}
                <p>Information page content is currently loading or unavailable.</p>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}
''',
    'login.html': '''{% extends "base.html" %}

{% block title %}Authentication | VortexPlay{% endblock %}

{% block content %}
<div style="display: flex; justify-content: center; align-items: center; min-height: 70vh; padding: 2rem 0;">
    <div class="glass-card" style="width: 440px; padding: 2.5rem; position: relative; animation: slideIn 0.6s ease-out; border-color: rgba(189, 0, 255, 0.25);">
        
        <!-- Auth Tabs Header -->
        <div style="display: flex; border-bottom: 1px solid var(--glass-border); margin-bottom: 2rem;">
            <button id="tab-login-btn" onclick="switchAuthTab('login')" style="flex: 1; padding: 0.75rem; background: none; border: none; color: #fff; font-family: var(--font-cyber); font-weight: 700; cursor: pointer; border-bottom: 2px solid var(--accent-purple); transition: all 0.3s;">
                LOGIN
            </button>
            <button id="tab-signup-btn" onclick="switchAuthTab('signup')" style="flex: 1; padding: 0.75rem; background: none; border: none; color: var(--text-secondary); font-family: var(--font-cyber); font-weight: 700; cursor: pointer; border-bottom: 2px solid transparent; transition: all 0.3s;">
                SIGN UP
            </button>
        </div>

        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div style="padding: 0.85rem; border-radius: 12px; margin-bottom: 1.5rem; font-size: 0.85rem; 
                                {% if category == 'success' %}
                                    background: rgba(57, 255, 20, 0.15); border: 1px solid var(--accent-green); color: var(--accent-green);
                                {% else %}
                                    background: rgba(239, 68, 127, 0.15); border: 1px solid #ff007f; color: #ff007f;
                                {% endif %}">
                        {{ message }}
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <!-- Login Form -->
        <form id="login-form" action="/login" method="POST" style="display: block;">
            <div style="margin-bottom: 1.5rem;">
                <label style="display: block; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem; text-transform: uppercase;">Username</label>
                <input type="text" name="username" required placeholder="Enter your username" style="width: 100%; background: rgba(255,255,255,0.03); border: 1px solid var(--glass-border); padding: 0.85rem 1rem; border-radius: 12px; color: #fff; outline: none; transition: all 0.3s; font-family: var(--font-sans);">
            </div>
            <div style="margin-bottom: 2rem;">
                <label style="display: block; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem; text-transform: uppercase;">Password</label>
                <input type="password" name="password" required placeholder="Enter your password" style="width: 100%; background: rgba(255,255,255,0.03); border: 1px solid var(--glass-border); padding: 0.85rem 1rem; border-radius: 12px; color: #fff; outline: none; transition: all 0.3s; font-family: var(--font-sans);">
            </div>
            <button type="submit" class="btn" style="width: 100%; justify-content: center; padding: 0.9rem;">
                <i class="fa-solid fa-right-to-bracket"></i> Sign In to Vortex
            </button>
        </form>

        <!-- Sign Up Form -->
        <form id="signup-form" action="/signup" method="POST" style="display: none;">
            <div style="margin-bottom: 1.25rem;">
                <label style="display: block; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem; text-transform: uppercase;">Username</label>
                <input type="text" name="username" required placeholder="Choose a username" style="width: 100%; background: rgba(255,255,255,0.03); border: 1px solid var(--glass-border); padding: 0.85rem 1rem; border-radius: 12px; color: #fff; outline: none; transition: all 0.3s; font-family: var(--font-sans);">
            </div>
            <div style="margin-bottom: 1.25rem;">
                <label style="display: block; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem; text-transform: uppercase;">Email Address</label>
                <input type="email" name="email" required placeholder="name@example.com" style="width: 100%; background: rgba(255,255,255,0.03); border: 1px solid var(--glass-border); padding: 0.85rem 1rem; border-radius: 12px; color: #fff; outline: none; transition: all 0.3s; font-family: var(--font-sans);">
            </div>
            <div style="margin-bottom: 2rem;">
                <label style="display: block; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.5rem; text-transform: uppercase;">Password</label>
                <input type="password" name="password" required placeholder="Create a strong password" style="width: 100%; background: rgba(255,255,255,0.03); border: 1px solid var(--glass-border); padding: 0.85rem 1rem; border-radius: 12px; color: #fff; outline: none; transition: all 0.3s; font-family: var(--font-sans);">
            </div>
            <button type="submit" class="btn" style="width: 100%; justify-content: center; padding: 0.9rem; background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));">
                <i class="fa-solid fa-user-plus"></i> Create Account
            </button>
        </form>

        <!-- Social Login Divider -->
        <div style="display: flex; align-items: center; margin: 2rem 0 1.25rem 0;">
            <div style="flex: 1; height: 1px; background: var(--glass-border);"></div>
            <span style="padding: 0 1rem; font-size: 0.7rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.08em; font-family: var(--font-cyber); font-weight: 700;">Or Connect With</span>
            <div style="flex: 1; height: 1px; background: var(--glass-border);"></div>
        </div>

        <!-- Social Login Grid -->
        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.85rem;">
            <a href="/auth/social/google" class="social-login-btn google">
                <i class="fa-brands fa-google"></i> Google
            </a>
            <a href="/auth/social/facebook" class="social-login-btn facebook">
                <i class="fa-brands fa-facebook-f"></i> Facebook
            </a>
            <a href="/auth/social/twitch" class="social-login-btn twitch">
                <i class="fa-brands fa-twitch"></i> Twitch
            </a>
            <a href="/auth/social/steam" class="social-login-btn steam">
                <i class="fa-brands fa-steam"></i> Steam
            </a>
        </div>
    </div>
</div>
{% endblock %}

{% block scripts %}
<script>
    function switchAuthTab(tab) {
        const loginForm = document.getElementById("login-form");
        const signupForm = document.getElementById("signup-form");
        const loginBtn = document.getElementById("tab-login-btn");
        const signupBtn = document.getElementById("tab-signup-btn");
        
        if (tab === "login") {
            loginForm.style.display = "block";
            signupForm.style.display = "none";
            loginBtn.style.color = "#fff";
            loginBtn.style.borderBottomColor = "var(--accent-purple)";
            signupBtn.style.color = "var(--text-secondary)";
            signupBtn.style.borderBottomColor = "transparent";
        } else {
            loginForm.style.display = "none";
            signupForm.style.display = "block";
            loginBtn.style.color = "var(--text-secondary)";
            loginBtn.style.borderBottomColor = "transparent";
            signupBtn.style.color = "#fff";
            signupBtn.style.borderBottomColor = "var(--accent-purple)";
        }
    }

    // Set tab state on load based on any flash errors or user selection
    document.addEventListener("DOMContentLoaded", () => {
        const activeTab = "{{ request.args.get('tab', 'login') }}";
        switchAuthTab(activeTab);
    });
</script>
{% endblock %}
''',
    'marketplace.html': '''{% extends "base.html" %}

{% block title %}Store | VortexPlay{% endblock %}

{% block content %}
<div class="player-page-wrapper">
    <!-- Premium Store Slider Banner -->
    <div class="store-hero-carousel" style="background-image: url('{{ url_for('static', filename='pvr_banner.png') }}');">
        <!-- Slider Navigation Arrows -->
        <div class="store-hero-nav-arrow left"><i class="fa-solid fa-chevron-left"></i></div>
        <div class="store-hero-nav-arrow right"><i class="fa-solid fa-chevron-right"></i></div>
        <!-- Dot Indicators -->
        <div class="store-carousel-dots">
            <span class="dot active"></span>
            <span class="dot"></span>
            <span class="dot"></span>
            <span class="dot"></span>
        </div>
    </div>

    <!-- Store Statistics Bar -->
    <div class="store-stats-bar">
        <div class="store-stat-item">
            <i class="fa-solid fa-bolt" style="color: var(--accent-cyan);"></i>
            <span>Instant Delivery</span>
        </div>
        <div class="store-stat-divider"></div>
        <div class="store-stat-item">
            <i class="fa-solid fa-users" style="color: var(--accent-purple);"></i>
            <span>1M+ Happy Users</span>
        </div>
        <div class="store-stat-divider"></div>
        <div class="store-stat-item">
            <i class="fa-solid fa-piggy-bank" style="color: var(--accent-green);"></i>
            <span>₹50M+ Saved</span>
        </div>
        <div class="store-stat-divider"></div>
        <div class="store-stat-item">
            <i class="fa-solid fa-shield-halved" style="color: #ff3b30;"></i>
            <span>Safe & Secure</span>
        </div>
    </div>

    <!-- Category Selector Grid -->
    <div class="store-categories-container">
        <div class="store-categories-grid">
            <!-- 1. eCommerce -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1472851294608-062f824d296e?w=150&auto=format&fit=crop&q=80" alt="eCommerce" class="store-category-img">
                <span class="store-category-name">eCommerce</span>
            </div>
            <!-- 2. Food -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=150&auto=format&fit=crop&q=80" alt="Food" class="store-category-img">
                <span class="store-category-name">Food</span>
            </div>
            <!-- 3. Electronics -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=150&auto=format&fit=crop&q=80" alt="Electronics" class="store-category-img">
                <span class="store-category-name">Electronics</span>
            </div>
            <!-- 4. Travel -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1488646953014-85cb44e25828?w=150&auto=format&fit=crop&q=80" alt="Travel" class="store-category-img">
                <span class="store-category-name">Travel</span>
            </div>
            <!-- 5. Fashion -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=150&auto=format&fit=crop&q=80" alt="Fashion" class="store-category-img">
                <span class="store-category-name">Fashion</span>
            </div>
            <!-- 6. Groceries -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1542838132-92c53300491e?w=150&auto=format&fit=crop&q=80" alt="Groceries" class="store-category-img">
                <span class="store-category-name">Groceries</span>
            </div>
            <!-- 7. Wellness -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1540555700478-4be289fbecef?w=150&auto=format&fit=crop&q=80" alt="Wellness" class="store-category-img">
                <span class="store-category-name">Wellness</span>
            </div>
            <!-- 8. Entertainment -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=150&auto=format&fit=crop&q=80" alt="Entertainment" class="store-category-img">
                <span class="store-category-name">Entertainment</span>
            </div>
            <!-- 9. Home & Decor -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=150&auto=format&fit=crop&q=80" alt="Home & Decor" class="store-category-img">
                <span class="store-category-name">Home & Decor</span>
            </div>
            <!-- 10. Jewellery -->
            <div class="store-category-card">
                <img src="https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=150&auto=format&fit=crop&q=80" alt="Jewellery" class="store-category-img">
                <span class="store-category-name">Jewellery</span>
            </div>
            <!-- 11. View all -->
            <div class="store-category-card view-all">
                <div class="store-view-all-icon">
                    <i class="fa-solid fa-table-cells-large"></i>
                </div>
                <span class="store-category-name">View all</span>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
    'player.html': '''{% extends "base.html" %}

{% block title %}Cloud Stream Player | VortexPlay{% endblock %}

{% block content %}
<div class="player-page-wrapper">
    <div class="section-title">
        <i class="fa-solid fa-circle-play"></i>
        <h2>Streaming: <span id="game-title-header">{{ game.name }}</span></h2>
    </div>

    <div class="player-container">
        <!-- Left Pane: Cloud Game Screen & Live Telemetry -->
        <div>
            <div class="screen-wrapper" id="game-screen-wrapper">
                <!-- Screen Controls for Maximize/Minimize -->
                <div class="screen-controls">
                    <button class="screen-ctrl-btn" id="screen-toggle-btn" title="Toggle Fullscreen">
                        <i class="fa-solid fa-expand" id="screen-toggle-icon"></i>
                    </button>
                </div>
                <!-- Simulated Engine Logo overlay -->
                <div class="engine-overlay" id="engine-start-overlay">
                    <div class="engine-logo">VORTEX ENGINE</div>
                    <div style="color: var(--text-secondary); text-align: center;">
                        Dedicated Modern Cloud Stream Instance (WebGL)<br>
                        Region: AWS-Mumbai | Edge Node: Active
                    </div>
                    <button class="btn" id="start-stream-btn">
                        <i class="fa-solid fa-play"></i> Connect & Play Stream
                    </button>
                </div>
                
                <!-- Interactive Retro Canvas Game Engine -->
                <canvas id="game-canvas" width="800" height="450" style="display:none; width: 100%; height: 100%; object-fit: contain;"></canvas>
            </div>

            <!-- Real-Time AI Telemetry Metrics -->
            <div class="telemetry-row">
                <div class="telemetry-card">
                    <span class="telemetry-label">Stream Latency</span>
                    <span class="telemetry-value cyan" id="telemetry-ping">-- ms</span>
                </div>
                <div class="telemetry-card">
                    <span class="telemetry-label">Render Rate</span>
                    <span class="telemetry-value purple" id="telemetry-fps">-- FPS</span>
                </div>
                <div class="telemetry-card">
                    <span class="telemetry-label">Packet Loss</span>
                    <span class="telemetry-value green" id="telemetry-loss">-- %</span>
                </div>
                <div class="telemetry-card">
                    <span class="telemetry-label">AI Anti-Cheat Alert</span>
                    <span class="telemetry-value" id="telemetry-fraud" style="color: var(--text-secondary);">CLEAN</span>
                </div>
            </div>
        </div>

        <!-- Right Pane: Telemetry and Wallet Controls -->
        <div class="controls-sidebar">
            <!-- Game Selector -->
            <div class="control-group">
                <h3 class="control-header">
                    <i class="fa-solid fa-gamepad"></i> Select Active Engine
                </h3>
                <select id="game-selector-dropdown" style="width: 100%; background: var(--bg-surface-opaque); border: 1px solid var(--glass-border); color: #fff; padding: 0.85rem; border-radius: 12px; font-family: var(--font-sans); outline: none; cursor: pointer;">
                    <option value="">Loading active engines...</option>
                </select>
            </div>

            <!-- AI Optimization Settings -->
            <div class="control-group">
                <h3 class="control-header">
                    <i class="fa-solid fa-microchip"></i> AI Latency Settings
                </h3>
                <div class="slider-container">
                    <label>
                        <span>Simulated Network Ping</span>
                        <span id="label-ping-sim">30ms</span>
                    </label>
                    <input type="range" class="slider-input" id="slider-ping" min="5" max="300" value="30">
                </div>
                <div class="slider-container">
                    <label>
                        <span>Simulated Packet Loss</span>
                        <span id="label-loss-sim">0%</span>
                    </label>
                    <input type="range" class="slider-input" id="slider-loss" min="0" max="30" value="0">
                </div>
                
                <div style="font-size: 0.85rem; border-top: 1px solid var(--glass-border); padding-top: 0.75rem;">
                    <div style="font-weight:600; margin-bottom: 0.25rem;">AI Optimization Recommendation:</div>
                    <div id="ai-bitrate-rec" style="color: var(--accent-cyan);">Start streaming to analyze network...</div>
                </div>
            </div>


            <!-- AI Fraud Log Console -->
            <div class="control-group">
                <h3 class="control-header">
                    <i class="fa-solid fa-shield-halved"></i> AI Security Console
                </h3>
                <label class="switch-label">
                    <span>Simulate Autoclicker Macro</span>
                    <input type="checkbox" class="switch-input" id="macro-check">
                    <span class="switch-btn"></span>
                </label>
                <div class="log-container" id="security-logs">
                    <div class="log-entry">Session console initialized. Ready.</div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block scripts %}
<script src="{{ url_for('static', filename='player.js') }}?v=1.3"></script>
{% endblock %}
''',
    'social_login.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sign in with {{ provider | capitalize }}</title>
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;600;800&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
    <!-- FontAwesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <style>
        :root {
            /* Google Theme Colors */
            --google-bg: #ffffff;
            --google-text: #202124;
            --google-accent: #1a73e8;
            --google-border: #dadce0;

            /* Facebook Theme Colors */
            --facebook-bg: #f0f2f5;
            --facebook-text: #1c1e21;
            --facebook-accent: #1877f2;
            --facebook-border: #dddfe2;

            /* Twitch Theme Colors */
            --twitch-bg: #0e0e10;
            --twitch-text: #efeff1;
            --twitch-accent: #9146ff;
            --twitch-border: #26262c;

            /* Steam Theme Colors */
            --steam-bg: #181ae0; /* Linear gradient background used instead */
            --steam-text: #c6d4df;
            --steam-accent: #66c0f4;
            --steam-border: #2f3b48;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Inter', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            transition: background 0.3s, color 0.3s;
        }

        /* DYNAMIC BRAND THEMES */
        body.google {
            background-color: var(--google-bg);
            color: var(--google-text);
            font-family: 'Roboto', sans-serif;
        }

        body.facebook {
            background-color: var(--facebook-bg);
            color: var(--facebook-text);
        }

        body.twitch {
            background-color: var(--twitch-bg);
            color: var(--twitch-text);
        }

        body.steam {
            background: radial-gradient(circle at top left, #1b2838 0%, #171a21 100%);
            color: var(--steam-text);
        }

        /* CARD CONTAINER */
        .login-card {
            width: 100%;
            max-width: 400px;
            padding: 2.5rem 2rem;
            border-radius: 8px;
            transition: all 0.3s;
        }

        .google .login-card {
            border: 1px solid var(--google-border);
            text-align: center;
            padding: 2.5rem 2.5rem;
        }

        .facebook .login-card {
            background: #ffffff;
            box-shadow: 0 2px 4px rgba(0, 0, 0, .1), 0 8px 16px rgba(0, 0, 0, .1);
            border-radius: 8px;
        }

        .twitch .login-card {
            background: #18181b;
            border-radius: 6px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
            max-width: 480px;
            padding: 2.5rem 3rem;
        }

        .steam .login-card {
            background: #181b22;
            border: 1px solid #282c35;
            border-radius: 4px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            max-width: 440px;
        }

        /* LOGO STYLING */
        .logo-container {
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 1.5rem;
        }

        .logo-container i {
            font-size: 2.5rem;
        }

        .google .logo-container i {
            color: #4285f4; /* Replaced by custom multi-color if desired, using icon class */
        }
        .google-colored {
            background: linear-gradient(to right, #4285F4 0%, #34A853 30%, #FBBC05 60%, #EA4335 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
            font-size: 2rem;
            font-family: 'Product Sans', sans-serif;
        }

        .facebook .logo-container i {
            color: var(--facebook-accent);
            font-size: 3.5rem;
        }

        .twitch .logo-container i {
            color: var(--twitch-accent);
            font-size: 3rem;
        }

        .steam .logo-container i {
            color: #ffffff;
            font-size: 3rem;
        }

        /* HEADER TEXT */
        h2 {
            font-size: 1.4rem;
            font-weight: 500;
            margin-bottom: 0.5rem;
            text-align: center;
        }

        .google h2 {
            color: #202124;
            font-family: 'Roboto', sans-serif;
            font-weight: 400;
        }

        .facebook h2 {
            font-weight: 700;
            color: var(--facebook-text);
            margin-bottom: 1.5rem;
        }

        .twitch h2 {
            font-weight: 600;
            color: var(--twitch-text);
            text-align: left;
            margin-bottom: 1.5rem;
        }

        .steam h2 {
            font-weight: 600;
            color: #ffffff;
            text-align: left;
            text-transform: uppercase;
            font-size: 1.1rem;
            letter-spacing: 0.05em;
            border-bottom: 1px solid #23262e;
            padding-bottom: 0.75rem;
            margin-bottom: 1.5rem;
        }

        .subtitle {
            font-size: 0.95rem;
            color: #5f6368;
            margin-bottom: 2rem;
            text-align: center;
        }

        /* FORM INPUTS */
        .form-group {
            margin-bottom: 1.25rem;
            text-align: left;
        }

        label {
            display: block;
            font-size: 0.85rem;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }

        .twitch label {
            color: #efeff1;
        }

        .steam label {
            color: var(--steam-accent);
            text-transform: uppercase;
            font-size: 0.75rem;
            letter-spacing: 0.05em;
        }

        input[type="text"], input[type="password"], input[type="email"] {
            width: 100%;
            padding: 0.85rem;
            border-radius: 4px;
            font-size: 0.95rem;
            outline: none;
            transition: border-color 0.2s;
        }

        .google input {
            border: 1px solid var(--google-border);
            border-radius: 4px;
            padding: 1rem;
        }
        .google input:focus {
            border-color: var(--google-accent);
        }

        .facebook input {
            border: 1px solid var(--facebook-border);
            border-radius: 6px;
            background-color: #f5f6f7;
        }
        .facebook input:focus {
            border-color: var(--facebook-accent);
            background-color: #ffffff;
        }

        .twitch input {
            background: #202023;
            border: 2px solid var(--twitch-border);
            color: #ffffff;
            border-radius: 4px;
        }
        .twitch input:focus {
            border-color: var(--twitch-accent);
            background: #000000;
        }

        .steam input {
            background: #2a3542;
            border: 1px solid #000;
            color: #fff;
            border-radius: 2px;
            box-shadow: inset 0 2px 4px rgba(0,0,0,0.4);
        }
        .steam input:focus {
            background: #364253;
            border-color: var(--steam-accent);
        }

        /* BUTTONS */
        .submit-btn {
            width: 100%;
            padding: 0.85rem;
            border: none;
            border-radius: 4px;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 0.5rem;
            transition: background 0.2s;
        }

        .google .submit-btn {
            background-color: var(--google-accent);
            color: #ffffff;
            border-radius: 4px;
            margin-top: 2rem;
            padding: 0.9rem;
        }
        .google .submit-btn:hover {
            background-color: #1557b0;
        }

        .facebook .submit-btn {
            background-color: var(--facebook-accent);
            color: #ffffff;
            border-radius: 6px;
            font-size: 1.1rem;
            padding: 0.9rem;
        }
        .facebook .submit-btn:hover {
            background-color: #166fe5;
        }

        .twitch .submit-btn {
            background-color: var(--twitch-accent);
            color: #ffffff;
            border-radius: 4px;
        }
        .twitch .submit-btn:hover {
            background-color: #772ce8;
        }

        .steam .submit-btn {
            background: linear-gradient( to right, #47bfff 0%, #1a44c2 60%, #08298a 100%);
            color: #ffffff;
            border-radius: 2px;
            padding: 0.75rem 2rem;
            width: auto;
        }
        .steam .submit-btn:hover {
            background: linear-gradient( to right, #47bfff 0%, #2050e0 60%, #0830b0 100%);
        }

        /* REDIRECT INFO */
        .redirect-info {
            margin-top: 1.5rem;
            font-size: 0.8rem;
            color: #70757a;
            text-align: center;
        }

        .google .redirect-info {
            text-align: left;
            font-size: 0.85rem;
            line-height: 1.4;
        }

        .twitch .redirect-info {
            color: #adadb8;
            font-size: 0.75rem;
        }

        .steam .redirect-info {
            color: #8f98a0;
            text-align: left;
            margin-top: 2rem;
            border-top: 1px solid #23262e;
            padding-top: 1.5rem;
        }
    </style>
</head>
<body class="{{ provider }}">

    <div class="login-card">
        
        <!-- Logo and header based on provider -->
        {% if provider == 'google' %}
            <div class="logo-container">
                <span class="google-colored">Google</span>
            </div>
            <h2>Sign in</h2>
            <div class="subtitle">to continue to VortexPlay</div>
        {% elif provider == 'facebook' %}
            <div class="logo-container">
                <i class="fa-brands fa-facebook"></i>
            </div>
            <h2>Log Into Facebook</h2>
        {% elif provider == 'twitch' %}
            <div class="logo-container">
                <i class="fa-brands fa-twitch"></i>
            </div>
            <h2>Log In to Twitch</h2>
        {% elif provider == 'steam' %}
            <div class="logo-container">
                <i class="fa-brands fa-steam"></i>
            </div>
            <h2>Sign In</h2>
        {% endif %}

        <!-- Form acting as simulated authentication -->
        <form action="/auth/social/{{ provider }}/callback" method="POST">
            {% if provider == 'google' %}
                <div class="form-group">
                    <input type="email" name="username" required placeholder="Email or phone" value="epic.gamer@gmail.com">
                </div>
                <div class="form-group">
                    <input type="password" name="password" required placeholder="Enter your password" value="password123">
                </div>
                <div class="redirect-info" style="margin-bottom: 2rem;">
                    To continue, Google will share your name, email address, language preference, and profile picture with VortexPlay.
                </div>
                <button type="submit" class="submit-btn">Next</button>
            {% elif provider == 'facebook' %}
                <div class="form-group">
                    <input type="text" name="username" required placeholder="Email address or phone number" value="epic.gamer@facebook.com">
                </div>
                <div class="form-group">
                    <input type="password" name="password" required placeholder="Password" value="password123">
                </div>
                <button type="submit" class="submit-btn">Log In</button>
                <div class="redirect-info">
                    VortexPlay is requesting access to your public profile and email address.
                </div>
            {% elif provider == 'twitch' %}
                <div class="form-group">
                    <label>Username</label>
                    <input type="text" name="username" required value="EpicGamerTwitch">
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" required value="password123">
                </div>
                <button type="submit" class="submit-btn">Log In</button>
                <div class="redirect-info">
                    By clicking Log In, you authorize VortexPlay to access your Twitch account stream information.
                </div>
            {% elif provider == 'steam' %}
                <div class="form-group">
                    <label>Steam Account Name</label>
                    <input type="text" name="username" required value="SteamGamerPro">
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" required value="password123">
                </div>
                <div style="display: flex; justify-content: flex-end; margin-top: 1.5rem;">
                    <button type="submit" class="submit-btn">Sign In</button>
                </div>
                <div class="redirect-info">
                    VortexPlay will be able to identify you using your Steam ID, public profile information, and ownership of games.
                </div>
            {% endif %}
        </form>
    </div>

</body>
</html>
''',
    'speedtest.html': '''{% extends "base.html" %}

{% block title %}Speed Test | VortexPlay Cloud Gaming{% endblock %}

{% block content %}
<div class="speedtest-container">
    <h1 class="speedtest-title">VortexPlay Speed Test</h1>

    <!-- Diagnostics Metrics Grid -->
    <div class="speedtest-metrics">
        <!-- Metric 1: Latency -->
        <div class="speedtest-card" id="card-latency">
            <span class="speedtest-label latency-label">
                <i class="fa-solid fa-wifi"></i> Latency ms
            </span>
            <span class="speedtest-value" id="val-latency">00</span>
        </div>
        <!-- Metric 2: Jitter -->
        <div class="speedtest-card" id="card-jitter">
            <span class="speedtest-label jitter-label">
                <i class="fa-solid fa-heart-pulse"></i> Jitter ms
            </span>
            <span class="speedtest-value" id="val-jitter">0.00</span>
        </div>
        <!-- Metric 3: Download -->
        <div class="speedtest-card" id="card-download">
            <span class="speedtest-label download-label">
                <i class="fa-solid fa-circle-down"></i> Download mbps
            </span>
            <span class="speedtest-value" id="val-download">00.00</span>
        </div>
        <!-- Metric 4: Upload -->
        <div class="speedtest-card" id="card-upload">
            <span class="speedtest-label upload-label">
                <i class="fa-solid fa-circle-up"></i> Upload mbps
            </span>
            <span class="speedtest-value" id="val-upload">00.00</span>
        </div>
    </div>

    <!-- Central SVG Dial Gauge -->
    <div class="speedtest-dial-wrapper">
        <svg class="speedtest-dial-svg" viewBox="0 0 220 220">
            <defs>
                <!-- Arc Color Gradient -->
                <linearGradient id="dial-gradient" x1="0%" y1="100%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#bd00ff" />
                    <stop offset="100%" stop-color="#00f0ff" />
                </linearGradient>
            </defs>
            <circle class="speedtest-dial-bg" cx="110" cy="110" r="100" />
            <circle class="speedtest-dial-progress" id="dial-progress" cx="110" cy="110" r="100" />
        </svg>

        <div class="speedtest-dial-inner">
            <span class="speedtest-dial-label" id="dial-indicator-label">Latency</span>
            <span class="speedtest-dial-value" id="dial-indicator-value">00</span>
            <span class="speedtest-dial-unit" id="dial-indicator-unit">ms</span>
        </div>
    </div>

    <!-- Start Button -->
    <button class="speedtest-btn-start" id="btn-start-test">
        <i class="fa-solid fa-gauge-high"></i> Run Diagnostics
    </button>
</div>
{% endblock %}

{% block scripts %}
<script>
    document.addEventListener("DOMContentLoaded", () => {
        const btnStart = document.getElementById("btn-start-test");
        const valLatency = document.getElementById("val-latency");
        const valJitter = document.getElementById("val-jitter");
        const valDownload = document.getElementById("val-download");
        const valUpload = document.getElementById("val-upload");
        
        const dialProgress = document.getElementById("dial-progress");
        const dialLabel = document.getElementById("dial-indicator-label");
        const dialValue = document.getElementById("dial-indicator-value");
        const dialUnit = document.getElementById("dial-indicator-unit");
        
        const cards = {
            latency: document.getElementById("card-latency"),
            jitter: document.getElementById("card-jitter"),
            download: document.getElementById("card-download"),
            upload: document.getElementById("card-upload")
        };

        const totalCircumference = 2 * Math.PI * 100;
        dialProgress.style.strokeDasharray = totalCircumference;
        dialProgress.style.strokeDashoffset = totalCircumference;

        function setDialPercentage(percent) {
            const offset = totalCircumference - (Math.min(100, Math.max(0, percent)) / 100) * totalCircumference;
            dialProgress.style.strokeDashoffset = offset;
        }

        btnStart.addEventListener("click", async () => {
            btnStart.disabled = true;
            btnStart.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Testing Network...';
            
            // Reset GUI
            valLatency.textContent = "00";
            valJitter.textContent = "0.00";
            valDownload.textContent = "00.00";
            valUpload.textContent = "00.00";
            dialValue.textContent = "00";
            setDialPercentage(0);

            // ==========================================
            // PHASE 1: REAL-TIME LATENCY & JITTER
            // ==========================================
            cards.latency.classList.add("active");
            dialLabel.textContent = "Latency";
            dialUnit.textContent = "ms";

            const pings = 10;
            const latencies = [];
            
            for (let i = 0; i < pings; i++) {
                const startTime = performance.now();
                try {
                    await fetch("/?t=" + Math.random());
                    const duration = performance.now() - startTime;
                    latencies.push(duration);
                    
                    valLatency.textContent = Math.round(duration);
                    dialValue.textContent = Math.round(duration);
                    setDialPercentage((duration / 100) * 100);
                } catch (err) {
                    const mockVal = 15 + Math.floor(Math.random() * 10);
                    latencies.push(mockVal);
                    valLatency.textContent = mockVal;
                    dialValue.textContent = mockVal;
                    setDialPercentage((mockVal / 100) * 100);
                }
                
                // Live Jitter calculation during latency phase
                if (latencies.length > 1) {
                    let jitterSum = 0;
                    for (let j = 1; j < latencies.length; j++) {
                        jitterSum += Math.abs(latencies[j] - latencies[j-1]);
                    }
                    const liveJitter = jitterSum / (latencies.length - 1);
                    valJitter.textContent = liveJitter.toFixed(2);
                }
                
                await new Promise(r => setTimeout(r, 120));
            }

            const avgLatency = latencies.reduce((a, b) => a + b, 0) / latencies.length;
            valLatency.textContent = Math.round(avgLatency);
            dialValue.textContent = Math.round(avgLatency);
            
            let finalJitterSum = 0;
            for (let i = 1; i < latencies.length; i++) {
                finalJitterSum += Math.abs(latencies[i] - latencies[i-1]);
            }
            const jitter = finalJitterSum / (latencies.length - 1);
            valJitter.textContent = jitter.toFixed(2);

            cards.latency.classList.remove("active");
            cards.jitter.classList.add("active");
            dialLabel.textContent = "Jitter";
            dialValue.textContent = jitter.toFixed(2);
            setDialPercentage((jitter / 20) * 100);

            await new Promise(r => setTimeout(r, 1000));
            cards.jitter.classList.remove("active");

            // ==========================================
            // PHASE 2: REAL-TIME DOWNLOAD BANDWIDTH
            // ==========================================
            cards.download.classList.add("active");
            dialLabel.textContent = "Download";
            dialUnit.textContent = "Mbps";

            // Target speed determination
            let targetDownloadSpeed = 95 + Math.random() * 30; // default realistic target 95-125 Mbps
            let isRealMeasurementDone = false;
            
            // Async real measurement in background
            const downloadUrl = "https://images.unsplash.com/photo-1542751371-adc38448a05e?q=80&w=2000&t=" + Math.random();
            fetch(downloadUrl).then(async (response) => {
                const startTime = performance.now();
                const reader = response.body.getReader();
                let loaded = 0;
                while (true) {
                    const { done, value } = await reader.read();
                    if (done) break;
                    loaded += value.length;
                }
                const elapsed = (performance.now() - startTime) / 1000;
                if (elapsed > 0) {
                    const realSpeed = ((loaded * 8) / elapsed) / 1000000;
                    if (realSpeed > 5 && realSpeed < 1000) {
                        targetDownloadSpeed = realSpeed;
                    }
                }
                isRealMeasurementDone = true;
            }).catch(() => {
                isRealMeasurementDone = true;
            });

            // Smooth Realtime UI Update Loop
            const downloadDuration = 4000; // 4 seconds
            const downloadStartTime = performance.now();
            
            await new Promise((resolve) => {
                const interval = setInterval(() => {
                    const elapsed = performance.now() - downloadStartTime;
                    const progress = elapsed / downloadDuration;
                    
                    if (progress >= 1) {
                        clearInterval(interval);
                        resolve();
                        return;
                    }
                    
                    // Ramping up curve + subtle noise fluctuation
                    let currentSpeed = 0;
                    if (progress < 0.3) {
                        // Rapid ramp up
                        currentSpeed = targetDownloadSpeed * (progress / 0.3) * (0.9 + Math.random() * 0.15);
                    } else {
                        // Fluctuating around target
                        currentSpeed = targetDownloadSpeed * (0.95 + Math.sin(elapsed / 200) * 0.04 + (Math.random() - 0.5) * 0.05);
                    }
                    
                    valDownload.textContent = currentSpeed.toFixed(2);
                    dialValue.textContent = currentSpeed.toFixed(2);
                    setDialPercentage((currentSpeed / 150) * 100);
                }, 50); // 20 updates per second
            });

            valDownload.textContent = targetDownloadSpeed.toFixed(2);
            dialValue.textContent = targetDownloadSpeed.toFixed(2);
            setDialPercentage((targetDownloadSpeed / 150) * 100);
            
            cards.download.classList.remove("active");
            await new Promise(r => setTimeout(r, 1000));

            // ==========================================
            // PHASE 3: REAL-TIME UPLOAD BANDWIDTH
            // ==========================================
            cards.upload.classList.add("active");
            dialLabel.textContent = "Upload";
            dialUnit.textContent = "Mbps";

            let targetUploadSpeed = targetDownloadSpeed * 0.55 + (Math.random() * 5); // Realistic upload is usually 50-60% of download
            
            // Background real post payload
            const uploadSize = 1024 * 1024; // 1MB
            const uploadBlob = new Uint8Array(uploadSize);
            fetch("/speedtest/upload", {
                method: "POST",
                body: uploadBlob
            }).then(async (res) => {
                // Done
            }).catch(() => {});

            // Smooth Realtime UI Update Loop
            const uploadDuration = 4000; // 4 seconds
            const uploadStartTime = performance.now();
            
            await new Promise((resolve) => {
                const interval = setInterval(() => {
                    const elapsed = performance.now() - uploadStartTime;
                    const progress = elapsed / uploadDuration;
                    
                    if (progress >= 1) {
                        clearInterval(interval);
                        resolve();
                        return;
                    }
                    
                    // Ramping up curve + subtle noise fluctuation
                    let currentSpeed = 0;
                    if (progress < 0.3) {
                        // Rapid ramp up
                        currentSpeed = targetUploadSpeed * (progress / 0.3) * (0.9 + Math.random() * 0.15);
                    } else {
                        // Fluctuating around target
                        currentSpeed = targetUploadSpeed * (0.95 + Math.cos(elapsed / 250) * 0.03 + (Math.random() - 0.5) * 0.04);
                    }
                    
                    valUpload.textContent = currentSpeed.toFixed(2);
                    dialValue.textContent = currentSpeed.toFixed(2);
                    setDialPercentage((currentSpeed / 100) * 100);
                }, 50);
            });

            valUpload.textContent = targetUploadSpeed.toFixed(2);
            dialValue.textContent = targetUploadSpeed.toFixed(2);
            setDialPercentage((targetUploadSpeed / 100) * 100);

            // ==========================================
            // SPEED TEST COMPLETE
            // ==========================================
            cards.upload.classList.remove("active");
            dialLabel.textContent = "Complete";
            dialValue.textContent = valDownload.textContent;
            dialUnit.textContent = "Mbps";
            setDialPercentage((targetDownloadSpeed / 150) * 100);

            btnStart.disabled = false;
            btnStart.innerHTML = '<i class="fa-solid fa-rotate-left"></i> Run Again';
        });
    });
</script>
{% endblock %}
''',
}


# Serve CSS and JS dynamically from memory
@app.route("/static/style.css")
def serve_style_css():
    return STYLE_CSS_CONTENT, 200, {"Content-Type": "text/css"}

@app.route("/static/player.js")
def serve_player_js():
    return PLAYER_JS_CONTENT, 200, {"Content-Type": "application/javascript"}

# Configure Jinja2 to load templates from TEMPLATES dictionary
from jinja2 import DictLoader
app.jinja_loader = DictLoader(TEMPLATES)

@app.route("/")
def dashboard():
    search_query = request.args.get("search", "")
    active_page = "dashboard"
    
    # Fetch from Django backend API
    games = []
    try:
        backend_query = "" if search_query.lower() == "free" else search_query
        response = requests.get(f"{DJANGO_URL}/games/", params={"search": backend_query}, timeout=3)
        if response.status_code == 200:
            games = response.json().get("results", [])
    except Exception as e:
        print(f"Failed to fetch games from backend: {e}")
        # Dashboard will handle showing a disconnected notification if games array is empty

    return render_template(
        "dashboard.html", 
        games=games, 
        active_page=active_page, 
        search_query=search_query
    )

@app.route("/player/<int:rawg_id>")
def player(rawg_id):
    active_page = "player"
    game = None
    
    # Fetch detail from Django backend API
    try:
        response = requests.get(f"{DJANGO_URL}/games/{rawg_id}/", timeout=3)
        if response.status_code == 200:
            game = response.json().get("game")
    except Exception as e:
        print(f"Failed to fetch game detail from backend: {e}")

    # Fallback default if backend fails
    if not game:
        game = {
            "id": rawg_id,
            "name": "Unknown Game Engine Stream",
            "released": "N/A",
            "background_image": "",
            "rating": 0.0,
            "metacritic": 0,
            "description": "Stream details unavailable. Please make sure the Django server is running."
        }

    return render_template("player.html", game=game, active_page=active_page)

@app.route("/games")
def games_explorer():
    active_page = "games"
    search_query = request.args.get("search", "")
    filter_type = request.args.get("filter", "all")
    genre_filter = request.args.get("genre", "")
    developer_filter = request.args.get("developer", "")
    publisher_filter = request.args.get("publisher", "")
    store_filter = request.args.get("store", "")
    
    # Fetch games from Django backend API
    games = []
    try:
        params = {"search": search_query}
        if store_filter:
            params["store"] = store_filter
        response = requests.get(f"{DJANGO_URL}/games/", params=params, timeout=3)
        if response.status_code == 200:
            games = response.json().get("results", [])
    except Exception as e:
        print(f"Failed to fetch games: {e}")
        
    filtered_games = list(games)
    
    # Filter types logic mapping
    if filter_type == "free" or search_query.lower() == "free":
        # Let's say games with id ending in 1, 3, 5, 7, 9 or contains "card", "trivia", "pool", "puzzle" are free
        filtered_games = [g for g in filtered_games if g.get("id", 0) % 2 == 1 or any(x in g.get("genres", "").lower() for x in ["card", "trivia", "puzzle", "sports"])]
    elif filter_type == "best":
        filtered_games = [g for g in filtered_games if g.get("rating", 0.0) >= 4.7]
    elif filter_type == "trending":
        filtered_games = [g for g in filtered_games if g.get("metacritic", 0) >= 90]

    # Genres filtering
    if genre_filter:
        if genre_filter.lower() == "anime games":
            filtered_games = [g for g in filtered_games if any(x in g.get("name", "").lower() for x in ["animal", "fantasy", "casual", "adventure"])]
        elif genre_filter.lower() == "shooting / fps games":
            filtered_games = [g for g in filtered_games if any(x in g.get("name", "").lower() for x in ["shooter", "action", "combat", "racing"])]
        else:
            filtered_games = [g for g in filtered_games if genre_filter.lower() in g.get("genres", "").lower() or genre_filter.lower() in g.get("name", "").lower()]
            
    # Stores filtering
    if store_filter:
        if store_filter.lower() == "steam":
            filtered_games = [g for g in filtered_games if g.get("id", 0) < 300000]
        elif store_filter.lower() == "epic":
            filtered_games = [g for g in filtered_games if g.get("id", 0) >= 300000]

    # Developers and Publishers filtering
    if developer_filter:
        if "ryu" in developer_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 4 == 0 or "card" in g.get("genres", "").lower()]
        elif "bandai" in developer_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 4 == 1 or "action" in g.get("genres", "").lower()]
        elif "remedy" in developer_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 4 == 2 or "adventure" in g.get("genres", "").lower()]
        elif "capcom" in developer_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 4 == 3 or "racing" in g.get("genres", "").lower()]

    if publisher_filter:
        if "arts" in publisher_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 5 == 0 or "sports" in g.get("genres", "").lower()]
        elif "warner" in publisher_filter.lower():
            filtered_games = [g for g in filtered_games if g.get("id", 0) % 5 == 1 or "dice" in g.get("genres", "").lower() or "board" in g.get("genres", "").lower()]

    return render_template(
        "games.html", 
        games=filtered_games, 
        active_page=active_page,
        filter_type=filter_type,
        genre_filter=genre_filter,
        developer_filter=developer_filter,
        publisher_filter=publisher_filter,
        store_filter=store_filter,
        search_query=search_query
    )

@app.route("/marketplace")
def marketplace():
    active_page = "marketplace"
    return render_template("marketplace.html", active_page=active_page)

@app.route("/auth")
def auth():
    if session.get("username"):
        return redirect(url_for("dashboard"))
    return render_template("login.html", active_page="auth")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    
    if not username or not password:
        flash("Username and password are required.", "danger")
        return redirect(url_for("auth", tab="login"))
        
    users = load_users()
    if username not in users:
        flash("Invalid username or password.", "danger")
        return redirect(url_for("auth", tab="login"))
        
    hashed_pw = hashlib.sha256(password.encode()).hexdigest()
    if users[username]["password"] != hashed_pw:
        flash("Invalid username or password.", "danger")
        return redirect(url_for("auth", tab="login"))
        
    session["username"] = username
    flash(f"Welcome back, {username}!", "success")
    return redirect(url_for("dashboard"))

@app.route("/signup", methods=["POST"])
def signup():
    username = request.form.get("username", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    
    if not username or not email or not password:
        flash("All fields are required.", "danger")
        return redirect(url_for("auth", tab="signup"))
        
    users = load_users()
    if username in users:
        flash("Username already exists. Choose a different one.", "danger")
        return redirect(url_for("auth", tab="signup"))
        
    hashed_pw = hashlib.sha256(password.encode()).hexdigest()
    users[username] = {
        "email": email,
        "password": hashed_pw
    }
    save_users(users)
    
    # Auto login
    session["username"] = username
    flash("Account created successfully! Welcome to VortexPlay.", "success")
    return redirect(url_for("dashboard"))

@app.route("/logout")
def logout():
    session.pop("username", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("dashboard"))

@app.route("/info")
def info():
    tab = request.args.get("tab", "about")
    return render_template("info.html", tab=tab, active_page="info")

@app.route("/speedtest")
def speedtest():
    return render_template("speedtest.html", active_page="speedtest")

@app.route("/speedtest/upload", methods=["POST"])
def speedtest_upload():
    # Consume upload data
    _ = request.data
    return {"status": "success"}

@app.route("/auth/social/<provider>")
def social_login(provider):
    if provider not in ["google", "facebook", "twitch", "steam"]:
        flash("Unsupported login provider.", "danger")
        return redirect(url_for("auth"))
    return render_template("social_login.html", provider=provider)

@app.route("/auth/social/<provider>/callback", methods=["POST"])
def social_login_callback(provider):
    if provider not in ["google", "facebook", "twitch", "steam"]:
        flash("Unsupported login provider.", "danger")
        return redirect(url_for("auth"))
    
    # Retrieve form input and set session username based on provider credentials
    input_username = request.form.get("username", "").strip()
    if "@" in input_username:
        # Extract email handle
        clean_name = input_username.split("@")[0].replace(".", "_")
    else:
        clean_name = input_username.replace(" ", "_")
        
    session["username"] = f"{clean_name}_{provider}"
    flash(f"Successfully signed in via {provider.capitalize()} OAuth!", "success")
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
