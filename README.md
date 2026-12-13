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

## Firmware

Firmware is a separate native/device-specific project. No firmware image is included yet. Before building it, identify the exact headset/board model, chipset, bootloader and vendor SDK. Do not flash firmware intended for a different device.

## MCP integration

A ChatGPT MCP plugin needs a reachable MCP server endpoint (for example, a hosted Streamable HTTP endpoint). GitHub Pages only hosts static files and cannot run that server. The VR7DOF plugin will be packaged once the server is implemented and deployed; no fake endpoint or non-working connection is configured here.
