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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bizzon/security/bizzon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizzon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mews.com/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/agent-cash-ltd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bizzon-ltd
created: '2026-07-17'
description: BIZZON (formerly AgentCASH) was a London-based hospitality and restaurant technology company founded in 2015, offering an end-to-end point-of-sale (POS) and payments platform for the food-and-beverage and hospitality sector. Its suite spanned sales/ordering tools, business intelligence, and fully certified cloud-hosted omnichannel payment technology, letting operators manage online orders, payments, menus, inventory, staff, and loyalty. Backed by Techstars, Mews, and Ascension, BIZZON was acquired by hospitality cloud platform Mews in March 2022 and its product and infrastructure have since been folded into Mews; the former developer surface (developers.bizzon.com), status page, and the agentcash.com domain are no longer live, and the your.bizzon.com portal now redirects to pos.mews.com. This profile is retained as a historical provider/company record. No independent live API or developer surface remains to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bizzon.png
layout: provider
modified: '2026-07-18'
name: BIZZON
nav: Providers
network: true
overview: BIZZON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Point-of-Sale, Payments, and Restaurant.
random_paper: 28
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.66
  coverage:
    artifact_dirs: 3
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bizzon/bizzon-2026-07-25T203222.png
security:
- kind: domain-security
  name: BIZZON Domain Security
  slug: bizzon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bizzon
tags:
- Company
- Hospitality
- Point-of-Sale
- Payments
- Restaurant
- Acquired
website: https://www.mews.com/
---
