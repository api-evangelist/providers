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
  href: https://artifacts.apis.io/so-sure/security/so-sure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/so-sure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wearesosure.com
- group: operate
  title: ''
  type: Support
  url: https://wearesosure.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/6678f8b504d915650c2aaca0/6763ff51bd6574956c82b83c_OISUK%20Terms%20of%20Business.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beopen.com/terms/uk#uk-terms
- group: commercial
  href: https://artifacts.apis.io/so-sure/terms/so-sure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/so-sure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/so-sure/eligibility/so-sure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/so-sure-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/so-sure/data-license/so-sure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/so-sure-data-license.yml
created: '2026-07-17'
description: So Sure (wearesosure.com), operated by Open Insurance Services UK Limited, was a UK app-based social insurance provider offering mobile phone and home contents insurance, known for a social/peer insurance model that rewarded claim-free groups. It was an early portfolio company of 500 Global. The company has stopped selling new policies and has transitioned its mobile phone cover to the Huddle Insurance brand while continuing to service existing customers. So Sure publishes no public developer program, API, SDK, or technical documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/so-sure.png
layout: provider
modified: '2026-07-21'
name: So Sure
nav: Providers
network: true
overview: 'So Sure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Mobile Insurance, and Contents Insurance.


  So Sure''s developer surface includes support and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/so-sure/so-sure-2026-09-02T160028.png
security:
- kind: domain-security
  name: So Sure Domain Security
  slug: so-sure-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: so-sure
tags:
- Company
- Insurance
- Insurtech
- Mobile Insurance
- Contents Insurance
- Consumer
- United Kingdom
website: https://wearesosure.com
---
