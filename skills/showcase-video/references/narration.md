# Narration

Use supplied recordings, an installed voice or an authorized speech service. If the requested option is unavailable, flag the limitation before substituting another provider. When no suitable voice is available, deliver a captioned cut and note the missing narration.

For a speech service, use its existing secure authentication method. Keep credentials out of commands, browser code, files and traces. Send only the reviewed lines and delivery directions. Avoid automatic paid retries.

Try one short line with a product name. Check pronunciation and wording against the script. Keep the same voice and pace across scenes. If a line runs long, shorten it or give the result more screen time. Keep the original spelling in captions when using phonetic spellings for speech.

For the assembly helper, export each take as a WAV alongside its matching clip, such as `request.wav` for `request.webm`.

## Optional examples

- **Offline** — With eSpeak NG installed, render a Spanish line using `espeak-ng -v es -s 155 -f request.txt -w request.wav`.
- **Hosted** — If the user wants a cloud voice and has no provider preference, consider [OpenAI’s Realtime API](https://developers.openai.com/api/docs/guides/realtime-conversations). Request a verbatim reading per scene and check the complete take for paraphrases.
