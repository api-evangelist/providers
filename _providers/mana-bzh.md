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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://mana.bzh/livre-blanc
- group: agent
  href: https://artifacts.apis.io/mana-bzh/llms/mana-bzh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mana-bzh-llms.txt
- group: agent
  href: https://artifacts.apis.io/mana-bzh/mcp/mana-bzh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mana-bzh-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mana-bzh/well-known/mana-bzh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mana-bzh-security.txt
- group: agent
  href: https://artifacts.apis.io/mana-bzh/well-known/mana-bzh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mana-bzh-well-known.yml
- group: other
  href: https://artifacts.apis.io/mana-bzh/hosts/mana-bzh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mana-bzh-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mana-bzh/security/mana-bzh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mana-bzh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mana-bzh/security/mana-bzh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mana-bzh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mana.bzh/
coverage:
  checked: '2026-11-17'
  detail: The provider's website returns only a minimal JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://mana.bzh/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: 'mana-bzh is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at mana.bzh.
  name: mana-bzh MCP Server
  slug: mana-bzh-mcp-yml
modified: '2026-11-17'
name: mana-bzh
nav: Providers
network: true
overview: mana-bzh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 22
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mana-bzh/mana-bzh-2026-12-08T225912.png
security:
- kind: domain-security
  name: mana-bzh Domain Security
  slug: mana-bzh-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: mana-bzh Vulnerability Disclosure
  slug: mana-bzh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mana-bzh
tags:
- Company
website: https://mana.bzh/
---
