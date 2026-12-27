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
  href: https://artifacts.apis.io/sunnydental/security/sunnydental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunnydental-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunnydental.com
created: '2026-07-17'
description: Sai De Yang Guang Oral Care (赛德阳光口腔) is a dental healthcare chain operating across China, founded in 2007 by orthodontist Zhou Yanheng, formerly a director at Peking University School of Stomatology. It runs roughly 30 clinics across major cities including Beijing, Shanghai, Guangzhou, Shenzhen, Chengdu, Xiamen, Xi'an, Tianjin, Shenyang and Changsha, with nearly 340 treatment chairs, and provides orthodontics (including Invisalign), dental implants, pediatric dentistry, cosmetic dentistry and periodontal treatment. It is a portfolio company of Qiming Venture Partners. The company operates a patient-facing website (appointment booking, clinic locations, expert profiles) and publishes no public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunnydental.png
layout: provider
modified: '2026-07-21'
name: Sai De Yang Guang Oral Care
nav: Providers
network: true
overview: Sai De Yang Guang Oral Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Oral Care, and Orthodontics.
random_paper: 5
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 12.1
      score: 1.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 2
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sai De Yang Guang Oral Care Domain Security
  slug: sunnydental-domain-security
  summary_line: DMARC
slug: sunnydental
tags:
- Company
- Healthcare
- Dental
- Oral Care
- Orthodontics
- Medical
- Clinics
- China
website: https://sunnydental.com
---
