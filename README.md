# VR7DOF

WebXR prototype and future VR firmware workspace.

## Live demo

After GitHub Pages is enabled, open:
https://zenasalg-bit.github.io/VR7DOF/

## WebXR demo

- `index.html` is a standalone browser demo built with Three.js.
- Supports desktop fallback (mouse look + WASD).
- Requests an `immersive-vr` WebXR session after a user click.
- Uses the headset's WebXR pose tracking and controller input when exposed by the browser.
- Requires HTTPS and a WebXR-compatible browser/headset. WebXR support varies by device.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` deploys the repository root to GitHub Pages on pushes to `main`.

If Pages has not been enabled yet, open **Settings → Pages → Build and deployment**, choose **GitHub Actions**, and save. Then check the Actions tab for the deployment.

## Firmware preview: Redmi 9

The current source scaffold targets **Xiaomi Redmi 9 (codename lancelot)**, MediaTek Helio G80, ARM64. See [firmware/README.md](firmware/README.md) and [firmware/device.json](firmware/device.json).

**Important:** this is not a flashable ROM release. No Android system, boot, recovery, or OTA image has been built or tested. Do not flash this repository.

## MCP integration

The FastAPI MCP starter is in `mcp_receiver.py`. It exposes `/mcp`, `/health`, `vr7dof_status`, and `vr7dof_firmware_target`. The firmware tool reports target metadata only; it does not communicate with or modify a phone.

GitHub Pages hosts static files and cannot run the Python MCP server. Deploy the service separately using `render.yaml`; the public endpoint is only known after deployment. See [release/0.2.0-dev.md](release/0.2.0-dev.md).
