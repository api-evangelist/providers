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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.carnow.com/
- group: company
  title: ''
  type: Blog
  url: https://www.carnow.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.carnow.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.carnow.com/users/sign_in
- group: start
  title: ''
  type: SignUp
  url: https://www.carnow.com/request-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carnow.com/privacy-policy-2/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carnow.com/eula/
- group: company
  title: ''
  type: About
  url: https://www.carnow.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.carnow.com/careers/
- group: auth
  href: https://artifacts.apis.io/carnow/security/carnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carnow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carnow/terms/carnow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carnow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carnow/privacy/carnow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carnow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carnow/eligibility/carnow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carnow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carnow/data-license/carnow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carnow-data-license.yml
created: '2026-07-17'
description: CarNow is an AI-enabled conversion platform built specifically for automotive dealerships, helping them turn more website visitors into leads, more leads into sales, and more buyers into lifelong service customers. Its product suite spans website solutions (AI-powered chat, digital retail, and shop-by-payment experiences), sales follow-up automation (Cruise Control, which prioritizes high-intent shoppers and automates nurture workflows), and service retention (Lane Assist, which drives post-sale engagement and service scheduling). CarNow works with more than 4,000 dealer partners and integrates with major OEM programs including Acura, Audi, BMW, Ford, General Motors, Honda, Hyundai, Kia, Land Rover, and Lexus. The company is headquartered in Raleigh, North Carolina and is backed by Battery Ventures. CarNow does not publish a public developer portal, API reference, or SDKs; its api.carnow.com endpoint is a partner/internal AWS API Gateway that requires authentication.
image: https://www.carnow.com/wp-content/uploads/2026/07/Group-237.png
layout: provider
modified: '2026-07-18'
name: CarNow
nav: Providers
network: true
overview: 'CarNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Digital Retail, Dealership, and Conversational Commerce.


  CarNow''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.11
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carnow/carnow-2026-07-25T204637.png
security:
- kind: domain-security
  name: CarNow Domain Security
  slug: carnow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carnow
tags:
- Company
- Automotive
- Digital Retail
- Dealership
- Conversational Commerce
- Artificial Intelligence
- Lead Generation
- Chat
website: https://www.carnow.com/
---
