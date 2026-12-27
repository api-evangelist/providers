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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/neonia-io/cli/neonia-io-cli.yml
  title: ''
  type: CLI
  url: cli/neonia-io-cli.yml
- group: other
  href: https://artifacts.apis.io/neonia-io/hosts/neonia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neonia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/neonia-io/vendors/neonia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neonia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/neonia-io/packages/neonia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neonia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neonia-io/packages/neonia-io-packages.yml
  title: ''
  type: Packages
  url: packages/neonia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neonia-io/security/neonia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neonia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neonia.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neonia-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neonia-io
coverage:
  checked: '2026-12-25'
  detail: 'Neonia''s Cloud Backend for AI Agents is retired: the MCP Registry still advertises https://mcp.neonia.io/mcp but mcp.neonia.io returns NXDOMAIN, and neonia.io, which served the Serverless MCP Platform in May 2026, now presents Neonia Pty Ltd''s robotics navigation hardware with no API, docs or pricing pages.'
  evidence:
  - status: 200
    url: https://neonia.io/
  - status: NXDOMAIN
    url: https://mcp.neonia.io/mcp
  - status: 404
    url: https://neonia.io/pricing
  - status: 404
    url: https://neonia.io/docs
  - status: 404
    url: https://neonia.io/dashboard
  reason: defunct
  state: none
created: '2026-12-25'
description: 'Neonia (Neonia Pty Ltd, Hobart, Australia) was listed in the official MCP Registry as io.neonia/cloud-backend, ''Neonia: The Cloud Backend for AI Agents'' - a managed remote MCP backend offering WebAssembly tool execution, graph memory and neonia:// data pointers, plus an npx CLI that wired it into AI IDEs. That product appears retired: its MCP host no longer resolves and neonia.io now presents Neonia''s navigation and autopilot hardware for autonomous robotics (GNSS/INS, vision sensors, FPGA + Rust autopilot), with no public API.'
image: https://neonia.io/og-image-v3.png
layout: provider
modified: '2026-12-25'
name: Neonia
nav: Providers
network: true
overview: 'Neonia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Robotics, and Navigation.


  Neonia''s developer surface includes CLI and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neonia Domain Security
  slug: neonia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neonia-io
tags:
- Company
- MCP
- AI Agents
- Robotics
- Navigation
- Australia
website: https://neonia.io/
---
