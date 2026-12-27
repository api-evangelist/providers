---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The agent-facing commerce surface for Cosmos Store, Agnikul's branded merchandise shop, implementing the Universal Commerce Protocol (dev.ucp.shopping) over MCP. Thirteen tools cover catalog search an
  name: Agnikul Cosmos Store Commerce MCP API
  slug: agnikul-cosmos-store-commerce-mcp-api
- description: The read-only storefront JSON endpoints Cosmos Store documents for agents in its own /agents.md and /llms.txt — product JSON at /products/{handle}.json, collection product listings at /collections/{ha
  name: Agnikul Cosmos Store Storefront JSON API
  slug: agnikul-cosmos-store-storefront-json-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://agnikul.in/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.agnikul.in/agents.md
- group: company
  title: ''
  type: Blog
  url: https://agnikul.in/media/
- group: operate
  title: ''
  type: Support
  url: https://agnikul.in/contact-us/
- group: agent
  href: https://artifacts.apis.io/agnikul/mcp/agnikul-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agnikul-mcp.yml
- group: build
  href: https://artifacts.apis.io/agnikul/mcp/agnikul-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agnikul-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agnikul/llms/agnikul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agnikul-llms.txt
- group: agent
  href: https://artifacts.apis.io/agnikul/well-known/agnikul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agnikul-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agnikul/authentication/agnikul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agnikul-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agnikul/scopes/agnikul-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agnikul-scopes.yml
- group: design
  href: https://artifacts.apis.io/agnikul/conventions/agnikul-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agnikul-conventions.yml
- group: design
  href: https://artifacts.apis.io/agnikul/conventions/agnikul-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agnikul-conventions.yml
- group: design
  href: https://artifacts.apis.io/agnikul/errors/agnikul-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agnikul-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/agnikul/rate-limits/agnikul-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agnikul-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agnikul/plans/agnikul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agnikul-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agnikul/lifecycle/agnikul-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agnikul-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agnikul/conformance/agnikul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agnikul-conformance.yml
- group: design
  href: https://artifacts.apis.io/agnikul/data-model/agnikul-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agnikul-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agnikul/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/agnikul/packages/agnikul-packages.yml
  title: ''
  type: Packages
  url: packages/agnikul-packages.yml
- group: auth
  href: https://artifacts.apis.io/agnikul/security/agnikul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agnikul-domain-security.yml
created: '2026-09-12'
description: 'Agnikul Cosmos Private Limited is an Indian aerospace manufacturer and commercial launch service provider founded in 2017 and incubated at the National Centre for Combustion Research and Development at IIT Madras, Chennai. It builds Agnibaan, a configurable small-lift orbital launch vehicle powered by Agnilet — a single-piece, fully 3D-printed semi-cryogenic rocket engine — and flies it from Dhanush (ALP-01), India''s first privately built launchpad, at Satish Dhawan Space Centre. On 30 May 2024 its Agnibaan SOrTeD suborbital demonstrator became the first vehicle to fly from a privately built launchpad in India. Agnikul publishes NO API for its launch business: launch is sold per kilogram through an HTML enquiry form, with no developer portal, no OpenAPI and no mission or manifest API anywhere. What it does publish is a genuine, hand-authored corporate /llms.txt and /llms-full.txt about the launch programme, and — on its Cosmos Store merchandise storefront at shop.agnikul.in
  — a live, anonymous agent-commerce surface: a /.well-known/ucp merchant profile implementing the Universal Commerce Protocol 2026-08-25 and two Model Context Protocol endpoints offering fourteen catalog, cart, checkout, order and policy tools.'
image: https://agnikul.in/wp-content/uploads/2024/06/Agnikul-Logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at shop.agnikul.in.
  name: Agnikul Cosmos Store Model Context Protocol servers
  slug: agnikul-cosmos-store-model-context-protocol-servers
modified: '2026-09-12'
name: Agnikul Cosmos
nav: Providers
network: true
overview: 'Agnikul Cosmos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Launch Services, and Satellite.


  Agnikul Cosmos'' developer surface includes documentation, engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: Agnikul Cosmos Plans Pricing
  plan_count: 0
  slug: agnikul-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Agnikul Cosmos Rate Limits
  slug: agnikul-rate-limits
scopes:
- name: Agnikul Cosmos Scopes
  scope_count: 4
  slug: agnikul-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 16.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agnikul/agnikul-2026-10-11T093133.png
security:
- kind: authentication
  name: Agnikul Cosmos Authentication
  slug: agnikul-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Agnikul Cosmos Domain Security
  slug: agnikul-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: agnikul-build-a-merch-cart
  slug: agnikul-build-a-merch-cart
  url: https://artifacts.apis.io/agnikul/skills/agnikul-build-a-merch-cart.md
- name: agnikul-complete-purchase-safely
  slug: agnikul-complete-purchase-safely
  url: https://artifacts.apis.io/agnikul/skills/agnikul-complete-purchase-safely.md
- name: agnikul-find-mission-merch
  slug: agnikul-find-mission-merch
  url: https://artifacts.apis.io/agnikul/skills/agnikul-find-mission-merch.md
slug: agnikul
tags:
- Company
- Aerospace
- Space
- Launch Services
- Satellite
- Manufacturing
- 3D Printing
- India
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://agnikul.in/
---
