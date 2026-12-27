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
- group: auth
  href: https://artifacts.apis.io/assured-allies/security/assured-allies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assured-allies-domain-security.yml
- group: design
  href: https://artifacts.apis.io/assured-allies/conformance/assured-allies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assured-allies-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assured-allies/llms/assured-allies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assured-allies-llms.txt
- group: company
  title: ''
  type: Website
  url: https://assuredallies.com/
- group: company
  title: ''
  type: About
  url: https://assuredallies.com/company
- group: operate
  title: ''
  type: Contact
  url: https://assuredallies.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assuredallies.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assuredallies.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://assuredallies.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://assuredallies.applytojob.com/apply
- group: other
  title: NeverStop
  type: Product
  url: https://neverstop.com/
- group: other
  title: AgeAssured
  type: Product
  url: https://assured.care/
- group: start
  title: NeverStop member application
  type: Login
  url: https://app.neverstop.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assuredallies/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/assuredallies/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/assuredallies/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/assured-allies-stock
- group: commercial
  href: https://artifacts.apis.io/assured-allies/terms/assured-allies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assured-allies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assured-allies/privacy/assured-allies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assured-allies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assured-allies/eligibility/assured-allies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assured-allies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assured-allies/ai-preferences/assured-allies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assured-allies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assured-allies/data-license/assured-allies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assured-allies-data-license.yml
created: '2026-08-02'
description: 'Assured Allies is an insurtech company founded in 2018 by Roee Nahir and Afik Gal, headquartered in Boston with an office in Tel Aviv, that partners with long-term care insurance carriers to rebuild the LTC category around successful aging. Its platform combines data science, predictive analytics and human coaching across four solution lines — NeverStop Wellness (an integrated wellness and rewards program the company reports reduces claims by roughly 7%), Digital Underwriting (which it says closes policies in about 40 minutes), Product Development for carrier LTCI portfolios, and Distribution Excellence agent enablement. Two consumer-facing programs sit on top of the platform: NeverStop (neverstop.com) for the wellness-motivated 55+ market and AgeAssured (assured.care) for policyholders aging at home. The company raised a $42.5M Series B in 2023 co-led by FinTLV Ventures and Harel Insurance, reports $78M+ raised in total, and works with carriers and programs including EquiTrust
  and CalPERS Long-Term Care. As of this profile Assured Allies publishes no public developer portal, API documentation, or machine-readable API contract; its member application backend is private and authenticated.'
image: https://framerusercontent.com/images/zqowwAhE07vLIKvageFfA5qAo.png
layout: provider
modified: '2026-08-02'
name: Assured Allies
nav: Providers
network: true
overview: Assured Allies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Long-Term Care, and Health.
random_paper: 38
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assured-allies/assured-allies-2026-08-07T161807.png
security:
- kind: domain-security
  name: Assured Allies Domain Security
  slug: assured-allies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assured-allies
tags:
- Company
- Insurance
- Insurtech
- Long-Term Care
- Health
- Aging
- Retirement
- Underwriting
- Wellness
website: https://assuredallies.com/
---
