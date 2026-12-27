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
- group: company
  title: ''
  type: BlogRSS
  url: https://news.imotorbike.com/en/feed/
- group: company
  title: ''
  type: Website
  url: https://imotorbike.com
- group: company
  title: ''
  type: Blog
  url: https://news.imotorbike.com/en/
- group: operate
  title: ''
  type: Support
  url: https://imotorbike.com/my/en/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imotorbike.com/my/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imotorbike.com/my/en/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://imotorbike.com/my/en/sign-in/
- group: agent
  href: https://artifacts.apis.io/imotorbike/llms/imotorbike-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imotorbike-llms.txt
- group: auth
  href: https://artifacts.apis.io/imotorbike/security/imotorbike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imotorbike-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/imotorbike/terms/imotorbike-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imotorbike-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imotorbike/privacy/imotorbike-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imotorbike-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imotorbike/eligibility/imotorbike-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imotorbike-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imotorbike/ai-preferences/imotorbike-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imotorbike-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imotorbike/data-license/imotorbike-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imotorbike-data-license.yml
created: '2026-07-17'
description: iMotorbike is a Southeast Asian online marketplace and service platform for buying, selling, and servicing pre-owned motorcycles, operating across Malaysia and Vietnam. Sellers submit their bike details, book a free inspection, receive a quotation, and get paid fast, while iMotorbike handles loan settlement and JPJ ownership transfer on their behalf. Buyers shop iM Certified motorcycles backed by a 170-point inspection, a 12-month warranty, and a 6-day return policy, and can book test rides, inspections, and roadside assistance (iM Rescue) through the platform. Founded in 2017 and backed by 500 Global, Headline, Gobi Partners, and Endeavor Catalyst, iMotorbike closed a US$10M Series A in 2025 to expand across the region. The company runs a consumer-facing web marketplace and an internal admin platform; it does not publish a public developer API.
image: https://news.imotorbike.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: iMotorbike
nav: Providers
network: true
overview: 'iMotorbike is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Motorcycles, Automotive, and E-Commerce.


  iMotorbike''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.6
  provenance: null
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
screenshot: https://apis.io/screenshots/imotorbike/imotorbike-2026-07-25T222137.png
security:
- kind: domain-security
  name: iMotorbike Domain Security
  slug: imotorbike-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imotorbike
tags:
- Company
- Marketplace
- Motorcycles
- Automotive
- E-Commerce
- Southeast Asia
- Malaysia
- Vietnam
- Used Vehicles
- Inspection
website: https://imotorbike.com
---
