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
    agent_card: flavored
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
    markdown_negotiation: true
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Movie showtimes API providing listings, venues, films, and screening data.
  name: SceneF API
  slug: scenef-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/scenef-com/rules/scenef-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scenef-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scenef-com/conformance/scenef-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scenef-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scenef-com/llms/scenef-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scenef-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scenef-com/a2a/scenef-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scenef-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/scenef-com/hosts/scenef-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scenef-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scenef-com/vendors/scenef-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scenef-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://scenef.com/status
- group: auth
  href: https://artifacts.apis.io/scenef-com/security/scenef-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scenef-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scenef.com/
- group: docs
  title: ''
  type: APIReference
  url: https://scenef.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://scenef.com/agents
- group: operate
  title: ''
  type: Support
  url: https://scenef.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://scenef.com/plan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scenef.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scenef.com/terms
created: '2026-11-23'
description: SceneF provides verified movie showtimes across 78 regions in four states, aggregating data directly from theater box offices and labeling unverified listings. The platform updates daily, offering both chain and independent cinema schedules, and presents the information with rich metadata and images for each film. Users can browse by location, time, or theater, ensuring they have accurate, up-to-date showtime information for planning their movie outings.
image: https://scenef.com/brand/scenef-og.png
layout: provider
modified: '2026-11-23'
name: SceneF
nav: Providers
network: true
overview: 'SceneF publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Movie, Showtimes, Entertainment, Data Aggregation, and US.


  The SceneF catalog on APIs.io includes 1 Spectral governance ruleset.


  SceneF''s developer surface includes API reference, getting-started guide, support, pricing, and 11 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: SceneF API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: scenef-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SceneF Domain Security
  slug: scenef-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scenef-com
tags:
- Movie
- Showtimes
- Entertainment
- Data Aggregation
- US
website: https://scenef.com/
---
