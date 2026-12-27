---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: The set of stable userspace-facing interfaces exposed by the Linux kernel, including system calls, ioctls, eBPF, futex2, and the netlink protocol.
  name: Linux Kernel Userspace API
  slug: linux-kernel-userspace-api
- description: Extended Berkeley Packet Filter (eBPF) userspace API for loading and interacting with sandboxed programs running in the kernel.
  name: eBPF Userspace API
  slug: ebpf-userspace-api
- description: Socket-based interface for communication between the kernel and userspace, used widely for networking, routing, and device configuration.
  name: Netlink API
  slug: netlink-api
- description: SECure COMPuting mode with BPF filters, used to restrict which system calls a process can make for sandboxing and hardening.
  name: Seccomp BPF
  slug: seccomp-bpf
- description: Unprivileged access-control framework allowing processes to restrict themselves and their descendants from filesystem and network operations.
  name: Landlock
  slug: landlock
- description: Virtual filesystem mounted at /proc that exposes process and kernel information through a file-based interface.
  name: procfs
  slug: procfs
- description: Virtual filesystem mounted at /sys that exports kernel object and device information to userspace.
  name: sysfs
  slug: sysfs
- description: The system and service manager API exposed by systemd over D-Bus for managing units, services, and the boot process.
  name: systemd D-Bus API
  slug: systemd-dbus
- description: Pluggable Authentication Modules providing flexible, configurable authentication mechanisms for Linux applications.
  name: Linux PAM
  slug: linux-pam
- description: Device manager for the Linux kernel handling device nodes and hotplug events under /dev.
  name: udev
  slug: udev
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/linux/plans/linux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linux-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linux/rate-limits/linux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linux-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linux/finops/linux-finops.yml
  title: ''
  type: FinOps
  url: finops/linux-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kernel.org/feeds/all.atom.xml
- group: auth
  href: https://artifacts.apis.io/linux/security/linux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linux-domain-security.yml
- group: company
  title: Kernel.org
  type: Website
  url: https://www.kernel.org/
- group: docs
  title: Linux Kernel Documentation
  type: Documentation
  url: https://www.kernel.org/doc/html/latest/
- group: docs
  title: Linux man-pages
  type: Reference
  url: https://man7.org/linux/man-pages/
- group: company
  title: Linux Foundation
  type: Website
  url: https://www.linuxfoundation.org/
created: '2024-01-15'
description: Linux is an open-source Unix-like operating system kernel originally created by Linus Torvalds. This index catalogs the userspace and kernel programming interfaces exposed by Linux, including system calls, eBPF, ioctl, netlink, procfs, sysfs, GPIO, and security interfaces such as Seccomp, Landlock, and Linux Security Modules. It also covers ecosystem APIs for systemd and PAM.
finops:
- has_sources: false
  method: generated
  name: Linux Finops
  primary_unit: request
  service_category: API
  slug: linux-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linux.png
layout: provider
modified: '2026-10-06'
name: Linux
nav: Providers
network: true
overview: 'Linux is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Kernel, Linux, Open Source, Operating System, and Unix.


  Linux''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Linux Plans Pricing
  plan_count: 3
  slug: linux-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Linux Rate Limits
  slug: linux-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linux/linux-2026-06-20T184549.png
security:
- kind: domain-security
  name: Linux Domain Security
  slug: linux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linux
tags:
- Kernel
- Linux
- Open Source
- Operating System
- Unix
- Userspace API
website: https://www.kernel.org/
---
