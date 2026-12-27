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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Octovan provides a logistics service platform but does not expose a public developer API.
  name: Octovan API
  slug: octovan-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/octovan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/octovan/hosts/octovan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octovan-hosts.yml
- group: other
  href: https://artifacts.apis.io/octovan/vendors/octovan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octovan-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octovan
- group: auth
  href: https://artifacts.apis.io/octovan/security/octovan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octovan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octovan.com
coverage:
  checked: '2026-12-17'
  detail: Octovan does not provide a public developer API or documentation.
  evidence:
  - status: 200
    url: https://octovan.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Octovan is a Turkish logistics and moving services company offering door‑to‑door transportation of household and office items. It provides fixed‑price guarantees, insurance coverage, and multiple payment options including cash and credit cards. Customers can book moves online, track reservations, and benefit from professional, vetted movers. The platform also offers storage solutions and specialized services for large or fragile items, aiming to simplify the moving experience across Turkey.
layout: provider
modified: '2026-12-17'
name: Octovan
nav: Providers
network: true
overview: Octovan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Moving Services, Turkey, Door-to-Door, and Storage.
random_paper: 2
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Octovan Domain Security
  slug: octovan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: octovan
tags:
- Logistics
- Moving Services
- Turkey
- Door-to-Door
- Storage
website: https://octovan.com
---
