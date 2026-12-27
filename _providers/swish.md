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
  url: https://www.justswish.in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justswish.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justswish.in/terms-of-service
- group: operate
  title: ''
  type: Support
  url: mailto:support@justswish.in
- group: auth
  href: https://artifacts.apis.io/swish/security/swish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swish-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/swish/terms/swish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swish/privacy/swish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swish/eligibility/swish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swish/ai-preferences/swish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swish/data-license/swish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swish-data-license.yml
created: '2026-07-17'
description: Swish (operated by Munchmart Technologies Private Limited) is a Bengaluru-based quick-commerce food delivery startup founded in 2024 that promises meals at your door in ten minutes. It runs a full-stack, vertically integrated model — owning its neighbourhood cloud kitchens ("delight centres"), sourcing and supply chain, proprietary ordering/routing technology, and its own last-mile delivery fleet — operating dense hyperlocal clusters of roughly 1.5–2 km. The company focuses on frequent, lower-ticket occasions such as breakfast, snacks, and late-night meals, and reports around 20,000 orders a day across Bengaluru micro-markets. Swish raised a $38M Series B led by Hara Global and Bain Capital Ventures with participation from Accel, valuing it at $139M post-money and bringing total funding to about $54M. Swish is a consumer mobile-app business and does not publish a public developer API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swish.png
layout: provider
modified: '2026-07-21'
name: Swish
nav: Providers
network: true
overview: 'Swish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food Delivery, Quick Commerce, and Cloud Kitchen.


  Swish''s developer surface includes support and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/swish/swish-2026-09-02T161412.png
security:
- kind: domain-security
  name: Swish Domain Security
  slug: swish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swish
tags:
- Company
- Consumer
- Food Delivery
- Quick Commerce
- Cloud Kitchen
- Last Mile Delivery
- Bengaluru
- India
website: https://www.justswish.in
---
