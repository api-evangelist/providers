---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.foxintelligence.io/'', ''status'': 301, ''note'': ''declared website redirects to https://nielseniq.com/global/en/products/digital-purchases/ — a different registrable domain (foxintelligence.io -> nielseniq.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://nielseniq.com/global/en/insights/
- group: auth
  href: https://artifacts.apis.io/foxintelligence/security/foxintelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxintelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foxintelligence.io/
- group: other
  title: NIQ Digital Purchases (formerly Foxintelligence)
  type: ProductPage
  url: https://nielseniq.com/global/en/products/digital-purchases/
- group: start
  title: Foxintelligence customer application
  type: Login
  url: https://app.foxintelligence.io/sign-in
created: '2026-07-17'
description: Foxintelligence was a French e-commerce measurement and consumer-insights company that aggregated anonymized online purchase data from email receipts across millions of e-shoppers to give brands and retailers competitive intelligence on where, when, and how much consumers buy online. It was acquired by NielsenIQ and operates today as the "NIQ Digital Purchases" product; the original www.foxintelligence.io domain now 301-redirects to nielseniq.com. The surviving first-party surface is the customer web application at app.foxintelligence.io (login only). No public API, OpenAPI, SDK, or developer documentation is published; this profile is maintained as an acquired-company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foxintelligence.png
layout: provider
modified: '2026-10-06'
name: Foxintelligence
nav: Providers
network: true
overview: 'Foxintelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, E-Commerce, Consumer Insights, and Retail Data.


  Foxintelligence''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.6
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
screenshot: https://apis.io/screenshots/foxintelligence/foxintelligence-2026-07-25T215057.png
security:
- kind: domain-security
  name: Foxintelligence Domain Security
  slug: foxintelligence-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foxintelligence
tags:
- Company
- Applicative Saas
- E-Commerce
- Consumer Insights
- Retail Data
- Market Research
- Data Analytics
- Panel Data
website: https://www.foxintelligence.io/
---
