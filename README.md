<h1 align="center">iOS-OOB-Fleet: Self-Hosted 200+ iPhone Phone Farm &amp; Zero-Jailbreak Automation System</h1>

<p align="center">
  <b>Turnkey Multi-Device Automation for iOS Real-Device Farms, Android Phone Farms &amp; Cloud Phone Clusters</b><br>
  Orchestrate <b>20 to 220+ stock iPhones, Android racks, or Cloud Phones</b> from a single control plane.<br>
  <b>No Jailbreak · No Mac / Xcode · No Developer Mode · Zero App Installed on iOS · 100% Per-Device VPN Safe</b>
</p>

<p align="center">
  <a href="./README_CN.md"><img src="https://img.shields.io/badge/简体中文文档-点击查看-2563eb?style=for-the-badge" alt="中文文档"></a>
  <a href="#-multi-platform-support-ios--android--cloud-phones"><img src="https://img.shields.io/badge/Platforms-iOS_%7C_Android_%7C_Cloud_Phone-10b981?style=for-the-badge" alt="iOS | Android | Cloud Phone"></a>
  <a href="#-why-agencies--studios-replace-wda--appium--otg-boxes-with-ios-oob-fleet"><img src="https://img.shields.io/badge/Cluster_Scale-200%2B_Devices-ff2d55?style=for-the-badge" alt="200+ Devices"></a>
  <a href="mailto:2996823928@qq.com?subject=iOS-OOB-Fleet%20Inquiry"><img src="https://img.shields.io/badge/Email-2996823928%40qq.com-ea4335?style=for-the-badge&logo=gmail" alt="Email"></a>
</p>

<p align="center">
  <img src="./assets/fleet_demo.gif" width="840" alt="Self-hosted 200+ iPhone phone farm running 10 parallel stock iOS automation streams">
  <br>
  <sub><b>Live Production Capture:</b> Group 02/22 (Nodes #011–#020) of a 220-iPhone real-device farm executing parallel multi-photo carousel selection, product cart linking, and scheduled publishing (client assets redacted).</sub>
</p>

---

## Why Agencies &amp; Studios Replace WDA / Appium / OTG Boxes with iOS-OOB-Fleet

Running a **real-device iPhone phone farm** for social commerce (**TikTok Shop**, Instagram Reels, YouTube Shorts), multi-account marketing, or large-scale mobile QA hits fatal bottlenecks with software-based frameworks:

| Bottleneck | Legacy WDA / Appium / TestFlight Controllers | **iOS-OOB-Fleet (Physical OOB Architecture)** |
| :--- | :--- | :--- |
| **Account Trust &amp; Risk Flags** | Requires **iOS Developer Mode ON**, mounted `DeveloperDiskImage`, and background `testmanagerd` daemons — easily flagged (0-view shadowbans / captchas). | **100% Clean Stock iOS (iOS 15–26).** Developer Mode stays **OFF**. Zero certificates, zero profiles, **zero third-party apps** on the phone. |
| **Per-Device Proxy / VPN** | LAN control bridges disconnect when global TUN proxies (Shadowrocket / WireGuard / Clash) are active. | **Out-of-Band Physical Control.** Completely decoupled from the iPhone's network stack — every phone stays on its dedicated residential/4G IP 24/7. |
| **Host USB Scaling Ceiling** | Plugging 40+ iPhones over USB crashes host XHCI controller endpoints and drains power hubs. | **5-Channel Hardware Multiplexers (`5-Ch Mux`).** 44 compact mux units drive **220 real iPhones** smoothly from a single PC. |
| **Execution Speed &amp; Cost** | Pure Vision-LLM agents take 10–20s per tap and burn massive API tokens. | **Sub-2px Deterministic Engine + Local Vision.** Millisecond visual verification with AI fallback only on unexpected dialogs. |

---

---

## Multi-Platform Support: iOS · Android · Cloud Phones

While non-jailbroken **iOS physical clusters** are the hardest industry problem we solved, our scheduling &amp; visual RPA engine supports **all three mainstream matrix environments** under one unified task queue:

| Deployment Environment | How We Automate It | Best Suited For |
| :--- | :--- | :--- |
| **iOS Real-Device Farm**<br>*(iPhone 8 – iPhone 16, iOS 15–26)* | **5-Channel Physical OOB Hardware Mux.** Zero jailbreak, Developer Mode OFF, zero app on iOS, 100% per-device VPN safe. | High-trust US/EU **TikTok Shop**, IG Reels, Shorts &amp; strict anti-bot social commerce. |
| **Android Real Devices &amp; Box Farms**<br>*(Physical Phones / Motherboard Racks)* | **Hardware OOB HID + Deep-Hardened Native Control.** Parallel multi-screen control, isolated proxies, zero accessibility-bot flags. | High-density, cost-effective 50–500+ device social &amp; e-commerce matrices. |
| **Cloud Phone Clusters**<br>*(ARM Cloud Phones / Anti-Detect Mobile)* | **API + Visual State-Machine Orchestration.** Automated batch provisioning, proxy binding, media push &amp; 24/7 unattended posting. | Zero-hardware cloud scaling, overseas regional testing &amp; rapid multi-region rollout. |

## Production Capabilities

- **True Parallel Execution**: Run 10+ concurrent visual pipelines while scheduling across a **50–220+ iPhone pool** with automatic slot rotation.
- **Unattended 24/7 Reliability**: Built-in watchdog handles dropped streams, stuck UI states, fair watermark task distribution, and low-battery priority scheduling.
- **Unique Asset Isolation**: Strict per-account media &amp; copy ledger ensures zero duplicate creatives across accounts.
- **Turnkey Social Commerce Workflows**:
  - Multi-image carousel &amp; video publishing
  - Trending commercial audio / sound attachment
  - Showcase / Product ID cart linking
  - Native in-app post scheduling &amp; AI-content disclosure toggle
  - Automated daily analytics &amp; health reporting

---

## Declarative Workflow &amp; Python Client Preview

See [`examples/fleet_sdk_demo.py`](./examples/fleet_sdk_demo.py) and [`examples/tiktok_carousel_job.yaml`](./examples/tiktok_carousel_job.yaml) for how jobs are dispatched to the local `OOB-Fleet` daemon:

```python
from examples.fleet_sdk_demo import FleetClient

fleet = FleetClient("http://127.0.0.1:19740")
print(fleet.cluster_health())
# -> {'online_iphones': 214, 'total_iphones': 220, 'mux_units': 44, 'active_workers': 10}

fleet.submit_batch(
    workflow="examples/tiktok_carousel_job.yaml",
    target_group="US-tier1",
    unique_media_lock=True,
    schedule_window_hours=48,
)
```

---

## Frequently Asked Questions (FAQ)

### Do I need a Mac, Xcode, or an Apple Developer Account?
**No.** The entire control plane runs on a standard Windows or Linux workstation. No Mac mini rack, no Xcode signing, and zero certificate revocations.

### Does this work on the latest iOS versions?
**Yes.** Compatible with stock **iOS 15, iOS 16, iOS 17, iOS 18+ (and newer)** across iPhone 8 through iPhone 16 series without jailbreak.

### Can I bring my own iPhones and proxies?
**Yes.** We provide turnkey deployment (hardware mux kit + local fleet controller software + custom workflow scripts) on top of your existing iPhone rack and residential proxies.

---

## Contact &amp; Turnkey Deployment

We provide **turnkey 20–200+ device matrix deployments across iOS Real Devices, Android Phone Farms, and Cloud Phone Clusters**, along with **5-channel OOB hardware mux kits** and **custom social/e-commerce RPA engineering**.

- **Business Email**: [**`2996823928@qq.com`**](mailto:2996823928@qq.com?subject=iOS-OOB-Fleet%20Commercial%20Inquiry) *(English / 中文 supported — please include your target device count, e.g., 50 / 100 / 200+ iPhones, and target app/workflow)*
- **GitHub Issues**: You may also open an [Issue](https://github.com/Jacaerys-CN/iphone-phone-farm/issues) with your contact handle and requirements.
