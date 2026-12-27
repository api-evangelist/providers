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
  href: https://artifacts.apis.io/hugemed/security/hugemed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugemed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hugemed.net
- group: operate
  title: ''
  type: Support
  url: https://hugemed.net/ContactUs/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hugemed.net/PrivacyPolicy/index.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hugemed.net/LegalNotice/index.html
- group: commercial
  href: https://artifacts.apis.io/hugemed/terms/hugemed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hugemed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hugemed/privacy/hugemed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hugemed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hugemed/eligibility/hugemed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hugemed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hugemed/ai-preferences/hugemed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hugemed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hugemed/data-license/hugemed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hugemed-data-license.yml
created: '2026-07-17'
description: HugeMed (Shenzhen HugeMed Medical Technical Development Co., Ltd.) is a high-tech medical-device manufacturer founded in 2014 and headquartered in Shenzhen, China, specializing in airway management and endoscopic visualization equipment. Its product portfolio spans video laryngoscopes (blade, flexible, and stylet types for emergency, anesthesia, ICU, and educational use), single-use endoscopes for gynecology, ENT, gastroenterology, pulmonology, and urology, reusable ENT and urology endoscopes, and medical image processors. The company operates production facilities exceeding 60,000 square meters, employs roughly 600 people, and serves more than 10,000 medical institutions across 100+ countries. HugeMed is a hardware-first medical-device maker and does not currently publish a public API, developer portal, SDK, or technical integration surface; this profile was surfaced as a portfolio company of Qiming Venture Partners and enriched with company identity and infrastructure probes.
image: https://hugemed.net/uploadfiles/2026/01/20260106143634365.png
layout: provider
modified: '2026-07-19'
name: HugeMed
nav: Providers
network: true
overview: 'HugeMed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Endoscopy, and Airway Management.


  HugeMed''s developer surface includes support and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hugemed/hugemed-2026-07-25T221628.png
security:
- kind: domain-security
  name: HugeMed Domain Security
  slug: hugemed-domain-security
  summary_line: TLSv1.2
slug: hugemed
tags:
- Company
- Medical Devices
- Healthcare
- Endoscopy
- Airway Management
- Video Laryngoscope
- Medical Imaging
- Medical Technology
website: https://hugemed.net
---
