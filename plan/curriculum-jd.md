# Role Deep-Dive Curriculum — Linux kernel and hardware test engineering

**Week 1, Days 3 and 4.** A role leading test strategy for a custom Linux kernel on new
x86 and arm64 server hardware asks about kernel internals, hardware, imaging, debugging,
benchmarking, kernel CI and scripting. These topics fill the gaps next to the resume
topics. Existing topics reused here: CS-2, CS-8, CS-15, CS-16, CS-18, QA-1, QA-3, QA-9.

The detailed study guide (job description decoded line by line, design exercise, debugging
scenarios, hands-on lab) is in a private study pack kept outside this repository.

**Output of every topic:** a note you could teach from in five minutes, spoken answers to the
ten questions, and one sentence on which line of the job it answers.

---

## Topics

| # | Topic | Week | Note file | Tag |
|---|-------|------|-----------|-----|
| CS-19 | Linux kernel boot, build and configuration — firmware to bootloader to kernel to initramfs to init, kernel command line, Kconfig and defconfig, building and installing a kernel, kernel versions and LTS, git bisect for regressions | 1 | `notes/core/cs-19-kernel-boot-build.md` | core, role |
| CS-20 | Linux device drivers and hardware — the device model (bus, device, driver, probe), PCI Express and BARs, interrupts and MSI-X, top and bottom halves, DMA and the IOMMU, ACPI vs device tree | 1 | `notes/core/cs-20-drivers-pcie.md` | core, role |
| CS-21 | Linux memory management internals — zones and the buddy allocator, slab (SLUB), GFP flags, page cache and reclaim, the OOM killer, huge pages and THP, NUMA | 1 | `notes/core/cs-21-memory-management.md` | core, role |
| CS-22 | Linux networking stack — the receive and transmit path, NIC rings, NAPI, RSS and RPS, GRO and TSO offloads, sk_buff, XDP and AF_XDP, finding where packets drop | 1 | `notes/core/cs-22-networking-stack.md` | core, role |
| CS-23 | Kernel debugging and tracing — reading an oops, decode_stacktrace, serial and netconsole, sysrq, ftrace and trace-cmd, perf, bpftrace, kdump and crash, KASAN, lockdep and KCSAN | 1 | `notes/core/cs-23-kernel-debugging-tracing.md` | core, role |
| CS-24 | arm64 servers vs x86 — exception levels, the weak memory model and barriers, GIC interrupts, SMMU, 4K vs 64K pages, ACPI and UEFI on Arm, SBSA, SBBR and SystemReady, porting pitfalls | 1 | `notes/core/cs-24-arm64-servers.md` | core, role |
| CS-25 | Server firmware, BMC and RAS — UEFI, BIOS settings, BMC with IPMI and Redfish, serial over LAN, machine check errors, EDAC memory errors, PCIe AER, firmware updates | 1 | `notes/core/cs-25-firmware-bmc-ras.md` | core, role |
| CS-26 | Perl for test tooling — scalars, arrays and hashes, reading files, regular expressions, one-liners, running commands, reading an existing Perl test script | 1 | `notes/core/cs-26-perl.md` | core, role |
| CS-27 | C for software validation — pointers, memory layout, bit operations, endianness, undefined behaviour, memory errors and sanitizers, volatile vs barriers, KUnit and kselftest in C | 1 | `notes/core/cs-27-c-validation.md` | core, role |
| QA-18 | New hardware platform validation — qualification plan, hardware compatibility lists, firmware compliance tests, burn-in and stress (stress-ng, fio, iperf3), reboot and power cycle tests, error counters | 1 | `notes/qa/qa-18-hardware-validation.md` | testing, role |
| QA-19 | OS imaging and provisioning — PXE and iPXE, kickstart and preseed, cloud-init, golden images with Packer, initramfs, Secure Boot with shim and MOK, module signing, validating an image | 1 | `notes/qa/qa-19-os-imaging.md` | testing, role |
| QA-20 | Kernel test suites and kernel CI — kselftest, KUnit, LTP, xfstests, syzkaller and syzbot, KernelCI, LKFT, LAVA labs, KTAP results, bisecting and triaging failures | 1 | `notes/qa/qa-20-kernel-ci.md` | testing, role |
| QA-21 | System performance benchmarking — the USE method, perf stat and perf record, flame graphs, noise control, A/B comparison with statistics, stress-ng, fio, iperf3 and netperf, regression thresholds | 1 | `notes/qa/qa-21-system-benchmarking.md` | testing, role |
