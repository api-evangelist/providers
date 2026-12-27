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
    mcp_server: documented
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Gainful data as described in the schema.
  name: Gainful GraphQL API
  slug: gainful-graphql-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/gainful/llms/gainful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gainful-llms.txt
- group: agent
  href: https://artifacts.apis.io/gainful/mcp/gainful-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gainful-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gainful/well-known/gainful-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gainful-well-known.yml
- group: other
  href: https://artifacts.apis.io/gainful/hosts/gainful-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gainful-hosts.yml
- group: other
  href: https://artifacts.apis.io/gainful/vendors/gainful-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gainful-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.gainful.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.gainful.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.gainful.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.gainful.com/
- group: auth
  href: https://artifacts.apis.io/gainful/security/gainful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gainful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gainful.com
created: '2026-12-02'
description: Gainful offers performance‑enhancing nutritional supplements designed to support everyday fitness goals. Their products are science‑backed, customizable, and aim to improve energy, recovery, and overall health. The company emphasizes clean ingredients and transparent formulation, catering to athletes and health‑conscious consumers seeking reliable, high‑quality supplements.
image: http://www.gainful.com/cdn/shop/files/gainful.png?v=1745258832
layout: provider
mcp_servers:
- description: Remote MCP server at www.gainful.com.
  name: Gainful MCP Server
  slug: gainful-mcp-yml
modified: '2026-12-02'
name: Gainful
nav: Providers
network: true
overview: 'Gainful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supplements, Proteins, Pre‑Workout, Hydration, and Nutrition.


  Gainful''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 11.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gainful/gainful-2026-12-08T211248.png
security:
- kind: domain-security
  name: Gainful Domain Security
  slug: gainful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gainful
tags:
- Supplements
- Proteins
- Pre‑Workout
- Hydration
- Nutrition
website: https://www.gainful.com
---
