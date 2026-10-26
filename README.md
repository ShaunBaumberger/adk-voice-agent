# Voice agent (Google ADK + Gemini Live)

A [Google ADK](https://google.github.io/adk-docs/) voice assistant that uses ADK bidi-streaming with the Live model `gemini-3.8-live`. You talk to it over a persistent two-way connection, it answers out loud, and you can interrupt it mid-sentence. It can use Google Search for current information.

## Run it

Put this folder inside a project folder that has a Python environment with `google-adk` installed, then:

```bash
cp voice_agent/.env.example voice_agent/.env   # then add your Gemini API key
adk web .
```

Open http://127.0.0.1:8000, pick **voice_agent**, and click the phone icon to start a voice conversation. Your browser will ask for microphone access.

## What to look at

The Events list shows the conversation as it streamed:

- `inputTranscription`: what you said, written down
- `outputTranscription`: what the agent said, written down
- `voiceActivity` (`ACTIVITY_START` / `ACTIVITY_END`): when Gemini detected you speaking
- **Interrupted**: the agent stopped talking because you started speaking
