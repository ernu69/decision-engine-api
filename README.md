\# Decision Engine API (v1)



\## Overview

Decision Engine API is a lightweight, deterministic decision system exposed as a JSON API.

It evaluates the quality and validity of input data and returns a clear decision:



\- \*\*TAK\*\* – data can be used

\- \*\*NIE\*\* – data should be rejected



Along with the decision, the API returns a \*\*score\*\*, \*\*error explanations\*\*, and a \*\*timestamp\*\*.

The system is designed as a \*\*decision gate\*\* that can be integrated into larger systems

before analytics, reporting, automation, or compliance checks.



---



\## API Endpoint



\*\*POST /decision\*\*



The API accepts input data as JSON and responds with a structured decision result.



---



\## Request Format



```json

{

&nbsp; "country": "Poland",

&nbsp; "fuel": "PB95",

&nbsp; "price": 6.45,

&nbsp; "date": "2026-02-06"

}

Fields

country – country name (string)



fuel – fuel type (string)



price – numeric price value



date – date in ISO format (YYYY-MM-DD)



Response Format

json

Skopiuj kod

{

&nbsp; "decision": "TAK",

&nbsp; "score": 100,

&nbsp; "errors": \[],

&nbsp; "version": "v1",

&nbsp; "timestamp": "2026-02-07T07:49:51Z"

}

Response Fields

decision – final decision (TAK or NIE)



score – quality score (0–100)



errors – list of validation or quality errors



version – API version



timestamp – UTC timestamp of evaluation



Decision Rules (v1)

The decision is based on deterministic rules:



Required field validation



Numeric price validation



Price range validation (1–20)



Date format validation (YYYY-MM-DD)



Future date rejection



If the score drops below 70 or critical errors occur, the decision is NIE.



Example Usage (PowerShell)

powershell

Skopiuj kod

Invoke-RestMethod `

&nbsp; -Uri http://127.0.0.1:5000/decision `

&nbsp; -Method Post `

&nbsp; -ContentType "application/json" `

&nbsp; -Body '{"country":"Poland","fuel":"PB95","price":6.45,"date":"2026-02-06"}'

Use Cases

Data quality validation layer



Compliance and pre-check systems



Risk filtering before analytics



Decision gate for automated workflows



Integration component in enterprise systems



Technical Stack

Python



Flask



JSON REST API



File-based audit logging



Status

Stable v1



Ready for:



integration



cloud deployment



further extension (v2, API keys, limits, ML-based rules)

