# Demo Submission Plan

ResumeIQ must be submitted as a working demo using real resume records before the lunch break.

## Submission Deadline

| Requirement | Target |
| ----------- | ------ |
| Demo readiness | Before lunch break |
| Demo data | Real or realistic resume records |
| Offline behavior | App must run locally after setup |
| Core proof | Upload or create resume data, extract/store profile, search records |

## Accepted Submission Formats

Choose the format that matches the final build target.

| Target | Submission Artifact | Requirement |
| ------ | ------------------- | ----------- |
| Web | Live URL or PWA URL | Submit a working deployed web/PWA link |
| Mobile | APK in Releases | Upload APK under project Releases |
| CLI | CLI build version | Submit executable CLI build/version details |

## Recommended ResumeIQ Submission

ResumeIQ is currently planned as a web application with a React frontend and FastAPI backend, so the recommended submission target is:

| Target | Artifact |
| ------ | -------- |
| Web/PWA | Live URL or locally hosted PWA demo link |

If mobile packaging is added, submit the APK in Releases. If frontend delivery is not ready, submit the CLI build version as the fallback demo.

## Demo Checklist

Before submission, verify:

* The demo uses real or realistic resume records.
* PDF upload works for at least one text-based resume.
* OCR flow is demonstrated or documented for scanned resumes.
* Extracted candidate data is converted into structured JSON.
* Candidate data is stored in SQLite.
* Search returns stored candidate records.
* The app can run without cloud AI APIs.
* The final artifact matches the chosen submission type.

## Web/PWA Submission Checklist

* Frontend is accessible through a live URL or PWA URL.
* Backend API is reachable by the frontend.
* Demo records are already available or can be uploaded during the demo.
* The main workflow is complete: upload, parse, store, search, view.
* Setup instructions include model placement and offline notes.

## Mobile APK Submission Checklist

* APK is built successfully.
* APK is uploaded to Releases.
* Release notes include version, install steps, and known limitations.
* Demo records are bundled or importable.

## CLI Submission Checklist

* CLI build has a clear version number.
* CLI can parse a local resume file.
* CLI outputs structured JSON.
* CLI can save parsed data to SQLite.
* README includes usage examples.

## Fallback Order

| 1 | Web/PWA | Best match for current ResumeIQ architecture |
| 2 | CLI build | Fastest fallback if frontend deployment is blocked |
| 3 | Mobile APK | Requires extra packaging work |

---

## 🌐 Active Live Deployment Info (Web Track)

The application has been deployed locally and exposed using a secure tunnel. The live environment is registered in GitLab under **Operate > Environments**.

- **Live Application URL**: [https://orange-impalas-accept.loca.lt](https://orange-impalas-accept.loca.lt)
- **Bypass Password (Public IP)**: `152.59.203.213`
  *(Note: When loading the URL, localtunnel might present a landing page asking for the host's public IP address to prevent phishing. Enter the bypass password above to access the Streamlit UI).*
- **Deployment Type**: Streamlit Web UI running completely offline on CPU local resources.

