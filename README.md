# UGO Core
A minimal local-first permission and verification engine for a future Windows desktop assistant. This prototype runs only against an in-memory adapter; it does not control Windows, call an AI model, access files, or execute arbitrary commands. Python 3.11+, standard library only.

Run `python -m unittest discover -v` from this directory. The engine separates planning, authorization, execution and verification; denied actions never reach the adapter. A trusted UI must supply approval in a future integration. No OS or LLM integration is included.

License: Apache-2.0. Early-stage prototype; no adoption or performance claims.
