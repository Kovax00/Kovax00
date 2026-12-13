<div align="center">

<img src="./assets/hero-banner.svg" width="100%" alt="Kovax00 — Offensive Security Researcher & Systems Developer" />

<br />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Byron_Manzor-0A66C2?style=for-the-badge&labelColor=0D111A&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iIzM4QkRGOCI%2BPHBhdGggZD0iTTE5IDNhMiAyIDAgMCAxIDIgMnYxNGEyIDIgMCAwIDEtMiAySDVhMiAyIDAgMCAxLTItMlY1YTIgMiAwIDAgMSAyLTJoMTRtLS41IDE1LjV2LTUuM2EzLjI2IDMuMjYgMCAwIDAtMy4yNi0zLjI2Yy0uODUgMC0xLjg0LjUyLTIuMjggMS4zdi0xLjExaC0yLjc5djguMzdoMi43OXYtNC45M2MwLS43Ny42Mi0xLjQgMS4zOS0xLjRhMS40IDEuNCAwIDAgMSAxLjQgMS40djQuOTNoMi43NU02Ljg4IDguNTZhMS42OCAxLjY4IDAgMCAwIDEuNjgtMS42OGMwLS45My0uNzUtMS42OS0xLjY4LTEuNjlhMS42OSAxLjY5IDAgMCAwLTEuNjkgMS42OWMwIC45My43NiAxLjY4IDEuNjkgMS42OG0xLjM5IDkuOTR2LTguMzdINS41djguMzdoMi43N3oiLz48L3N2Zz4%3D)](https://www.linkedin.com/in/byron-manzor-b15b84376/)
[![TikTok](https://img.shields.io/badge/TikTok-@kovax00-1E293B?style=for-the-badge&labelColor=0D111A&logo=tiktok&logoColor=FF2A55)](https://www.tiktok.com/@kovax00)
[![KerneX Flagship](https://img.shields.io/badge/Flagship-KerneX-0891B2?style=for-the-badge&labelColor=0D111A&logo=kalilinux&logoColor=00E5FF)](https://github.com/Kovax00/KerneX)
[![GitHub Followers](https://img.shields.io/github/followers/Kovax00?label=Followers&style=for-the-badge&color=FF2A55&labelColor=0D111A&logo=github&logoColor=white)](https://github.com/Kovax00?tab=followers)

<br />

**Systems Developer & Offensive Security Researcher** exploring the intersection of **low-level Windows internals**, **adversary emulation**, and **native Linux environments on Android**.  
Building real-world tooling from scratch — from zero-root mobile Linux containers to custom Win32 hooks and covert C2 architectures.

</div>

<p align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</p>

## ⚡ Flagship Project — KerneX

<table>
  <tr>
    <td width="28%" align="center" valign="middle">
      <a href="https://github.com/Kovax00/KerneX"><img src="https://raw.githubusercontent.com/Kovax00/KerneX/main/logo-kernex-debian.png" width="80" alt="KerneX Debian" /></a>&nbsp;&nbsp;<a href="https://github.com/Kovax00/KerneX"><img src="https://raw.githubusercontent.com/Kovax00/KerneX/main/vKali/logo-kernex-kali.png" width="80" alt="KerneX Kali" /></a>
      <br /><br />
      <a href="https://github.com/Kovax00/KerneX/releases/latest"><img src="https://img.shields.io/github/v/release/Kovax00/KerneX?style=for-the-badge&color=FF2A55&labelColor=0D111A&label=Release" alt="KerneX Latest Release" /></a>
      <br />
      <a href="https://github.com/Kovax00/KerneX/stargazers"><img src="https://img.shields.io/github/stars/Kovax00/KerneX?style=for-the-badge&color=00E5FF&labelColor=0D111A" alt="KerneX Stars" /></a>
    </td>
    <td width="72%" valign="top">
      <h3><a href="https://github.com/Kovax00/KerneX">KerneX — Real Debian 12 &amp; Kali Rolling Linux for Android</a></h3>
      <p>
        Boot a genuine, full-featured <strong>Debian 12 (Bookworm)</strong> or <strong>Kali GNU/Linux Rolling</strong> environment directly on Android — <strong>Zero Root required</strong>, offline-ready out of the box, engineered in <strong>Kotlin + C++ NDK</strong>.
      </p>
      <ul>
        <li><strong>True Linux FHS &amp; Bundled RootFS:</strong> Instant <code>/etc</code>, <code>/usr</code>, <code>/var</code>, <code>dpkg</code> &amp; <code>bash</code> with universal <code>arm64-v8a</code> + <code>x86_64</code> offline packages.</li>
        <li><strong>Zero Root (PRoot) + Native Chroot (<code>su</code>):</strong> Seamless userland execution with optional native root mode toggle.</li>
        <li><strong>1-Click AI Coding Agents Hub:</strong> Built-in launchpad for Gemini CLI, Claude Code, Codex, Aider &amp; VS Code (<code>code-server</code>).</li>
        <li><strong>Full Mobile Workstation:</strong> Split-pane dual terminal, integrated <code>localhost</code> Web Preview, visual package manager &amp; code editor.</li>
      </ul>
      <p>
        <a href="https://github.com/Kovax00/KerneX"><strong>Explore Repository →</strong></a>
        &nbsp;·&nbsp;
        <a href="https://github.com/Kovax00/KerneX/releases/latest"><strong>Download APKs →</strong></a>
      </p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</p>

## 🛡️ Security Research & Offensive PoCs

Focused proof-of-concept implementations studying **Windows internals**, **evasion tradecraft**, **covert C2 channels**, and **applied cryptography**.

| Repository | Domain | Stack | Technical Overview | Popularity |
| :--- | :--- | :---: | :--- | :---: |
| [**`Keylogger-low-level`**](https://github.com/Kovax00/Keylogger-low-level) | `Win32 API Hooking` | `C++` `Python` | Low-level global keyboard hook via `SetWindowsHookEx` (`WH_KEYBOARD_LL`) with live active-process telemetry and local server transmission. | [![Stars](https://img.shields.io/github/stars/Kovax00/Keylogger-low-level?style=flat-square&color=FF2A55&labelColor=0D111A)](https://github.com/Kovax00/Keylogger-low-level) |
| [**`HVNC-Windows11`**](https://github.com/Kovax00/HVNC-Windows11) | `Hidden Desktop` | `Python` | Hidden Virtual Network Computing PoC spawning and remotely controlling an isolated hidden desktop session on Windows 11. | [![Stars](https://img.shields.io/github/stars/Kovax00/HVNC-Windows11?style=flat-square&color=FF2A55&labelColor=0D111A)](https://github.com/Kovax00/HVNC-Windows11) |
| [**`C2-DISCORD-PoC`**](https://github.com/Kovax00/C2-DISCORD-PoC) | `Covert C2` | `Python` | Modular Command & Control proof of concept tunneling agent communications and integrated modules over Discord infrastructure. | [![Stars](https://img.shields.io/github/stars/Kovax00/C2-DISCORD-PoC?style=flat-square&color=00E5FF&labelColor=0D111A)](https://github.com/Kovax00/C2-DISCORD-PoC) |
| [**`Ransomware-POC-Doors`**](https://github.com/Kovax00/Ransomware-POC-Doors) | `Hybrid Crypto` | `Python` | Windows ransomware research PoC implementing real `ChaCha20-Poly1305` + `RSA-OAEP` hybrid encryption with time-bound key recovery mechanics. | [![Stars](https://img.shields.io/github/stars/Kovax00/Ransomware-POC-Doors?style=flat-square&color=00E5FF&labelColor=0D111A)](https://github.com/Kovax00/Ransomware-POC-Doors) |
| [**`APT-Style-PowerShell`**](https://github.com/Kovax00/APT-Style-PowerShell) | `APT Emulation` | `PowerShell` | Red Team emulation replicating APT35 (*Charming Kitten*) **"PowerLess"** fileless evasion techniques mapped to MITRE ATT&CK. | [![Stars](https://img.shields.io/github/stars/Kovax00/APT-Style-PowerShell?style=flat-square&color=A855F7&labelColor=0D111A)](https://github.com/Kovax00/APT-Style-PowerShell) |

> [!IMPORTANT]
> **Authorized Security Research Only** — All offensive tools, adversary emulations, and malware PoCs published here are developed strictly for educational analysis, detection engineering, defensive understanding, and authorized lab testing.

<p align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</p>

## ⚙️ Core Focus & Technical Arsenal

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h3>🔴 Offensive Security &amp; Research</h3>
      <ul>
        <li>Windows Internals &amp; Win32 API Hooking</li>
        <li>Adversary Emulation (MITRE ATT&amp;CK / APT Tradecraft)</li>
        <li>Covert Command &amp; Control (C2) Channels</li>
        <li>Malware Architecture &amp; Applied Hybrid Cryptography</li>
        <li>Fileless Execution &amp; Evasion Analysis</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔵 Systems &amp; Mobile Engineering</h3>
      <ul>
        <li>Android NDK, Native C++ Bridges &amp; CMake Toolchains</li>
        <li>PRoot / Chroot Userland &amp; Native Linux Containers</li>
        <li>Kotlin Application Architecture &amp; Terminal Emulation</li>
        <li>Cross-Architecture Builds (<code>arm64-v8a</code> &amp; <code>x86_64</code>)</li>
        <li>Linux Automation, Shell Tooling &amp; Kali / Debian Packaging</li>
      </ul>
    </td>
  </tr>
</table>

<div align="center">

![C++](https://img.shields.io/badge/C++-0D111A?style=for-the-badge&logo=cplusplus&logoColor=FF2A55)
![Kotlin](https://img.shields.io/badge/Kotlin-0D111A?style=for-the-badge&logo=kotlin&logoColor=A855F7)
![Python](https://img.shields.io/badge/Python-0D111A?style=for-the-badge&logo=python&logoColor=00E5FF)
![PowerShell](https://img.shields.io/badge/PowerShell-0D111A?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iIzM4QkRGOCI%2BPHBhdGggZD0iTTQgNGgxNmEyIDIgMCAwIDEgMiAydjEyYTIgMiAwIDAgMS0yIDJINGEyIDIgMCAwIDEtMi0yVjZhMiAyIDAgMCAxIDItMnptMS44IDQuNEwxMC40IDEybC00LjYgMy42IDEuMiAxLjZMMTMuNSAxMiA3IDYuOCA1LjggOC40ek0xMyAxNXYyaDUuNXYtMkgxM3oiLz48L3N2Zz4%3D)
![Bash](https://img.shields.io/badge/Bash_/_Shell-0D111A?style=for-the-badge&logo=gnubash&logoColor=10B981)
![CMake](https://img.shields.io/badge/CMake-0D111A?style=for-the-badge&logo=cmake&logoColor=F59E0B)

![Android NDK](https://img.shields.io/badge/Android_NDK-0D111A?style=for-the-badge&logo=android&logoColor=3DDC84)
![Debian](https://img.shields.io/badge/Debian_12-0D111A?style=for-the-badge&logo=debian&logoColor=FF2A55)
![Kali Linux](https://img.shields.io/badge/Kali_Linux-0D111A?style=for-the-badge&logo=kalilinux&logoColor=00E5FF)
![Linux](https://img.shields.io/badge/Linux_Internals-0D111A?style=for-the-badge&logo=linux&logoColor=FACC15)
![Windows](https://img.shields.io/badge/Win32_API-0D111A?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iIzM4QkRGOCI%2BPHBhdGggZD0iTTMgNS41NUwxMC4zNSA0LjV2Ny4xSDNWNS41NXptOC4yNS0xLjE3TDIxIDN2OC42aC05Ljc1VjQuMzh6TTMgMTIuNGg3LjM1djcuMUwzIDE4LjQ1VjEyLjR6bTguMjUgMEgyMVYyMWwtOS43NS0xLjM4VjEyLjR6Ii8%2BPC9zdmc%2B)
![Git](https://img.shields.io/badge/Git-0D111A?style=for-the-badge&logo=git&logoColor=F05032)

</div>

<p align="center">
  <img src="./assets/divider.svg" width="100%" alt="" />
</p>

## 📊 Live Telemetry & Activity

<p align="center">
  <img src="./assets/stats-card.svg" width="49%" alt="Kovax00 Live GitHub Telemetry" />
  <img src="./assets/languages-card.svg" width="49%" alt="Kovax00 Codebase Distribution" />
</p>

<br />

<div align="center">
  <img src="./assets/footer.svg" width="100%" alt="Kovax00 — Build. Break. Understand." />
</div>
