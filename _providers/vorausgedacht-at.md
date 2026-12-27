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
    markdown_negotiation: true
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vorausgedacht-at/llms/vorausgedacht-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vorausgedacht-at-llms.txt
- group: build
  href: https://artifacts.apis.io/vorausgedacht-at/mcp/vorausgedacht-at-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vorausgedacht-at-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vorausgedacht-at/mcp/vorausgedacht-at-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vorausgedacht-at-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vorausgedacht-at/well-known/vorausgedacht-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vorausgedacht-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/vorausgedacht-at/hosts/vorausgedacht-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vorausgedacht-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/vorausgedacht-at/vendors/vorausgedacht-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vorausgedacht-at-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://vorausgedacht.at/bildung/bibliothek/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vorausgedacht.at/datenschutz/
- group: auth
  href: https://artifacts.apis.io/vorausgedacht-at/security/vorausgedacht-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorausgedacht-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vorausgedacht.at/
created: '2026-11-28'
description: 'Vorausgedacht.at is an Austrian platform offering expert advice and services across three domains: precious metals purchasing and secure storage, insurance checks, and energy cost comparisons. It connects users with regional experts for free, non‑binding consultations, provides a library of over 9,000 public‑domain books, and offers tools such as market price trackers, calculators, and educational comics. The service emphasizes transparency, KPMG‑verified inventory, and no‑obligation advice, aiming to help individuals make informed financial decisions without requiring account registration.'
image: https://vorausgedacht.at/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at vorausgedacht.at.
  name: voraus gedacht MCP Server
  slug: vorausgedacht-at-mcp-yml
modified: '2026-11-28'
name: voraus gedacht
nav: Providers
network: true
overview: voraus gedacht is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Precious Metals, Insurance, and Energy.
random_paper: 10
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 9.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: voraus gedacht Domain Security
  slug: vorausgedacht-at-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vorausgedacht-at
tags:
- Company
- Finance
- Precious Metals
- Insurance
- Energy
- Education
website: https://vorausgedacht.at/
---
