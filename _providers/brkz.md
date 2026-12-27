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
  url: https://brkz.com
- group: company
  title: ''
  type: About
  url: https://brkz.com/en/about-us
- group: operate
  title: ''
  type: Support
  url: https://brkz.com/en/contact-us
- group: company
  title: ''
  type: Blog
  url: https://brkz.com/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://brkz.com/en/login-and-register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brkz.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brkz.com/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/brkz/security/brkz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brkz-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brkz/terms/brkz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brkz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brkz/privacy/brkz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brkz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brkz/eligibility/brkz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brkz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brkz/data-license/brkz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brkz-data-license.yml
created: '2026-07-17'
description: BRKZ is a Saudi Arabian construction-technology company operating a B2B online marketplace for building materials and construction equipment. Positioned as a top online building materials store in the Kingdom of Saudi Arabia (KSA), the platform connects contractors and construction businesses with material suppliers, streamlining procurement and offering nationwide delivery across Saudi Arabia. The bilingual (Arabic and English) storefront lets buyers source construction supplies online, and the company is backed by 500 Global among its investors. This profile was enriched from BRKZ's public web presence; the company runs a private, authenticated API host (api.brkz.com) but does not publish a public developer program, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brkz.png
layout: provider
modified: '2026-07-18'
name: BRKZ
nav: Providers
network: true
overview: 'BRKZ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Building Materials, Construction Technology, and E-Commerce.


  BRKZ''s developer surface includes support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.8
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
screenshot: https://apis.io/screenshots/brkz/brkz-2026-07-25T203938.png
security:
- kind: domain-security
  name: BRKZ Domain Security
  slug: brkz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brkz
tags:
- Company
- Construction
- Building Materials
- Construction Technology
- E-Commerce
- Marketplace
- Procurement
- Logistics
- B2B
- Saudi Arabia
website: https://brkz.com
---
