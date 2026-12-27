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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Trail Fortress provides e‑commerce APIs for product catalog, pricing, and order management.
  name: Trail Fortress API
  slug: trail-fortress-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trailfortress-com/llms/trailfortress-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trailfortress-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trailfortress-com/well-known/trailfortress-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trailfortress-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trailfortress-com/hosts/trailfortress-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trailfortress-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/trailfortress-com/security/trailfortress-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trailfortress-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trailfortress.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trailfortress.com/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://trailfortress.com/brands/k-n/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trailfortress.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trailfortress.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://trailfortress.com/contact/
- group: other
  title: ''
  type: Shipping
  url: https://trailfortress.com/shipping/
- group: other
  title: ''
  type: Returns
  url: https://trailfortress.com/returns/
coverage:
  checked: '2026-11-27'
  detail: Guides page is HTML with no machine‑readable spec, only human documentation.
  evidence:
  - status: 200
    url: https://trailfortress.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Trail Fortress is an online off‑road and truck parts store, operating under the trading name of Simple Business Enterprises Inc. It offers lift kits, shocks, lighting, armor, recovery gear and accessories for trucks, Jeeps and UTVs, with fit‑ment‑checked parts across 26 brands and over a million fitment records. The site emphasizes honest pricing, daily stock updates, and detailed manufacturer‑provided fitment exclusions to ensure customers buy parts that truly fit their vehicles.
image: https://images.trailfortress.com/site/trail-fortress-og.jpg
layout: provider
modified: '2026-11-26'
name: Trail Fortress
nav: Providers
network: true
overview: 'Trail Fortress is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Off-Road, Truck Parts, E-Commerce, Automotive, and Parts.


  Trail Fortress'' developer surface includes documentation, pricing, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trail Fortress Domain Security
  slug: trailfortress-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trailfortress-com
tags:
- Off-Road
- Truck Parts
- E-Commerce
- Automotive
- Parts
website: https://trailfortress.com/
---
