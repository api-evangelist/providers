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
api_count: 2
apis:
- description: The LinuxBoot project's build system and tooling for replacing UEFI DXE with a Linux kernel-based boot environment. Includes integrations with coreboot/LinuxBoot and UEFI PEI/LinuxBoot configurations.
  name: LinuxBoot Build System
  slug: linuxboot-build-system
- description: u-root is a Go-based universal root filesystem and ramfs builder used by LinuxBoot to assemble a minimal initramfs containing the userspace tools needed for booting.
  name: u-root
  slug: u-root
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/linuxboot/plans/linuxboot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linuxboot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linuxboot/rate-limits/linuxboot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linuxboot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linuxboot/finops/linuxboot-finops.yml
  title: ''
  type: FinOps
  url: finops/linuxboot-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/linuxboot/linuxboot/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/linuxboot/linuxboot/blob/main/CONTRIBUTING.md
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/linuxboot/linuxboot/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/linuxboot/security/linuxboot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linuxboot-domain-security.yml
- group: docs
  title: LinuxBoot Book
  type: Documentation
  url: https://book.linuxboot.org
- group: build
  title: LinuxBoot GitHub
  type: GitHubOrg
  url: https://github.com/linuxboot
- group: company
  title: LinuxBoot Website
  type: Website
  url: https://www.linuxboot.org/
created: '2026-03-16'
description: LinuxBoot is a Linux Foundation firmware project that uses a Linux kernel and initramfs as a bootloader, replacing specific firmware functionality such as UEFI DXE. It provides faster, more reliable, and more secure boot processes by leveraging the well-tested Linux kernel for hardware initialization. Core components include u-root (the ramfs builder), the LinuxBoot build system, and the NERF (Non-Extensible Reduced Firmware) heritage from Google.
finops:
- has_sources: false
  method: generated
  name: LinuxBoot Finops
  primary_unit: request
  service_category: API
  slug: linuxboot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linuxboot.png
layout: provider
modified: '2026-04-28'
name: LinuxBoot
nav: Providers
network: true
overview: 'LinuxBoot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Boot, Firmware, Hardware, Linux Foundation, and U-root.


  LinuxBoot''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: LinuxBoot Plans Pricing
  plan_count: 3
  slug: linuxboot-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: LinuxBoot Rate Limits
  slug: linuxboot-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 1.46
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 25.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linuxboot/linuxboot-2026-06-20T184553.png
security:
- kind: domain-security
  name: LinuxBoot Domain Security
  slug: linuxboot-domain-security
  summary_line: TLSv1.3
slug: linuxboot
tags:
- Boot
- Firmware
- Hardware
- Linux Foundation
- U-root
- UEFI
website: https://www.linuxboot.org/
---
