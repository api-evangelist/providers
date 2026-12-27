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
  url: https://www.zenyum.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zenyum.com/sg-en/smile-academy/
- group: operate
  title: ''
  type: Support
  url: https://zenyum.sg/pages/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenyum.com/sg-en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenyum.com/sg-en/website-terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/zenyum/security/zenyum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenyum-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zenyum/terms/zenyum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenyum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenyum/privacy/zenyum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenyum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenyum/eligibility/zenyum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenyum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zenyum/ai-preferences/zenyum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zenyum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zenyum/data-license/zenyum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenyum-data-license.yml
created: '2026-07-17'
description: Zenyum is a Singapore-founded, direct-to-consumer oral-care and dental company operating across Asia. Its flagship product is ZenyumClear invisible braces (clear aligners) delivered through a network of partner clinics, alongside a broader oral-care line that includes ZenyumSonic electric toothbrushes, ZenyumBright whitening strips, serums and pens, toothpastes, water flossers and floss. Zenyum sells online and through retail across Singapore, Hong Kong, Taiwan, Malaysia, Indonesia, Thailand, Vietnam and Japan, and is backed by venture investors including Partech. As of this profile the company operates consumer e-commerce and clinic-partner surfaces but publishes no public developer portal, API documentation, or GitHub organization; this record captures its verifiable public web and domain security footprint.
image: https://www.zenyum.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Zenyum
nav: Providers
network: true
overview: 'Zenyum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Oral Care, and Clear Aligners.


  Zenyum''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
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
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenyum/zenyum-2026-09-02T171630.png
security:
- kind: domain-security
  name: Zenyum Domain Security
  slug: zenyum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zenyum
tags:
- Company
- Healthcare
- Dental
- Oral Care
- Clear Aligners
- Consumer Health
- E-Commerce
- Direct to Consumer
- Singapore
website: https://www.zenyum.com/
---
