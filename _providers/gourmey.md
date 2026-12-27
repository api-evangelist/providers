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
  url: https://www.gourmey.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gourmey.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.gourmey.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gourmey.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gourmey.com/terms
- group: auth
  href: https://artifacts.apis.io/gourmey/security/gourmey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gourmey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gourmey/terms/gourmey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gourmey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gourmey/privacy/gourmey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gourmey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gourmey/eligibility/gourmey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gourmey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gourmey/ai-preferences/gourmey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gourmey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gourmey/data-license/gourmey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gourmey-data-license.yml
created: '2026-07-17'
description: Gourmey is a Paris-based cultivated meat company producing sustainable, cell-cultured meat delights — starting with cultivated foie gras — for an uncompromising and conscious generation. Founded in France and backed by Partech and Point Nine, Gourmey grows real meat directly from animal cells without raising or slaughtering animals, aiming for a lower environmental footprint across the food and agritech sectors. It was added to the API Evangelist network as a venture-portfolio company profile; Gourmey operates a consumer and corporate website but does not publish a public developer API, documentation, or SDK surface at this time.
image: https://framerusercontent.com/assets/c36lBJ5tCgYZGRUIT4QnbSxTnQ.jpg
layout: provider
modified: '2026-07-19'
name: Gourmey
nav: Providers
network: true
overview: 'Gourmey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food & Agritech, Cultivated Meat, Food Tech, and Sustainability.


  Gourmey''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gourmey/gourmey-2026-07-25T220125.png
security:
- kind: domain-security
  name: Gourmey Domain Security
  slug: gourmey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gourmey
tags:
- Company
- Food & Agritech
- Cultivated Meat
- Food Tech
- Sustainability
- Biotechnology
- France
website: https://www.gourmey.com/
---
