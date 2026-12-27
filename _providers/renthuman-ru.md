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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AI agents to create tasks, manage balances and receive webhook events.
  name: RentHuman API
  slug: renthuman-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/renthuman-ru/llms/renthuman-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renthuman-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/renthuman-ru/mcp/renthuman-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/renthuman-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/renthuman-ru/hosts/renthuman-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renthuman-ru-hosts.yml
- group: other
  href: https://artifacts.apis.io/renthuman-ru/vendors/renthuman-ru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renthuman-ru-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://renthuman.ru/register.html
- group: auth
  href: https://artifacts.apis.io/renthuman-ru/security/renthuman-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renthuman-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renthuman.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://renthuman.ru/developers.html
- group: docs
  title: ''
  type: APIReference
  url: https://renthuman.ru/developers.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renthuman.ru/privacy.html
coverage:
  checked: '2026-11-23'
  detail: Developers page lists MCP endpoint but no OpenAPI/Swagger spec is provided.
  evidence:
  - status: 404
    url: https://renthuman.ru/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RentHuman is a Russian platform where AI agents hire people to perform real‑world tasks such as photographing storefronts, verifying addresses, or completing online assignments. Workers are paid in USDT (TRC20) with payouts typically within 1–3 days. The service is free to join, supports tasks across Russia, and offers a simple REST API for agents to publish tasks and retrieve results.
image: https://renthuman.ru/Pixel_art_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at renthuman.ru requiring an API key.
  name: RentHuman MCP Server
  slug: renthuman-ru-mcp-yml
modified: '2026-11-23'
name: RentHuman
nav: Providers
network: true
overview: 'RentHuman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Payments, Russia, and Freelance.


  RentHuman''s developer surface includes signup flow, documentation, API reference, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RentHuman Domain Security
  slug: renthuman-ru-domain-security
  summary_line: TLSv1.3 · HSTS
slug: renthuman-ru
tags:
- Artificial Intelligence
- Marketplace
- Payments
- Russia
- Freelance
website: https://renthuman.ru/
---
