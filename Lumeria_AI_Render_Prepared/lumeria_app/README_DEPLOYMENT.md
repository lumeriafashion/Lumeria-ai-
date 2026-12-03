# Lumeria AI – Render deployment preparation

This repository is the Reflex application in `file_execution/`.

## Current release posture

- This is an MVP demonstration, not a production marketplace.
- The outfit upload flow currently analyses dominant image colours/palette and ranks sample catalogue items. It does not yet provide verified full-garment computer vision or exact-product recognition.
- The catalogue is sample data. Sample brand names/products are not evidence of commercial partnerships.
- Checkout is explicitly demo-only. It does not collect payment card data and does not process payments.
- The unauthenticated `/admin` route has been removed from the public route table and navigation until authentication and persistent data storage are implemented.
- Uploads are limited to 5 MB and JPG/JPEG/PNG/WEBP extensions.

## Secrets

Do not commit `.env` files or API keys. Configure any required credentials in the Render service's Environment settings. Rotate any key that may previously have been committed to a public repository.

## Runtime

- Python: 3.11 (recommended baseline; confirm against the selected Reflex version during Render build).
- Dependencies: `requirements.txt`.
- Reflex app config: `rxconfig.py`.

The Render service start/build commands must be finalised with the Render integration and verified against the current Reflex deployment topology before going live. Do not publish a QR code until a stable HTTPS production URL is live and tested.
