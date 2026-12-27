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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Nvidia
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: auth
  href: https://artifacts.apis.io/cumulus-networks/security/cumulus-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cumulus-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nvidia.com/en-us/networking/ethernet-switching/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nvidia.com/networking-ethernet-software/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CumulusNetworks
created: '2026-07-17'
description: Cumulus Networks was a computer networking company founded in 2010 that developed Cumulus Linux, an open Linux-based network operating system for bare-metal and white-box data-center switches, along with NetQ, a network operations and telemetry platform. It was a pioneer of open, disaggregated networking, letting operators run a standard Linux distribution on commodity switching hardware. NVIDIA acquired Cumulus Networks in May 2020, and the products are now part of NVIDIA's Ethernet switching and networking software line. The former cumulusnetworks.com and docs.cumulusnetworks.com domains now redirect to NVIDIA's networking documentation. Surfaced as a portfolio company of a16z, Battery Ventures, and Wing Venture Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cumulus-networks.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.nvidia.com over HTTP.
  name: Cumulus Networks MCP Server
  slug: cumulus-networks
modified: '2026-08-21'
name: Cumulus Networks
nav: Providers
network: true
overview: 'Cumulus Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Network Operating System, Linux, and Data Center.


  Cumulus Networks'' developer surface includes documentation and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 6.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/cumulus-networks/cumulus-networks-2026-07-25T210924.png
security:
- kind: domain-security
  name: Cumulus Networks Domain Security
  slug: cumulus-networks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cumulus-networks
tags:
- Company
- Networking
- Network Operating System
- Linux
- Data Center
- Switching
- Open Networking
- Telemetry
- Acquired
website: https://www.nvidia.com/en-us/networking/ethernet-switching/
---
