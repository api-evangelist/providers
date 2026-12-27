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
- group: other
  href: https://artifacts.apis.io/arrailgroup/hosts/arrailgroup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arrailgroup-hosts.yml
- group: auth
  href: https://artifacts.apis.io/arrailgroup/security/arrailgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrailgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arrailgroup.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.arrailgroup.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Arrail Group (瑞尔集团) is one of the largest privately owned dental service providers in China, operating premium Arrail Dental clinics and the Rytime Dental (瑞泰口腔) network across major Chinese cities. The company delivers general dentistry, orthodontics, implants, and pediatric dental care through directly operated clinics and hospitals. It is listed on the Hong Kong Stock Exchange and counts Qiming Venture Partners among its investors. Arrail Group was added to the API Evangelist network as a Qiming portfolio company; it is a consumer healthcare provider and publishes no public developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arrailgroup.png
layout: provider
modified: '2026-07-18'
name: Arrail Group
nav: Providers
network: true
overview: Arrail Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Dental Services, and China.
random_paper: 32
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 9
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
  previous_composite: 3.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/arrailgroup/arrailgroup-2026-07-25T201300.png
security:
- kind: domain-security
  name: Arrail Group Domain Security
  slug: arrailgroup-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: arrailgroup
tags:
- Company
- Dental
- Healthcare
- Dental Services
- China
- Qiming Portfolio
website: https://www.arrailgroup.com
---
