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
- group: auth
  href: https://artifacts.apis.io/wx-visionpro/security/wx-visionpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wx-visionpro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wx-visionpro/well-known/wx-visionpro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wx-visionpro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wx-visionpro/llms/wx-visionpro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wx-visionpro-llms.txt
- group: company
  title: ''
  type: Website
  url: https://wx-visionpro.com
created: '2026-07-17'
description: Wuxi Vision Pro Co., Ltd. (无锡蕾明视康科技有限公司, "蕾明视康"), founded in 2010, is a Chinese ophthalmic medical device company that develops, manufactures, and sells intraocular lenses (IOLs) and other high-end ophthalmic consumables, focused on foldable IOL R&D and domestic substitution of imported lenses. Headquartered in Wuxi with a Shanghai branch, and backed by Qiming Venture Partners. No public API or developer surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wx-visionpro.png
layout: provider
modified: '2026-07-21'
name: Wuxi Vision Pro
nav: Providers
network: true
overview: Wuxi Vision Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Ophthalmology, Intraocular Lenses, and Healthcare.
random_paper: 5
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wx-visionpro/wx-visionpro-2026-09-02T171031.png
security:
- kind: domain-security
  name: Wuxi Vision Pro Domain Security
  slug: wx-visionpro-domain-security
  summary_line: TLSv1.3
slug: wx-visionpro
tags:
- Company
- Medical Devices
- Ophthalmology
- Intraocular Lenses
- Healthcare
- China
website: https://wx-visionpro.com
---
