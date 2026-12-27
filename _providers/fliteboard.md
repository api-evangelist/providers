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
- description: API for Fliteboard services, referenced via GraphQL endpoint at https://fliteboard.com/api/graphql. No OpenAPI spec found; documentation is limited.
  name: Fliteboard API
  slug: fliteboard-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fliteboard/llms/fliteboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fliteboard-llms.txt
- group: agent
  href: https://artifacts.apis.io/fliteboard/well-known/fliteboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fliteboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/fliteboard/hosts/fliteboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fliteboard-hosts.yml
- group: other
  href: https://artifacts.apis.io/fliteboard/vendors/fliteboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fliteboard-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.fliteboard.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://fliteboard.com/blogs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://fliteboard.com/pages/quickstart
- group: auth
  href: https://artifacts.apis.io/fliteboard/security/fliteboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fliteboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fliteboard.com/
created: '2026-12-02'
description: Fliteboard designs and manufactures premium electric hydrofoil boards, offering a range of models such as the Flite AIR, PRO, ULTRA L2 and the Fliteboard PRO. The company provides a complete ecosystem including boards, eFoil systems, wings, accessories, and a support network for dealers and riders. Their website features product specifications, purchasing options, technical guides, a dealer directory, and a blog with news and events, reflecting a focus on innovative water sports technology and sustainable electric propulsion.
image: https://cdn.shopify.com/s/files/1/0527/1358/6888/files/FLITE-LOGO-1_bbf7b7c3-5324-43b0-ab4d-9dffd3f62891.png?v=1625637416
layout: provider
modified: '2026-12-02'
name: Fliteboard
nav: Providers
network: true
overview: 'Fliteboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hydrofoil, Electric, Water Sports, and Boards.


  Fliteboard''s developer surface includes support, getting-started guide, and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/fliteboard/fliteboard-2026-12-08T205942.png
security:
- kind: domain-security
  name: Fliteboard Domain Security
  slug: fliteboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fliteboard
tags:
- Company
- Hydrofoil
- Electric
- Water Sports
- Boards
website: https://fliteboard.com/
---
