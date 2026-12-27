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
  href: https://artifacts.apis.io/inofab/security/inofab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inofab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inofab.health/
- group: operate
  title: ''
  type: Support
  url: https://inofabhealth.atlassian.net/servicedesk/customer/portal/13/group/42/create/155
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inofab.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inofab.health/term-of-use
- group: commercial
  href: https://artifacts.apis.io/inofab/terms/inofab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inofab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inofab/privacy/inofab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inofab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inofab/eligibility/inofab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inofab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inofab/ai-preferences/inofab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inofab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inofab/data-license/inofab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inofab-data-license.yml
created: '2026-07-17'
description: Inofab Health (a Clario company) is a digital respiratory health company headquartered in Ankara, Turkey, building connected spirometry and inhaler devices with cloud software for the home-based and clinical management of chronic respiratory conditions including asthma, COPD, and cystic fibrosis. Its product line spans the SpiroHome Personal portable ultrasonic spirometer, the SpiroClinic Pro and SpiroClinic Compact clinical-grade spirometers with EHR integration, the SpiroCloud web dashboard that collects and analyzes data from all connected SpiroHome and SpiroClinic devices, and the SpiroHaler smart inhaler attachments for medication adherence. Inofab was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment; it does not currently publish a public developer portal, API documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inofab.png
layout: provider
modified: '2026-07-19'
name: Inofab
nav: Providers
network: true
overview: 'Inofab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Respiratory, Spirometry, and Medical Devices.


  Inofab''s developer surface includes support and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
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
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/inofab/inofab-2026-07-25T222511.png
security:
- kind: domain-security
  name: Inofab Domain Security
  slug: inofab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inofab
tags:
- Company
- Digital Health
- Respiratory
- Spirometry
- Medical Devices
- Remote Patient Monitoring
- Connected Devices
- Healthcare
website: https://www.inofab.health/
---
