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
  href: https://artifacts.apis.io/harmonycares/security/harmonycares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonycares-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harmonycares.com/
- group: company
  title: ''
  type: Blog
  url: https://harmonycares.com/articles/
- group: operate
  title: ''
  type: Support
  url: https://harmonycares.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://harmonycares.com/hcpatient-portal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harmonycares.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harmonycares.com/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/harmonycares/terms/harmonycares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harmonycares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harmonycares/privacy/harmonycares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmonycares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harmonycares/eligibility/harmonycares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harmonycares-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harmonycares/ai-preferences/harmonycares-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harmonycares-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harmonycares/data-license/harmonycares-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harmonycares-data-license.yml
created: '2026-07-17'
description: HarmonyCares is a physician-led, value-based, in-home primary care organization headquartered in Troy, Michigan, and one of the nation's largest house-call practices. It brings primary care, palliative care, and ancillary services such as in-home laboratory, radiology, and comprehensive health assessments directly to older adults living with serious and complex chronic conditions. Operating across roughly a dozen states, HarmonyCares supports more than 70,000 patients through value-based arrangements with Medicare Advantage plans and Medicare ACO programs. The company was surfaced through the API Evangelist network as a General Catalyst portfolio company; it publishes a public marketing site, a patient portal, and corporate policy documents, but no public developer program, API, or SDK was found during enrichment.
image: https://harmonycares.com/wp-content/uploads/harmonycares-logo.svg
layout: provider
modified: '2026-07-19'
name: Harmonycares
nav: Providers
network: true
overview: 'Harmonycares is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Primary Care, and Value-Based Care.


  Harmonycares'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/harmonycares/harmonycares-2026-07-25T220734.png
security:
- kind: domain-security
  name: Harmonycares Domain Security
  slug: harmonycares-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harmonycares
tags:
- Company
- Healthcare
- Home Care
- Primary Care
- Value-Based Care
- Medicare
- Palliative Care
- Telehealth
website: https://harmonycares.com/
---
