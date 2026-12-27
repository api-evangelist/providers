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
  href: https://artifacts.apis.io/medsci/security/medsci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medsci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medsci.cn
- group: other
  title: ''
  type: Company
  url: https://www.medscihealthcare.com
created: '2026-07-17'
description: MedSci (梅斯医学 / MedSci Healthcare Holdings Limited, HKEX 2415) is a leading online professional physician platform in China, founded in 2012 and headquartered in Shanghai. It connects roughly 2.9 million registered physician users with pharmaceutical and medical device companies through big data and AI, offering physician platform solutions (medical knowledge, clinical study assistance), precision omni-channel marketing, real-world study (RWS) solutions, and the MedSci xAI medical AI agent. Surfaced as a portfolio company of Qiming Venture Partners and added to the API Evangelist network. No public third-party developer API program, OpenAPI/SDK, or developer portal was found; the primary web host is geo-restricted and unreachable for HTTP probing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medsci.png
layout: provider
modified: '2026-07-20'
name: MedSci
nav: Providers
network: true
overview: MedSci is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical, Physician Platform, and Artificial Intelligence.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.4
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
screenshot: https://apis.io/screenshots/medsci/medsci-2026-08-07T172413.png
security:
- kind: domain-security
  name: MedSci Domain Security
  slug: medsci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medsci
tags:
- Company
- Healthcare
- Medical
- Physician Platform
- Artificial Intelligence
- Real-World Evidence
- China
website: https://www.medsci.cn
---
