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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vircle/security/vircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vircle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vircle.com
- group: company
  title: ''
  type: Blog
  url: https://www.vircle.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vircle.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vircle.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vircle.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/vircle/terms/vircle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vircle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vircle/privacy/vircle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vircle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vircle/eligibility/vircle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vircle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vircle/ai-preferences/vircle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vircle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vircle/data-license/vircle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vircle-data-license.yml
created: '2026-07-17'
description: Vircle is a Malaysian family fintech platform, operated by Debit Circles Sdn Bhd, offering a parent app paired with a prepaid card for children so families can give pocket money, assign chores, and teach kids to earn, save, and spend responsibly. It issues a Visa Prepaid Card (Vircle Club) usable at Visa merchants worldwide and a School Card for cafeteria and campus e-store purchases, with real-time spend alerts and parental controls. Card issuance is provided in partnership with Fass Payment Solutions (Fasspay). Vircle is a portfolio company of 500 Global. As a consumer mobile app it publishes no public developer portal, API, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vircle.png
layout: provider
modified: '2026-07-21'
name: Vircle
nav: Providers
network: true
overview: 'Vircle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Prepaid Cards, and Financial Literacy.


  Vircle''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vircle/vircle-2026-09-02T165953.png
security:
- kind: domain-security
  name: Vircle Domain Security
  slug: vircle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vircle
tags:
- Company
- Fintech
- Payments
- Prepaid Cards
- Financial Literacy
- Family
- Kids
- Malaysia
website: https://vircle.com
---
