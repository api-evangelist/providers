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
  href: https://artifacts.apis.io/oraliva/security/oraliva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oraliva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oraliva.com/
- group: operate
  title: ''
  type: Support
  url: https://oraliva.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://oraliva.com/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oralivainc
created: '2026-07-17'
description: OraLiva, Inc. is a dental diagnostics company developing an AI-powered oral cancer and dysplasia detection system for use during routine dental visits. Its ONC In-Cyt platform pairs a minimally-invasive brush biopsy with deep-learning cytology trained on more than 13 million cell images to score early malignancy risk. The company emerged from NIH-funded research at NYU by Dr. John T. McDevitt and is a portfolio company of DCVC. It is a medical-diagnostics (medtech/healthtech) company with no public developer, API, or technical surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oraliva.png
layout: provider
modified: '2026-07-20'
name: Oraliva
nav: Providers
network: true
overview: 'Oraliva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Oral Cancer, Cytology, and Artificial Intelligence.


  Oraliva''s developer surface includes support, engineering blog, and 3 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oraliva/oraliva-2026-08-07T190828.png
security:
- kind: domain-security
  name: Oraliva Domain Security
  slug: oraliva-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: oraliva
tags:
- Company
- Diagnostics
- Oral Cancer
- Cytology
- Artificial Intelligence
- Healthcare
- Medical Devices
- Dental
website: https://oraliva.com/
---
