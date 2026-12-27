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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: System calls for file and directory manipulation, including open, read, write, and file descriptor management.
  name: File System Operations API
  slug: file-system-operations-api
- description: System calls for process creation, execution, termination, and control.
  name: Process Management API
  slug: process-management-api
- description: System calls for communication between processes including pipes, signals, and shared memory.
  name: Interprocess Communication API
  slug: interprocess-communication-api
- description: System calls for memory allocation, mapping, and protection.
  name: Memory Management API
  slug: memory-management-api
- description: System calls for retrieving system information and configuration.
  name: System Information API
  slug: system-information-api
- description: POSIX threads (pthreads) interface for creating and managing threads, mutexes, condition variables, and thread-specific data.
  name: POSIX Threads API
  slug: posix-threads-api
- description: System calls for monitoring multiple file descriptors for readiness, enabling event-driven and non-blocking I/O patterns.
  name: I/O Multiplexing API
  slug: io-multiplexing-api
- description: POSIX named and unnamed semaphore interfaces for process and thread synchronization.
  name: POSIX Semaphores API
  slug: posix-semaphores-api
- description: POSIX message queue interfaces for exchanging messages between processes with priority support.
  name: POSIX Message Queues API
  slug: posix-message-queues-api
- description: POSIX terminal interface (termios) and device control system calls for managing terminals, serial ports, and device parameters.
  name: Terminal and Device I/O API
  slug: terminal-and-device-io-api
- description: POSIX advisory file locking interfaces for coordinating file access between processes.
  name: File Locking API
  slug: file-locking-api
artifact_total: 37
common:
- group: commercial
  href: https://artifacts.apis.io/unix/plans/unix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unix/rate-limits/unix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unix/finops/unix-finops.yml
  title: ''
  type: FinOps
  url: finops/unix-finops.yml
- group: auth
  href: https://artifacts.apis.io/unix/security/unix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unix-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pubs.opengroup.org/onlinepubs/9799919799/
- group: docs
  title: ''
  type: Documentation
  url: https://pubs.opengroup.org/onlinepubs/9699919799/
- group: docs
  title: ''
  type: Documentation
  url: https://man7.org/linux/man-pages/dir_section_2.html
- group: start
  title: ''
  type: GettingStarted
  url: https://sourceware.org/glibc/manual/
- group: other
  title: ''
  type: Resources
  url: https://en.wikipedia.org/wiki/POSIX
- group: docs
  title: ''
  type: APIReference
  url: https://unix.org/apis.html
- group: docs
  title: ''
  type: Documentation
  url: https://standards.ieee.org/ieee/1003.1/7700/
created: '2024-01-15'
description: Core UNIX/POSIX system calls providing low-level operating system interfaces for process management, file operations, interprocess communication, and system control.
features:
- File system operations and file descriptor management
- Process creation, execution, and control
- Interprocess communication via pipes, signals, and sockets
- Memory mapping and virtual memory management
- POSIX threads for concurrent programming
- I/O multiplexing with select and poll
- Named and unnamed semaphores
- Message queues for async process communication
- Terminal and device I/O control
- Advisory file locking
finops:
- has_sources: false
  method: generated
  name: UNIX System Call Finops
  primary_unit: request
  service_category: API
  slug: unix-finops
  template: true
image: /assets/icons/unix.png
integrations:
- Linux kernel
- macOS / Darwin
- FreeBSD
- GNU C Library (glibc)
- musl libc
- POSIX-compliant operating systems
layout: provider
modified: '2026-04-18'
name: UNIX System Call
nav: Providers
network: true
overview: 'UNIX System Call is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include C API, Ieee-1003, Kernel, Open-Group, and Operating System.


  UNIX System Call''s developer surface includes documentation, getting-started guide, API reference, and 8 more developer resources.'
plans:
- name: UNIX System Call Plans Pricing
  plan_count: 3
  slug: unix-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: UNIX System Call Rate Limits
  slug: unix-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 5
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unix/unix-2026-06-20T200339.png
security:
- kind: domain-security
  name: UNIX System Call Domain Security
  slug: unix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unix
tags:
- C API
- Ieee-1003
- Kernel
- Open-Group
- Operating System
- POSIX
- System-Calls
- Unix
use_cases:
- Operating system development
- Systems programming and embedded systems
- Network server and daemon development
- High-performance I/O applications
- Concurrent and multi-threaded programming
- Device driver and hardware interface development
---
