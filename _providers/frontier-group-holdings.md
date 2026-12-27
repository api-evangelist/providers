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
  href: https://artifacts.apis.io/frontier-group-holdings/security/frontier-group-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontier-group-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flyfrontier.com/
- group: company
  title: ''
  type: Investors
  url: https://ir.flyfrontier.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.flyfrontier.com/
- group: other
  title: ''
  type: TravelAgents
  url: https://www.flyfrontier.com/travel-agents/
- group: other
  title: ''
  type: GroupTravel
  url: https://www.flyfrontier.com/travel/groups/
- group: operate
  title: ''
  type: Help
  url: https://www.flyfrontier.com/help/
- group: company
  title: ''
  type: Blog
  url: https://news.flyfrontier.com/tagfeed/en-us/tags/news,national
created: '2026-05-04'
description: Frontier Group Holdings is the parent company of Frontier Airlines, an ultra low-cost carrier headquartered in Denver, Colorado. The airline operates an Airbus A320-family fleet serving destinations across the United States, Mexico, Canada, the Caribbean, and Latin America. No public self-service developer API or developer portal has been identified; airline distribution and partner integrations are typically handled through GDSs, NDC channels, and direct travel-agent agreements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frontier-group-holdings.png
layout: provider
modified: '2026-05-04'
name: Frontier Group Holdings
nav: Providers
network: true
overview: 'Frontier Group Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Airlines, Aviation, Low Cost Carrier, Travel, and Ultra Low Cost Carrier.


  Frontier Group Holdings'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontier-group-holdings/frontier-group-holdings-2026-06-20T181600.png
security:
- kind: domain-security
  name: Frontier Group Holdings Domain Security
  slug: frontier-group-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frontier-group-holdings
tags:
- Airlines
- Aviation
- Low Cost Carrier
- Travel
- Ultra Low Cost Carrier
website: https://www.flyfrontier.com/
---
