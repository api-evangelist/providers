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
    agent_card: conformant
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/partstable-com/llms/partstable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partstable-com-llms.txt
- group: other
  href: https://artifacts.apis.io/partstable-com/a2a/partstable-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/partstable-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/partstable-com/mcp/partstable-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/partstable-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partstable-com/well-known/partstable-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partstable-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/partstable-com/hosts/partstable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partstable-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/partstable-com/vendors/partstable-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/partstable-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.partstable.com/
- group: auth
  href: https://artifacts.apis.io/partstable-com/security/partstable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partstable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partstable.com/
- group: operate
  title: ''
  type: FAQ
  url: https://partstable.com/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/partstableHQ
- group: operate
  title: ''
  type: Contact
  url: mailto:info@partstable.com
created: '2026-11-20'
description: PartsTable Design LLC provides a free, open‑source parts reference for the secondary‑market IT industry. It offers a command‑line tool, a desktop app, and a local API to look up part numbers, view end‑of‑life data, and generate build sheets. All data is MIT‑licensed, cited with source trust tiers, and aims to keep legacy hardware operational.
layout: provider
mcp_servers:
- description: Remote MCP server at partstable.com.
  name: PartsTable Design LLC MCP Server
  slug: partstable-com-mcp-yml
modified: '2026-11-20'
name: PartsTable Design LLC
nav: Providers
network: true
overview: 'PartsTable Design LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Parts, IT, Open Source, and Hardware.


  PartsTable Design LLC''s developer surface includes documentation, FAQ, and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PartsTable Design LLC Domain Security
  slug: partstable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: partstable-com
tags:
- Company
- Parts
- IT
- Open Source
- Hardware
website: https://partstable.com/
---
