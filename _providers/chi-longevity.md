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
  url: https://chilongevity.com/feed/
- group: company
  title: ''
  type: Website
  url: https://chilongevity.com
- group: start
  title: ''
  type: Portal
  url: https://app.chilongevity.net
- group: start
  title: ''
  type: Login
  url: https://app.chilongevity.net
- group: operate
  title: ''
  type: Support
  url: https://chilongevity.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://chilongevity.zohobookings.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chilongevity.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chilongevity.com/terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/chi-longevity/security/chi-longevity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chi-longevity-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/chi-longevity/terms/chi-longevity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chi-longevity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chi-longevity/privacy/chi-longevity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chi-longevity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chi-longevity/eligibility/chi-longevity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chi-longevity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chi-longevity/ai-preferences/chi-longevity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chi-longevity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chi-longevity/data-license/chi-longevity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chi-longevity-data-license.yml
created: '2026-07-17'
description: Chi Longevity is a Singapore-based longevity medicine and healthy-aging clinic that focuses on biological-age optimization rather than reactive medicine, built on The Maier Method developed by co-founder Professor Andrea Maier. The practice combines precision health mapping (blood panels, genetic and cognitive testing, cardiovascular and metabolic analysis), flagship and specialised longevity programmes, cognitive and physical training, a branded NMN supplement, and ongoing support through health coaching, physician and dietitian consultations, and a client portal. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network; no public developer API is currently published, so this profile carries the company identity, domain-security posture, and published web properties rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chi-longevity.png
layout: provider
modified: '2026-10-06'
name: Chi Longevity
nav: Providers
network: true
overview: 'Chi Longevity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Longevity, Healthcare, Healthy Aging, and Precision Health.


  Chi Longevity''s developer surface includes developer portal, support, signup flow, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 14.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chi-longevity/chi-longevity-2026-07-25T205221.png
security:
- kind: domain-security
  name: Chi Longevity Domain Security
  slug: chi-longevity-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: chi-longevity
tags:
- Company
- Longevity
- Healthcare
- Healthy Aging
- Precision Health
- Wellness
- Singapore
website: https://chilongevity.com
---
