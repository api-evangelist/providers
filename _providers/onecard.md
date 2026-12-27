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
  href: https://artifacts.apis.io/onecard/security/onecard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onecard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getonecard.app/
- group: company
  title: ''
  type: Blog
  url: https://www.getonecard.app/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.getonecard.app/faq/
- group: start
  title: ''
  type: SignUp
  url: https://apply.getonecard.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getonecard.app/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getonecard.app/legal/privacy/
- group: commercial
  href: https://artifacts.apis.io/onecard/terms/onecard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onecard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onecard/privacy/onecard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onecard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onecard/eligibility/onecard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onecard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onecard/ai-preferences/onecard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onecard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onecard/data-license/onecard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onecard-data-license.yml
created: '2026-07-17'
description: OneCard is a mobile-first metal credit card from India's FPL Technologies, a fintech unicorn that reimagines credit and payments with full-stack, in-house technology. OneCard is issued in partnership with banks including Bank of Baroda, CSB Bank, Federal Bank, SBM Bank, South Indian Bank and Indian Bank, and emphasizes simplicity, transparency and giving control back to the user. FPL Technologies also operates OneScore (credit-score monitoring) and Wizely (savings). Backed by QED Investors, OneCard is a consumer-facing product; as of this profile it publishes no public developer API, developer portal, or API documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onecard.png
layout: provider
modified: '2026-07-20'
name: Onecard
nav: Providers
network: true
overview: 'Onecard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Fintech, Credit Cards, and Payments.


  Onecard''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 12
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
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
screenshot: https://apis.io/screenshots/onecard/onecard-2026-08-07T190305.png
security:
- kind: domain-security
  name: Onecard Domain Security
  slug: onecard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onecard
tags:
- Company
- Credit
- Fintech
- Credit Cards
- Payments
- Banking
- India
- Consumer Finance
website: https://www.getonecard.app/
---
