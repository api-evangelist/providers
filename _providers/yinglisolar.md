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
  href: https://artifacts.apis.io/yinglisolar/security/yinglisolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yinglisolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.yinglisolar.com/en/
created: '2026-07-17'
description: Yingli Energy Development Co., Ltd. (Yingli Solar) is one of the earliest companies in China to commit to the photovoltaic industry, operating as an integrated photovoltaic smart-energy solution provider spanning technology research and development, smart manufacturing of high-efficiency solar PV modules (PANDA 3.0 and YLM 3.0 series), and the development, construction, and operation of power stations for residential, commercial, and utility-scale applications. The company was surfaced as a portfolio company of balderton-capital and added to the API Evangelist network. As a solar-hardware manufacturer, Yingli publishes no public developer API, SDK, or developer portal; its only online service surfaces are a product anti-counterfeiting verification tool and product-specification downloads.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yinglisolar.png
layout: provider
modified: '2026-07-21'
name: yinglisolar
nav: Providers
network: true
overview: yinglisolar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Photovoltaics, Renewable Energy, and Manufacturing.
random_paper: 37
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yinglisolar/yinglisolar-2026-09-02T171436.png
security:
- kind: domain-security
  name: yinglisolar Domain Security
  slug: yinglisolar-domain-security
  summary_line: TLSv1.2
slug: yinglisolar
tags:
- Company
- Solar
- Photovoltaics
- Renewable Energy
- Manufacturing
- Energy
website: http://www.yinglisolar.com/en/
---
