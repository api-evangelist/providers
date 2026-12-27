---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 25.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Live GraphQL endpoint backing the Let''s Do This consumer marketplace. Discovered by probe, not published as a developer product: no documentation, no published schema, no documented authentication and'
  name: Let's Do This GraphQL (undocumented)
  slug: lets-do-this-graphql-undocumented
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.letsdothis.com/press
- group: auth
  href: https://artifacts.apis.io/lets-do-this/security/lets-do-this-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lets-do-this-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.letsdothis.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.letsdothis.com/
- group: agent
  href: https://artifacts.apis.io/lets-do-this/llms/lets-do-this-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lets-do-this-llms.txt
created: '2026-07-17'
description: 'Let''s Do This is an endurance-events marketplace where participants discover and register for mass-participation sport — marathons, road races, trail runs, triathlons, obstacle races and cycling events — across the United Kingdom and the United States. The platform covers event discovery, entry purchase and entry management, team entries, memberships, referral credits and discount codes, and it works with event organisers and charity partners who list and sell places through it. Backed by EQT Ventures. As of July 2026 Let''s Do This publishes no public API program: there is no developer portal, API documentation, machine-readable specification, SDK or webhook surface. A live but undocumented GraphQL endpoint backs the consumer marketplace with introspection disabled.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lets-do-this.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.letsdothis.com over HTTP; 1 tool listed.
  name: Let's Do This MCP Server
  slug: lets-do-this
modified: '2026-10-06'
name: Let's Do This
nav: Providers
network: true
overview: 'Let''s Do This is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness Tech, Endurance Sports, Event, and Event Registration.


  Let''s Do This'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lets-do-this/lets-do-this-2026-07-25T224933.png
security:
- kind: domain-security
  name: Let's Do This Domain Security
  slug: lets-do-this-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lets-do-this
tags:
- Company
- Fitness Tech
- Endurance Sports
- Event
- Event Registration
- Marketplace
- Ticketing
- Consumer
website: https://www.letsdothis.com/
---
