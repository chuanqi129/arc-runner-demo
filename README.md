# arc-runner-demo

Minimal demo repo for running GitHub Actions workflows on a self-hosted ARC (Actions Runner Controller) runner deployed on a local kind cluster.

## What's in this repo

- `.github/workflows/ci.yml` — A simple workflow that runs on `arc-runner-set`
- `test_hello.py` — A trivial Python test that prints runner environment info

## Tutorial

Follow the step-by-step walkthrough to set everything up:

- **English:** [arc-demo-walkthrough.md](https://github.com/chuanqi129/notes/blob/master/osdc-arc/osdc-arc-details/arc-demo-walkthrough.md)
- **中文:** [arc-demo-walkthrough-zh.md](https://github.com/chuanqi129/notes/blob/master/osdc-arc/osdc-arc-details/arc-demo-walkthrough-zh.md)

## Related docs

These docs provide deeper context on ARC architecture and PyTorch's OSDC migration:

- [ARC Job Flow Explained](https://github.com/chuanqi129/notes/blob/master/osdc-arc/osdc-arc-details/arc-job-flow-explained.md)
- [Architecture Explained](https://github.com/chuanqi129/notes/blob/master/osdc-arc/osdc-arc-details/architecture-explained.md)
- [K8s Practical Guide](https://github.com/chuanqi129/notes/blob/master/osdc-arc/osdc-arc-details/arc-k8s-practical-guide.md)
