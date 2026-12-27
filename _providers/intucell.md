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
  href: https://artifacts.apis.io/intucell/security/intucell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intucell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.intucellsystems.com
- group: company
  title: ''
  type: CrunchbaseOrganization
  url: https://www.crunchbase.com/organization/intucell
created: '2026-07-17'
description: Intucell was an Israeli self-optimizing network (SON) software company headquartered in Ra'anana, Israel, whose platform let mobile carriers automatically plan, configure, manage, optimize and heal cellular radio access networks in real time as network demand changed. Backed by Bessemer Venture Partners on roughly $6M raised, Intucell was acquired by Cisco Systems for approximately $475M in a deal completed February 25, 2013, and its SON technology was folded into Cisco's mobility and service-provider portfolio (later divested to HCL). The company operates no standalone public developer program or API today; this profile is retained as an acquired-company / VC-portfolio record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intucell.png
layout: provider
modified: '2026-07-19'
name: Intucell
nav: Providers
network: true
overview: Intucell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Self-Optimizing Networks, Mobile Network, and Radio Access Network.
random_paper: 24
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.76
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
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intucell/intucell-2026-07-25T222728.png
security:
- kind: domain-security
  name: Intucell Domain Security
  slug: intucell-domain-security
  summary_line: TLSv1.3
slug: intucell
tags:
- Company
- Telecommunications
- Self-Optimizing Networks
- Mobile Network
- Radio Access Network
- Networking
- Acquired
- Israel
website: http://www.intucellsystems.com
---
