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
  href: https://artifacts.apis.io/easyhealth/security/easyhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.easyhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.easyhealth.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.easyhealth.com/contact-2-0
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easyhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easyhealth.com/privacy
- group: commercial
  href: https://artifacts.apis.io/easyhealth/terms/easyhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easyhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easyhealth/privacy/easyhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easyhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easyhealth/eligibility/easyhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easyhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easyhealth/ai-preferences/easyhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easyhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easyhealth/data-license/easyhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easyhealth-data-license.yml
created: '2026-07-17'
description: EasyHealth is a Los Angeles-based value-based care company that partners with health plans, provider groups, and risk-bearing entities to deliver proactive, in-home and virtual clinical care to Medicare, Medicaid, and Health Exchange members across 40+ states. Its Preventative Care Platform combines a hybrid visit model (in-home medical assistants paired with virtual nurse practitioners), Health Information Exchange integration, and real-time data dashboards for health plans to close HEDIS/care gaps, complete annual wellness visits, run preventive screenings, and manage chronic conditions such as cardiovascular, respiratory, diabetes, kidney, and behavioral health. EasyHealth emphasizes reaching underserved and hard-to-reach populations, claiming roughly 40% member engagement versus traditional sub-10% rates. The company is backed by Anthemis and QED Investors and is profiled here as an API Evangelist network company. EasyHealth publishes no public API, developer portal, or
  SDKs at this time; this profile captures its public identity and web properties.
image: https://cdn.prod.website-files.com/6514a9a971576f72d272d996/6514ad5aa20ba62ec4a8bf8b_61279c03c148106e7fe5f4d9_social%20sharing%20card.jpg
layout: provider
modified: '2026-07-18'
name: Easyhealth
nav: Providers
network: true
overview: 'Easyhealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicare, Value-Based Care, and Preventive Care.


  Easyhealth''s developer surface includes support and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easyhealth/easyhealth-2026-07-25T212714.png
security:
- kind: domain-security
  name: Easyhealth Domain Security
  slug: easyhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easyhealth
tags:
- Company
- Healthcare
- Medicare
- Value-Based Care
- Preventive Care
- Health Insurance
- Care Coordination
- In-Home Care
- Telehealth
- HEDIS
website: https://www.easyhealth.com/
---
