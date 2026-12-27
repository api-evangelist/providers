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
- description: Misprint API for buying and selling trading cards.
  name: Misprint API
  slug: misprint-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/misprint/hosts/misprint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/misprint-hosts.yml
- group: other
  href: https://artifacts.apis.io/misprint/vendors/misprint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/misprint-vendors.yml
- group: auth
  href: https://artifacts.apis.io/misprint/security/misprint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misprint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.misprint.com
coverage:
  checked: '2026-12-22'
  detail: The provider's website offers documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://www.misprint.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: 'Misprint is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.misprint.com/opengraph-image-12gd74?741d78553ca463c1
layout: provider
modified: '2026-12-21'
name: Misprint
nav: Providers
network: true
overview: Misprint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading Cards, Marketplace, TCG Marketplace, and Card Sellers.
random_paper: 6
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Misprint Domain Security
  slug: misprint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: misprint
tags:
- Trading Cards
- Marketplace
- TCG Marketplace
- Card Sellers
website: https://www.misprint.com
---
