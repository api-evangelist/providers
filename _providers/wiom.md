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
- group: company
  title: ''
  type: Blog
  url: https://wiom.in/blog/
- group: company
  title: ''
  type: Website
  url: https://wiom.in/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wiom/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Wiom_Official
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wiom_official/
- group: auth
  href: https://artifacts.apis.io/wiom/security/wiom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiom-domain-security.yml
created: '2026-07-17'
description: 'Wiom is an Indian consumer internet company offering recharge-based home broadband: shared WiFi delivered over a community mesh network so households can pay only for the internet they actually use, without a mobile-data plan or a traditional fixed-line broadband contract. It was surfaced into the API Evangelist network as a portfolio lead of Accel. As of this enrichment pass Wiom operates a consumer marketing website (a React single-page application) but publishes no public developer portal, API documentation, or machine-readable API surface, so this profile carries verified identity and a live domain-security probe rather than API artifacts.'
image: https://wiom.in/wiom_meta_image.png
layout: provider
modified: '2026-10-06'
name: Wiom
nav: Providers
network: true
overview: 'Wiom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Internet, Broadband, and Wi-Fi.


  Wiom''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.22
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 2.2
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
screenshot: https://apis.io/screenshots/wiom/wiom-2026-09-02T170816.png
security:
- kind: domain-security
  name: Wiom Domain Security
  slug: wiom-domain-security
  summary_line: TLSv1.3
slug: wiom
tags:
- Company
- Consumer
- Internet
- Broadband
- Wi-Fi
- Telecommunications
- Connectivity
- India
website: https://wiom.in/
---
