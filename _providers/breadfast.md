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
  href: https://artifacts.apis.io/breadfast/security/breadfast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breadfast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://breadfast.com
- group: company
  title: ''
  type: Blog
  url: https://www.breadfast.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breadfast.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breadfast.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.breadfast.com/careers/
- group: commercial
  href: https://artifacts.apis.io/breadfast/terms/breadfast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breadfast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/breadfast/privacy/breadfast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breadfast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/breadfast/eligibility/breadfast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/breadfast-eligibility.yml
created: '2026-07-17'
description: Breadfast is an Egyptian quick-commerce and online grocery platform, founded in 2017 in Cairo by Mostafa Amin, Muhammad Habib, and Abdallah Nofal. It delivers groceries, freshly baked bread, dairy, fresh produce, ready-to-eat meals, household essentials, pharmacy, and beauty products — more than 7,000 SKUs — to customers in roughly 60 minutes through a vertically integrated network of dark stores and company-owned bakeries, and also operates Breadfast Pay fintech services. The company serves 300,000+ active users across Cairo, Giza, Alexandria, and Mansoura and processes close to a million orders a month. Breadfast runs a consumer WordPress/WooCommerce marketing site and native iOS/Android apps and does not publish a public developer API; this profile tracks the company in the API Evangelist network.
image: https://cdn.breadfast.com/wp-content/uploads/2019/02/cropped-favicon-1-150x150-1-192x192.png
layout: provider
modified: '2026-07-18'
name: Breadfast
nav: Providers
network: true
overview: 'Breadfast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Quick Commerce, Delivery, and E-Commerce.


  Breadfast''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breadfast/breadfast-2026-07-25T203734.png
security:
- kind: domain-security
  name: Breadfast Domain Security
  slug: breadfast-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: breadfast
tags:
- Company
- Grocery
- Quick Commerce
- Delivery
- E-Commerce
- Retail
- Fintech
- Egypt
website: https://breadfast.com
---
