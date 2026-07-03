# Music Platform Frontend

React + TypeScript + Vite frontend for the music platform.

## Setup

### Prerequisites
- Node.js 18+
- npm or yarn

### Installation

```bash
cd frontend
npm install
```

### Environment Variables

Create a `.env.local` file:

```
VITE_API_URL=http://localhost:8000
```

### Development Server

```bash
npm run dev
```

Server runs at: `http://localhost:5173`

### Build for Production

```bash
npm run build
```

## Project Structure

```
frontend/
├── src/
│   ├── components/       # React components
│   ├── pages/            # Page components
│   ├── hooks/            # Custom React hooks
│   ├── services/         # API service calls
│   ├── styles/           # Global styles
│   ├── App.tsx           # Main app component
│   └── main.tsx          # Entry point
├── public/               # Static assets
├── index.html
├── tsconfig.json
└── vite.config.ts
```

## Features

- 📤 Music upload form
- 🎵 Audio player with controls
- 📊 Statistics dashboard with graphs
- 👍 Like/Dislike system
- 💬 Comment section
- 📱 Responsive design
