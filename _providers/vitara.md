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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vitara/security/vitara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitara.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitara.com/privacy
- group: company
  title: ''
  type: Website
  url: https://vitara.com
- group: other
  href: https://artifacts.apis.io/vitara/privacy/vitara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitara-privacy-policy.yml
created: '2026-07-17'
description: Vitara (Vitara Biomedical) is a Philadelphia-based medical technology company developing EXTEND, an investigational neonatal support platform that surrounds extremely premature newborns in a fluid-filled, fetal-physiology-modeled environment for their first 28 days, delaying the stress of early air exposure so vital organs can continue to develop. The company aims to improve survival and reduce long-term complications for infants born as early as 22 weeks gestation. Surfaced in the API Evangelist network as a Khosla Ventures portfolio company; Vitara publishes no public API, developer portal, or documentation, and its technology has not received U.S. FDA market clearance.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vitara.png
layout: provider
modified: '2026-07-21'
name: Vitara
nav: Providers
network: true
overview: Vitara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Technology, Medical Devices, Neonatal Care, and Healthcare.
random_paper: 7
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitara/vitara-2026-09-02T170119.png
security:
- kind: domain-security
  name: Vitara Domain Security
  slug: vitara-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vitara
tags:
- Company
- Medical Technology
- Medical Devices
- Neonatal Care
- Healthcare
- Biotechnology
- Premature Birth
website: https://www.vitara.com/
---
