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
  type: Blog
  url: https://www.heyerglobal.com/blog/
- group: auth
  href: https://artifacts.apis.io/aeonmed/security/aeonmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeonmed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aeonmed.com
- group: operate
  title: ''
  type: Support
  url: https://www.aeonmed.com/english61a7.html?c=category&catid=23
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beijing-aeonmed-ltd.
created: '2026-07-17'
description: Beijing Aeonmed Co., Ltd. is a Chinese medical device manufacturer founded in 2001 and headquartered in Fengtai District, Beijing. Aeonmed researches, designs, and manufactures anesthesia and respiratory equipment for operating rooms and intensive care units, including anesthesia machines, ICU and emergency/transport ventilators, operating tables, surgical lights, ceiling pendants, patient monitors, infusion and syringe pumps, homecare CPAP/BiPAP devices, high-flow oxygen therapy, and digital OR/ICU system solutions. 61 of its products carry EU CE certification and its equipment is sold in more than 160 countries. In 2019 Aeonmed acquired HEYER Medical AG of Germany. The company is a portfolio company of Qiming Venture Partners. Aeonmed publishes no public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aeonmed.png
layout: provider
modified: '2026-10-06'
name: aeonmed
nav: Providers
network: true
overview: 'aeonmed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Anesthesia, and Ventilators.


  aeonmed''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeonmed/aeonmed-2026-07-25T181720.png
security:
- kind: domain-security
  name: aeonmed Domain Security
  slug: aeonmed-domain-security
  summary_line: TLSv1.2 · HSTS
slug: aeonmed
tags:
- Company
- Medical Devices
- Healthcare
- Anesthesia
- Ventilators
- Respiratory
- Medical Equipment
- Operating Room
- Intensive Care
website: https://www.aeonmed.com
---
