# VoiceCV

Build an English CV by speaking in English or Urdu, editing the generated fields, and saving the preview as a PDF from the browser's print dialog.

## Run locally

```sh
npm install
npm run dev
```

Use a recent Chrome on Android or Safari on iPhone and allow microphone access for voice input. Speech-recognition and Urdu language support vary by browser/device. The site must be opened over HTTPS for microphone access; a phone may not be able to use the computer's local development address. If voice recognition is unavailable, use the phone keyboard's microphone to dictate into a CV field.

## Urdu translation and privacy

Urdu speech-recognition results are translated to English in a Web Worker on the device with Transformers.js and the quantized `fintutto/opus-mt-ur-en` model (Apache-2.0). The model files are downloaded from Hugging Face the first time Urdu translation is used (about 145 MB); after that, the browser can reuse its cached copy. Transcript text is not sent to a translation API. Voice recognition is provided by the browser and may use that browser's speech service. Original Urdu text remains in the CV field if translation fails, and fields can always be edited manually.
