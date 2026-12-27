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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pcv/security/pcv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pcv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.precision-cv.com
- group: company
  title: ''
  type: Blog
  url: https://www.precision-cv.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.precision-cv.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/precision-cv/
created: '2026-07-17'
description: Precision Cardiovascular (PCV) is a UK-based digital-health company advancing cardiovascular care through continuous, AI-powered heart-failure monitoring. Its flagship PULSENSE system pairs an implantable pulmonary-artery-pressure (PAP) sensor insert and a wearable smart chest patch with an AI-powered clinical app that surfaces real-time pressure trends and analytics for clinicians and patients. The platform is designed to catch PAP fluctuations that traditional spot-check measurements miss, including overnight and during activity. PCV PULSENSE is an investigational device under regulatory review (FDA, MHRA, EMA) and is not yet approved for commercial sale. The company was surfaced as a portfolio company of 500 Global and profiled in the API Evangelist network; it publishes no public API, developer portal, or SDK at this time.
image: https://framerusercontent.com/images/DWJloiRFCEKSG6feEW3EXGVzkaI.svg
layout: provider
modified: '2026-07-20'
name: PCV
nav: Providers
network: true
overview: 'PCV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Cardiovascular, and Medical Devices.


  PCV''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pcv/pcv-2026-08-07T191718.png
security:
- kind: domain-security
  name: PCV Domain Security
  slug: pcv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pcv
tags:
- Company
- Healthcare
- Digital Health
- Cardiovascular
- Medical Devices
- Remote Patient Monitoring
- Heart Failure
- Artificial Intelligence
website: https://www.precision-cv.com
---
