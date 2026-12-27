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
api_count: 1
apis:
- description: AI‑native transportation management system and freight marketplace API (no public machine‑readable spec discovered)
  name: Freight Tiger API
  slug: freight-tiger-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/freight-tiger/hosts/freight-tiger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freight-tiger-hosts.yml
- group: other
  href: https://artifacts.apis.io/freight-tiger/vendors/freight-tiger-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freight-tiger-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freight-tiger/security/freight-tiger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freight-tiger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freighttiger.com/
created: '2026-12-16'
description: Freight Tiger provides an AI‑native transportation management system (TMS) and freight marketplace that enables shippers, carriers, and logistics providers to manage end‑to‑end freight operations. Their platform offers decision intelligence, real‑time visibility, automated load matching, and analytics to optimize routes, reduce costs, and improve service levels across India and beyond.
image: https://freighttiger.com/ft/og/freight-tiger-share-card.png
layout: provider
modified: '2026-12-16'
name: Freight Tiger
nav: Providers
network: true
overview: Freight Tiger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Freight Marketplace, AI-native, Supply Chain, and Enterprise Shippers.
random_paper: 9
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Freight Tiger Domain Security
  slug: freight-tiger-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freight-tiger
tags:
- Freight Marketplace
- AI-native
- Supply Chain
- Enterprise Shippers
website: https://freighttiger.com/
---
