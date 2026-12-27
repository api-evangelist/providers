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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neuraptive-therapeutics/llms/neuraptive-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuraptive-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/neuraptive-therapeutics/mcp/neuraptive-therapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neuraptive-therapeutics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neuraptive-therapeutics/well-known/neuraptive-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuraptive-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuraptive-therapeutics/hosts/neuraptive-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuraptive-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuraptive-therapeutics/vendors/neuraptive-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuraptive-therapeutics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.neuraptive.com/news
- group: auth
  href: https://artifacts.apis.io/neuraptive-therapeutics/security/neuraptive-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuraptive-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuraptive.com
coverage:
  checked: '2026-12-17'
  detail: Neuraptive Therapeutics provides medical devices and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.neuraptive.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Neuraptive Therapeutics, Inc. develops bioresorbable nerve stimulation technology to improve postoperative facial paralysis outcomes and other neuromodulation applications. Based in Chesterbrook, PA, the company partners with Washington University in St. Louis and focuses on innovative medical devices for neurology and therapeutic use. Their platform aims to provide minimally invasive, temporary nerve stimulation solutions, advancing clinical trials and commercial readiness.
image: https://static.wixstatic.com/media/44a1e0_643d24dbd6e245d1a2e9eb0a81d8102b%7Emv2.png/v1/fit/w_2500,h_1330,al_c/44a1e0_643d24dbd6e245d1a2e9eb0a81d8102b%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.neuraptive.com.
  name: Neuraptive Therapeutics MCP Server
  slug: neuraptive-therapeutics-mcp-yml
modified: '2026-12-16'
name: Neuraptive Therapeutics
nav: Providers
network: true
overview: Neuraptive Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Medical Devices, Neurology, and Therapeutics.
random_paper: 33
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    base: 7.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neuraptive Therapeutics Domain Security
  slug: neuraptive-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: neuraptive-therapeutics
tags:
- Company
- Biotechnology
- Medical Devices
- Neurology
- Therapeutics
website: https://neuraptive.com
---
