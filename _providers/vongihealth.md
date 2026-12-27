---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.slan-health.com/
- group: company
  title: ''
  type: Website
  url: https://www.vongihealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.slan-health.com/contact-us.html
- group: auth
  href: https://artifacts.apis.io/vongihealth/security/vongihealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vongihealth-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vongihealth/conformance/vongihealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vongihealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vongihealth/conformance/vongihealth-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vongihealth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vongihealth/llms/vongihealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vongihealth-llms.txt
created: '2026-07-17'
description: Vongi Health (芝兰健康, Hangzhou Zhilan Health Co., Ltd., also branded Slan Health) is a Qiming Venture Partners-backed Chinese digital therapeutics company founded in Hangzhou in 2015. Its hepatitis B mother-to-child transmission prevention digital therapeutic (小贝壳) was the first digital therapeutic certified by China's NMPA, and it also operates a sleep specialty (CBT-I) digital therapeutics platform and a DTx CDMO business covering product R&D, clinical research, regulatory registration, and commercial operations. The company publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vongihealth.png
layout: provider
modified: '2026-07-21'
name: Vongi Health (芝兰健康)
nav: Providers
network: true
overview: 'Vongi Health (芝兰健康) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Therapeutics, Digital Health, and Hepatitis B.


  Vongi Health (芝兰健康)''s developer surface includes support and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 9.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vongihealth/vongihealth-2026-09-02T170235.png
security:
- kind: domain-security
  name: Vongi Health (芝兰健康) Domain Security
  slug: vongihealth-domain-security
  summary_line: TLSv1.2 · HSTS
slug: vongihealth
tags:
- Company
- Healthcare
- Digital Therapeutics
- Digital Health
- Hepatitis B
- Sleep
- Medical Devices
- China
website: https://www.slan-health.com/
---
