# 1. Vista and Workbench

What Vista is, what a Workbench machine is, and how JupyterLab sits on top of it.

### Goal
Viewers know what Vista is, what they get, and where they will work.

### Key message
Vista gives you a Workbench machine in ING's Google Cloud; you work in it through JupyterLab.

```
Workbench (Google service in the Vista project)
 └─ virtual machine         <- "the machine"
     └─ JupyterLab          <- the screen you launch and work in
         └─ Google services <- BigQuery, Cloud Storage, Gemini, through the machine's identity
```

### Plain JupyterLab versus Workbench

| | Plain JupyterLab | Workbench |
|---|---|---|
| Where it runs | Your PC, or a server someone sets up | A virtual machine in a Google Cloud project, managed by Google |
| Setup | Install Python, JupyterLab and packages yourself | Ready images with common packages and Google Cloud libraries |
| Login to Google Cloud | Set up credentials yourself | Machine's service account or your user, no keys |
| Hardware | Whatever the machine has | Choose CPU, memory, GPU; change later |
| BigQuery | Only from code | Also a BigQuery browser in the sidebar |
| Cloud Storage | Only from code | Browse buckets in the sidebar |
| Scheduled runs | None | Executor runs a notebook as a job |
| Cost control | Not needed | Idle shutdown |
| AI help | Only with extensions | Gemini completion, "Help me code", Gemini CLI (if allowed) |
| Security | Up to you | IAM, private network, company policies |

### What to show
- The Workbench page in the console: your instance, its state, "Open JupyterLab".
- The machine: type, disk, the service account it runs as.
- Change hardware from inside JupyterLab.
- Idle shutdown.
- Stop and start: what survives (files in the home folder) and what does not (kernels, variables).

### Screenshots
Screenshots: [Workbench codelab](https://codelabs.developers.google.com/vertex-workbench-intro), [Executor codelab](https://codelabs.developers.google.com/vertex_notebook_executor) (older console, JupyterLab looks the same).

### Check before recording
- Is it a Workbench instance? (BigQuery and Cloud Storage buttons in the sidebar; or in the terminal:
  `curl -s -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/name`)
