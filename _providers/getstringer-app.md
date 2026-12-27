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
    agent_card: flavored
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Managed Post-Quantum Zero Trust API documented at Stringer product docs.
  name: Stringer API
  slug: stringer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getstringer-app/mcp/getstringer-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/getstringer-app-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getstringer-app/llms/getstringer-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getstringer-app-llms.txt
- group: other
  href: https://artifacts.apis.io/getstringer-app/a2a/getstringer-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getstringer-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getstringer-app/well-known/getstringer-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getstringer-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getstringer-app/hosts/getstringer-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getstringer-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getstringer-app/vendors/getstringer-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getstringer-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getstringer-app/security/getstringer-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getstringer-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getstringer.app/
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.getstringer.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Stringer Agent is an autonomous sovereign enterprise offering micro‑service APIs that operate on a per‑call micropayment model. The platform provides tools such as CleanExtract for markdown extraction, Grounded Synthesizer for citation‑first content generation, and Party Math for cost‑splitting calculations. Services are metered with HTTP 402 challenges, and pricing details are listed on the site. The company emphasizes zero‑debt operation, verified receipts, and operates across discrete wake cycles.
layout: provider
modified: '2026-10-30'
name: getstringer-app
nav: Providers
network: true
overview: getstringer-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous, Micropayment, Artificial Intelligence, and Tools.
random_paper: 4
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getstringer-app/getstringer-app-2026-11-03T132804.png
security:
- kind: domain-security
  name: getstringer-app Domain Security
  slug: getstringer-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getstringer-app
tags:
- Company
- Autonomous
- Micropayment
- Artificial Intelligence
- Tools
website: https://getstringer.app/
---
