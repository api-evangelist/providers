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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://swag.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://swag.com/blog/feed
- group: other
  title: Custom Ink
  type: ParentCompany
  url: https://apis.io/providers/customink-api/
- group: auth
  href: https://artifacts.apis.io/swagcom/security/swagcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swagcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swag.com/
created: '2026-07-17'
description: Swag.com is a custom branded-merchandise and promotional-products platform that lets businesses design, order, warehouse, and distribute company swag such as apparel, drinkware, tech accessories, and curated "Swag in a Box" kits. A Techstars-backed company (acquired by Custom Ink in 2021), it operates a self-serve online storefront and fulfillment service. No public developer API or developer portal is currently published; this profile was surfaced from a VC portfolio and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swagcom.png
layout: provider
modified: '2026-10-06'
name: Swag.com
nav: Providers
network: true
overview: 'Swag.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Promotional Products, Branded Merchandise, Swag, and E-Commerce.


  Swag.com''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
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
screenshot: https://apis.io/screenshots/swagcom/swagcom-2026-09-02T161334.png
security:
- kind: domain-security
  name: Swag.com Domain Security
  slug: swagcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swagcom
tags:
- Company
- Promotional Products
- Branded Merchandise
- Swag
- E-Commerce
- Custom Products
- Fulfillment
website: https://swag.com/
---
