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
  type: Website
  url: https://www.fifoplus.com
- group: company
  title: ''
  type: About
  url: https://www.fifoplus.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.fifoplus.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.fifoplus.com/customer/account/create/
- group: start
  title: ''
  type: Login
  url: https://www.fifoplus.com/customer/account/login/
- group: operate
  title: ''
  type: Support
  url: https://www.fifoplus.com/helpdesk/ticket/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.fifoplus.com/faqs/
- group: operate
  title: ''
  type: Contact
  url: https://www.fifoplus.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fifoplus.com/terms-and-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fifoplus.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/fifoplus/security/fifoplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fifoplus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fifoplus/terms/fifoplus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fifoplus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fifoplus/privacy/fifoplus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fifoplus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fifoplus/eligibility/fifoplus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fifoplus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fifoplus/data-license/fifoplus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fifoplus-data-license.yml
created: '2026-07-17'
description: FIFOplus is a B2B smart-procurement marketplace for the HORECA sector (hotels, restaurants, cafes, and catering) in Saudi Arabia, connecting food-service buyers with suppliers across a webstore and mobile app that lists more than 5,000 food and non-food items spanning meat, seafood, dairy, produce, frozen goods, condiments, beverages, packaging, and cleaning supplies. The platform layers ordering, real-time order tracking, inventory, menu, and finance optimization with AI and integrates with point-of-sale systems and credit-terms payment. Founded in 2021 and headquartered in Jeddah, FIFOplus operates across Jeddah, Makkah, Riyadh, and Taif and is backed by the Sanabil 500 MENA Seed Accelerator (500 Global) and Palm Ventures. This profile is maintained by the API Evangelist network; FIFOplus publishes no public developer API, OpenAPI, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fifoplus.png
layout: provider
modified: '2026-07-19'
name: FIFOplus
nav: Providers
network: true
overview: 'FIFOplus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Food and Beverage, B2B, and Marketplace.


  FIFOplus'' developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/fifoplus/fifoplus-2026-07-25T214431.png
security:
- kind: domain-security
  name: FIFOplus Domain Security
  slug: fifoplus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fifoplus
tags:
- Company
- Procurement
- Food and Beverage
- B2B
- Marketplace
- E-Commerce
- HORECA
- Supply Chain
- Saudi Arabia
- Restaurant
website: https://www.fifoplus.com
---
