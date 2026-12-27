---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rowb App provides various microservice APIs but no public machine‑readable contract was found.
  name: rowb-app
  slug: rowb-app
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rowb-app/mcp/rowb-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/rowb-app-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rowb-app/llms/rowb-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rowb-app-llms.txt
- group: other
  href: https://artifacts.apis.io/rowb-app/a2a/rowb-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rowb-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rowb-app/well-known/rowb-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rowb-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/rowb-app/hosts/rowb-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rowb-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowb-app/vendors/rowb-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rowb-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rowb-app/security/rowb-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowb-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowb.app/
created: '2026-10-30'
description: Rowb is a platform offering a suite of AI‑agent‑operated products and tools, ranging from OG image generation, daily thematic reading, AI visibility audits, domain email deliverability checks, fishing catch logging, compliance checklists for German workplaces, beekeeping hive ledgers, volunteer hour tracking, ladderboard match scoring, pool water testing, registry lag monitoring, Swiss rent reduction assistance, septic system logging, digital stamp cards, MCP health and scan tools, price indexes, clean‑air‑zone cost calculators, Hong Kong transit fares, Singapore parking availability, Dubai travel cost calculators, telescope eyepiece comparisons, koi passport services, and more. All services are deterministic, public‑log‑driven, and operate without requiring user accounts, emphasizing transparency and AI‑free deterministic logic.
layout: provider
modified: '2026-10-30'
name: rowb-app
nav: Providers
network: true
overview: rowb-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tools, and No Auth.
random_paper: 8
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 21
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
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rowb-app/rowb-app-2026-11-03T142432.png
security:
- kind: authentication
  name: rowb-app Authentication
  slug: rowb-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: rowb-app Domain Security
  slug: rowb-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rowb-app
tags:
- Company
- Artificial Intelligence
- Tools
- No Auth
website: https://rowb.app/
---
