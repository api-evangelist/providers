---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ebpf/security/ebpf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebpf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ebpf.io/
- group: other
  title: ''
  type: What is eBPF
  url: https://ebpf.io/what-is-ebpf/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ebpf.io/
- group: other
  title: ''
  type: Applications
  url: https://ebpf.io/applications/
- group: other
  title: ''
  type: Infrastructure
  url: https://ebpf.io/infrastructure/
- group: operate
  title: ''
  type: Community
  url: https://ebpf.io/get-started/
- group: company
  title: ''
  type: Blog
  url: https://ebpf.io/blog/
- group: other
  title: ''
  type: Foundation
  url: https://ebpf.foundation/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ebpffoundation
created: '2025-01-01'
description: eBPF (extended Berkeley Packet Filter) is a technology that allows programs to run in a sandboxed virtual machine within the Linux kernel without changing kernel source code or loading kernel modules. It enables high-performance networking, security monitoring, observability, and tracing capabilities at the operating system level with minimal overhead. eBPF is governed as a standard by the eBPF Foundation under the Linux Foundation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ebpf.png
layout: provider
modified: '2026-04-28'
name: eBPF
nav: Providers
network: true
overview: 'eBPF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include eBPF, Kernel, Linux, Networking, and Observability.


  eBPF''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.6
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
screenshot: https://apis.io/screenshots/ebpf/ebpf-2026-06-20T180414.png
security:
- kind: domain-security
  name: eBPF Domain Security
  slug: ebpf-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ebpf
tags:
- eBPF
- Kernel
- Linux
- Networking
- Observability
- Security
- Tracing
website: https://ebpf.io/
---
