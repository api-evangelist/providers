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
  url: https://azmed.co/
- group: company
  title: ''
  type: Blog
  url: https://azmed.co/resources/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://azmed.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azmed.co/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://azmed.co/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/azmed
- group: auth
  href: https://artifacts.apis.io/azmed/security/azmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azmed-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/azmed/terms/azmed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azmed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azmed/privacy/azmed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azmed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azmed/eligibility/azmed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azmed-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/azmed/data-license/azmed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azmed-data-license.yml
created: '2026-07-17'
description: AZmed is a Paris-based medical-imaging AI company whose Rayvolve AI Suite assists radiologists by automatically analyzing X-rays and other studies. Its applications include AZtrauma (fracture detection), AZchest (chest imaging), AZmeasure (anatomical measurements), AZboneage (bone-age assessment) and AZnod (CT nodule detection). The software integrates into existing radiology workflows rather than being exposed as a public developer API, and is deployed across 2,500+ healthcare centers in 55+ countries, analyzing over 15 million X-rays annually, backed by 10+ peer-reviewed publications. As of this profile AZmed does not publish a public REST API, developer portal, SDKs, or OpenAPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azmed.png
layout: provider
modified: '2026-07-18'
name: AZmed
nav: Providers
network: true
overview: 'AZmed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Imaging, Artificial Intelligence, Radiology, and Healthcare.


  AZmed''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/azmed/azmed-2026-07-25T202117.png
security:
- kind: domain-security
  name: AZmed Domain Security
  slug: azmed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: azmed
tags:
- Company
- Medical Imaging
- Artificial Intelligence
- Radiology
- Healthcare
- Diagnostics
- Machine Learning
website: https://azmed.co/
---
