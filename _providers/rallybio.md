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
  href: https://artifacts.apis.io/rallybio/security/rallybio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rallybio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rallybio.com/
- group: company
  title: ''
  type: About
  url: https://rallybio.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://investors.rallybio.com/news-releases
- group: operate
  title: ''
  type: Support
  url: https://rallybio.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rallybio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rallybio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/rallybio/terms/rallybio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rallybio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rallybio/privacy/rallybio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rallybio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rallybio/eligibility/rallybio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rallybio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rallybio/data-license/rallybio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rallybio-data-license.yml
created: '2026-07-17'
description: Rallybio Corporation (NASDAQ RLYB) is a clinical-stage biotechnology company headquartered in New Haven, Connecticut, founded in 2018, developing and commercializing life-transforming therapies for patients with severe and rare diseases. Its pipeline spans maternal-fetal health, complement dysregulation, hematology, and metabolic disorders, led by RLYB116, a differentiated complement component 5 (C5) inhibitor, and RLYB332, a long-acting matriptase-2 (MTP-2) antibody for iron-overload disorders. The company was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network. As a pharmaceutical company it publishes no public developer API, SDK, or machine-readable API surface; this profile captures corporate identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rallybio.png
layout: provider
modified: '2026-07-20'
name: Rallybio
nav: Providers
network: true
overview: 'Rallybio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Rare Disease, and Healthcare.


  Rallybio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/rallybio/rallybio-2026-09-02T152833.png
security:
- kind: domain-security
  name: Rallybio Domain Security
  slug: rallybio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rallybio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Rare Disease
- Healthcare
- Life Sciences
- Clinical Stage
website: https://rallybio.com/
---
