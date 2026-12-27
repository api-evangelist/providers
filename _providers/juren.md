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
  href: https://artifacts.apis.io/juren/security/juren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juren.com
created: '2026-07-17'
description: 'Juren (巨人教育 / Juren Education) is a Chinese comprehensive basic-education training institution founded in 1994 and headquartered in Beijing (Zhongguancun, Haidian District). It is a B2C education and tutoring business — spanning brands such as Juren School, Juren 1-on-1, Xiao Juren, and Juren online school — offering courses in Chinese, English, mathematics, arts, study tours, and seasonal camps, plus education publishing and franchising. It was surfaced as a portfolio company of the venture firm Qiming and added to the API Evangelist network as a stub. Enrichment found NO public developer, API, or technical-integration surface: the historic official domain juren.com does not resolve (DNS), juren.ai is a parked for-sale domain, and juren.cn is a Chinese-language marketing mirror with no developer section. This is a non-API B2C company lead retained for network completeness rather than API artifact enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juren.png
layout: provider
modified: '2026-07-19'
name: juren
nav: Providers
network: true
overview: juren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Training, Tutoring, and EdTech.
random_paper: 28
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juren/juren-2026-08-07T171038.png
security:
- kind: domain-security
  name: juren Domain Security
  slug: juren-domain-security
  summary_line: TLSv1.3
slug: juren
tags:
- Company
- Education
- Training
- Tutoring
- EdTech
- China
- Consumer
- No API
website: https://juren.com
---
