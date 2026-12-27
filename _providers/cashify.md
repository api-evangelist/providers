---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cashify.in/feed
- group: company
  title: ''
  type: Website
  url: https://www.cashify.in/
- group: company
  title: ''
  type: About
  url: https://www.cashify.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.cashify.in/articles
- group: operate
  title: ''
  type: Support
  url: https://www.cashify.in/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cashify.in/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashify.in/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.cashify.in/career
- group: company
  title: ''
  type: Partners
  url: https://www.cashify.in/partner-with-us
- group: auth
  href: https://artifacts.apis.io/cashify/security/cashify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cashify/terms/cashify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cashify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cashify/privacy/cashify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cashify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cashify/eligibility/cashify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cashify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cashify/ai-preferences/cashify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cashify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cashify/data-license/cashify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cashify-data-license.yml
created: '2026-07-17'
description: Cashify is an Indian re-commerce platform for buying, selling, and repairing used and refurbished consumer electronics — smartphones, laptops, tablets, and other gadgets. Founded in 2013 and headquartered in Gurugram, the company provides instant online price quotes, free doorstep pickup with on-the-spot payment for devices sold to it, and sells certified refurbished devices backed by warranty. Alongside its consumer website and mobile apps, Cashify operates a network of physical retail stores across India, runs device repair services, and offers a partner program for retailers. It is backed by Bessemer Venture Partners among other investors. This profile was added to the API Evangelist network as a company lead and has been enriched with identity and domain-security artifacts.
image: https://s3.cashify.in/imageLibrary/57f7843958b70-logo_cashify.png
layout: provider
modified: '2026-10-06'
name: Cashify
nav: Providers
network: true
overview: 'Cashify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Recommerce, Electronics, and Refurbished.


  Cashify''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/cashify/cashify-2026-07-25T204725.png
security:
- kind: domain-security
  name: Cashify Domain Security
  slug: cashify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cashify
tags:
- Company
- Consumer
- Recommerce
- Electronics
- Refurbished
- Marketplace
- Smartphones
- Retail
- India
- Repair
website: https://www.cashify.in/
---
