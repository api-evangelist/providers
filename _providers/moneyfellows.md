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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://moneyfellows.com/
- group: company
  title: ''
  type: About
  url: https://moneyfellows.com/en-us/about-us-page/
- group: company
  title: ''
  type: Blog
  url: https://moneyfellows.com/en-us/3elmelgeib-home/
- group: operate
  title: ''
  type: Support
  url: https://moneyfellows.com/en-us/contact-us-page/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneyfellows.com/en-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moneyfellows.com/en-us/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://moneyfellows.onelink.me/zsgo/fqexpvc0
- group: auth
  href: https://artifacts.apis.io/moneyfellows/security/moneyfellows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneyfellows-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/moneyfellows/terms/moneyfellows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moneyfellows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moneyfellows/privacy/moneyfellows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moneyfellows-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moneyfellows/eligibility/moneyfellows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moneyfellows-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moneyfellows/ai-preferences/moneyfellows-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moneyfellows-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moneyfellows/data-license/moneyfellows-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moneyfellows-data-license.yml
created: '2026-07-17'
description: Money Fellows is an Egyptian fintech, founded in 2018 and regulated by the Central Bank of Egypt, that digitizes the traditional rotating savings and credit association (ROSCA / "gam'eya") model as a mobile app. Members join Money Circles to save together and access interest-free funds on flexible 6, 10, or 12-month plans of up to 1.2M EGP, and can spend and save through a prepaid Money Fellows Mastercard. The service is Sharia-compliant (Official Fatwa No. 46205 from the Egyptian Dar Al Iftaa) and has served millions of users while raising roughly $60M across its funding rounds, including a 2025 Series B first close backed by investors such as Partech. Money Fellows is a consumer mobile application and does not publish a public developer API, developer portal, or programmatic integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moneyfellows.png
layout: provider
modified: '2026-07-20'
name: Moneyfellows
nav: Providers
network: true
overview: 'Moneyfellows is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Savings, and ROSCA.


  Moneyfellows'' developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 11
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
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moneyfellows/moneyfellows-2026-08-07T184154.png
security:
- kind: domain-security
  name: Moneyfellows Domain Security
  slug: moneyfellows-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moneyfellows
tags:
- Company
- Financial Services
- Fintech
- Savings
- ROSCA
- Egypt
- Personal Finance
- Prepaid Cards
- Mobile App
website: https://moneyfellows.com/
---
