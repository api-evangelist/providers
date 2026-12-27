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
  type: Blog
  url: https://biz.trustdock.io/news
- group: company
  title: ''
  type: BlogRSS
  url: https://biz.trustdock.io/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://biz.trustdock.io
- group: commercial
  title: ''
  type: Pricing
  url: https://biz.trustdock.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://biz.trustdock.io/ekyc-free-trial
- group: operate
  title: ''
  type: Support
  url: https://biz.trustdock.io/contact
- group: company
  title: ''
  type: Blog
  url: https://zenn.dev/p/trustdock
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biz.trustdock.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biz.trustdock.io/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://biz.trustdock.io/company
- group: design
  href: https://artifacts.apis.io/trustdock/conformance/trustdock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustdock-conformance.yml
- group: auth
  href: https://artifacts.apis.io/trustdock/security/trustdock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustdock-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trustdock/terms/trustdock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trustdock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trustdock/privacy/trustdock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trustdock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trustdock/compliance/trustdock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trustdock-compliance.yml
- group: other
  href: https://artifacts.apis.io/trustdock/eligibility/trustdock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trustdock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trustdock/ai-preferences/trustdock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trustdock-ai-preferences.yml
created: '2026-07-17'
description: TRUSTDOCK Inc. (株式会社TRUSTDOCK) is a Tokyo-based digital identity and eKYC (electronic Know Your Customer) provider founded in November 2017. The company delivers high-precision, fast, and low-cost online identity verification and digital ID infrastructure via API, serving more than 300 enterprise and government clients across finance, insurance, ride-sharing and car-sharing, telecommunications (MNO/MVNO), real-estate crowdfunding, second-hand/reuse goods, recruitment, matching apps, and public-sector onboarding. TRUSTDOCK offers both browser-based and mobile-app-based verification flows, holds ISMS (ISO 27001) certification and the Japanese PrivacyMark, and participates in the OpenID Foundation Japan KYC Working Group and the FIDO Alliance. Its API documentation is provided to customers under NDA rather than published to a public developer portal.
image: https://biz.trustdock.io/hubfs/TD_TOP.jpg
layout: provider
modified: '2026-10-06'
name: Trustdock
nav: Providers
network: true
overview: 'Trustdock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eKYC, Identity Verification, KYC, and Digital Identity.


  Trustdock''s developer surface includes engineering blog, pricing, signup flow, support, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 20.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trustdock/trustdock-2026-09-02T164419.png
security:
- kind: domain-security
  name: Trustdock Domain Security
  slug: trustdock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustdock
tags:
- Company
- eKYC
- Identity Verification
- KYC
- Digital Identity
- Authentication
- RegTech
- Fintech
- Japan
website: https://biz.trustdock.io
---
