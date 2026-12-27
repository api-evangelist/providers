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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Five Iron Golf store operations.
  name: Five Iron Golf Store API
  slug: five-iron-golf-store-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fiveirongolf/llms/fiveirongolf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiveirongolf-llms.txt
- group: agent
  href: https://artifacts.apis.io/fiveirongolf/well-known/fiveirongolf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fiveirongolf-well-known.yml
- group: other
  href: https://artifacts.apis.io/fiveirongolf/hosts/fiveirongolf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiveirongolf-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiveirongolf/vendors/fiveirongolf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiveirongolf-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiveirongolf.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.fiveirongolf.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiveirongolf.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://fiveirongolf.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.fiveirongolf.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fiveirongolf
- group: auth
  href: https://artifacts.apis.io/fiveirongolf/security/fiveirongolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiveirongolf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiveirongolf.com
created: '2026-12-02'
description: Five Iron Golf provides indoor golf simulators, virtual driving ranges, and event spaces in urban locations. Founded in 2015, the company combines technology and design to make golf accessible, fun, and inclusive for players of all skill levels. Their offerings include simulator rentals, lessons, leagues, tournaments, and a retail store for golf equipment and accessories. The business operates multiple venues in New York and other major cities, focusing on data‑driven swing analysis and community‑building experiences.
image: https://images.contentstack.io/v3/assets/bltc76d48ae1399ca34/blt3124211ca9ab7473/6900639a8d9691600f665351/Icon-over-Text_White.webp
layout: provider
modified: '2026-12-02'
name: Five Iron Golf
nav: Providers
network: true
overview: 'Five Iron Golf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Indoor Golf, Simulator, Virtual Driving Range, and Event.


  Five Iron Golf''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Five Iron Golf Domain Security
  slug: fiveirongolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiveirongolf
tags:
- Company
- Indoor Golf
- Simulator
- Virtual Driving Range
- Event
website: https://fiveirongolf.com
---
