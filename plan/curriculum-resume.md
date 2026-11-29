# Resume Deep-Dive Curriculum — every tool and technique named on the resume

**Week 1, Day 2.** Each line on the resume is something an interviewer can pick up and ask
"how does that work?". These topics teach the concepts behind those lines — kernel drivers,
crash debugging, fuzzing, benchmarking, security-product testing, VPNs, threat intelligence —
so you can explain them from first principles, not only from memory of the project.

The project-specific details (what was built, numbers, which tests backed each claim) are in a
private study pack kept outside this repository; this file holds only the general concepts.

**Output of every topic:** a note you could teach from in five minutes, spoken answers to the
ten questions, and one sentence tying it to the resume line it backs.

---

## Topics

| # | Topic | Week | Note file | Tag |
|---|-------|------|-----------|-----|
| CS-10 | Windows kernel driver fundamentals — kernel mode vs user mode, DriverEntry and unload, IRPs and IOCTLs, process image and registry callbacks | 1 | `notes/core/cs-10-windows-kernel-drivers.md` | core, resume |
| CS-11 | File system minifilter drivers — filter manager, altitudes, pre and post operation callbacks, file and named pipe events | 1 | `notes/core/cs-11-minifilters.md` | core, resume |
| CS-12 | IRQL and kernel memory — interrupt request levels, DISPATCH_LEVEL rules, paged vs nonpaged pool, pool tags and leaks, bug check 0xD1 | 1 | `notes/core/cs-12-irql-kernel-memory.md` | core, resume |
| CS-13 | Windows kernel debugging — WinDbg, kernel crash dumps, analyze -v, stack traces, hangs, Driver Verifier | 1 | `notes/core/cs-13-kernel-debugging.md` | core, resume |
| CS-14 | Event Tracing for Windows and Sysmon — ETW providers and sessions, Sysmon event IDs and configuration, Windows Event Log | 1 | `notes/core/cs-14-etw-sysmon.md` | core, resume |
| CS-15 | CPU architectures and virtualization — x86-64 vs ARM64, hypervisors, KVM, QEMU emulation, VirtualBox, OS compatibility matrix | 1 | `notes/core/cs-15-arch-virtualization.md` | core, resume |
| CS-16 | Linux kernel testing and debugging — kernel modules, ftrace, kdump and crash, KASAN, kselftest and KUnit, eBPF | 1 | `notes/core/cs-16-linux-kernel-testing.md` | core, resume |
| CS-17 | Go for test tooling — goroutines, channels, context cancellation, gRPC clients in Go | 1 | `notes/core/cs-17-go-test-tooling.md` | core, resume |
| CS-18 | Shell scripting for test automation — Bash and PowerShell scripting, exit codes, regression runners, baseline comparison | 1 | `notes/core/cs-18-shell-scripting.md` | core, resume |
| QA-7 | Unit testing C and C++ — GoogleTest, test fixtures, gMock, CMake and CTest | 1 | `notes/qa/qa-07-googletest-cmake.md` | testing, resume |
| QA-8 | Fuzzing and fault injection — fuzz testing, IOCTL fuzzing, Driver Verifier fault injection, low resource simulation, chaos testing | 1 | `notes/qa/qa-08-fuzzing-fault-injection.md` | testing, resume |
| QA-9 | Performance benchmarking and profiling — A/B benchmarking, CPU and memory counters, Windows Performance Monitor, profiling hot paths, flame graphs | 1 | `notes/qa/qa-09-benchmarking-profiling.md` | testing, resume |
| QA-10 | Robot Framework — keywords, libraries, Python keyword libraries, data driven tests, reports | 1 | `notes/qa/qa-10-robot-framework.md` | testing, resume |
| QA-11 | Network security policy testing — firewall rules, URL and DNS filtering, geo blocking, web categories, port forwarding, secure web gateway | 1 | `notes/qa/qa-11-network-policy-testing.md` | testing, resume |
| QA-12 | Intrusion detection and network detection — Suricata IDS rules and signatures, NDR, protocol analysis for DNS HTTP TLS SMTP LDAP | 1 | `notes/qa/qa-12-ids-ndr.md` | testing, resume |
| QA-13 | Threat intelligence — indicators of compromise, YARA rules, Sigma rules, threat feeds, domain generation algorithms | 1 | `notes/qa/qa-13-threat-intel.md` | testing, resume |
| QA-14 | EDR and XDR — endpoint detection and response, endpoint telemetry, process file registry and network events, isolation, MITRE ATT&CK | 1 | `notes/qa/qa-14-edr-xdr.md` | testing, resume |
| QA-15 | VPN and zero trust access — full tunnel vs split tunnel, IPsec, WireGuard, zero trust network access, private access | 1 | `notes/qa/qa-15-vpn-ztna.md` | testing, resume |
| QA-16 | Infrastructure as code for test environments — Terraform, AWS EC2, provisioning load test fleets | 1 | `notes/qa/qa-16-terraform-aws.md` | testing, resume |
| QA-17 | CDN and edge platforms — how a CDN works, edge computing, DDoS mitigation, web application firewall | 1 | `notes/qa/qa-17-cdn-edge.md` | testing, resume |
