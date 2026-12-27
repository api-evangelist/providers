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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://edgemarkets.io
- group: company
  title: ''
  type: Blog
  url: https://edgemarkets.io/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgemarkets.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/edge-markets/security/edge-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edge-markets-domain-security.yml
created: '2026-07-17'
description: EDGE Markets builds financial infrastructure for high-throughput gaming and trading environments, positioning itself as the "financial backbone for a new asset class." Its product line spans EDGE Boost, a high-limit debit platform (up to a $1,000,000 daily limit) with built-in responsible-gaming controls and activity tracking; EDGE Connect, a private payment rail and closed-loop settlement layer that replaces traditional consumer card networks to cut transaction costs and chargebacks; and EDGE Pro, a banking platform (in development) for market makers and institutional investors. The company has raised a $29.2M Series A and partners with gaming and betting operators. As of this profile the company publishes a marketing and newsroom presence only — no public API, developer portal, or technical documentation surface has been found.
image: https://framerusercontent.com/images/Pc0NP2jabl2xKaBjcfJw1VghSQ.png
layout: provider
modified: '2026-07-19'
name: Edge Markets
nav: Providers
network: true
overview: 'Edge Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Payment Infrastructure, and Gaming.


  Edge Markets'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.02
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edge-markets/edge-markets-2026-07-25T212824.png
security:
- kind: domain-security
  name: Edge Markets Domain Security
  slug: edge-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edge-markets
tags:
- Company
- Fintech
- Payments
- Payment Infrastructure
- Gaming
- Debit Cards
- Settlement
- Responsible Gaming
- Institutional Banking
website: https://edgemarkets.io
---
