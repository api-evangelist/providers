---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an assistant read an Avocart household (diets, targets, activity, recipes, cart, food log, orders), suggest and adapt meals, log food, '
  name: Avocart MCP Server
  slug: avocart-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/avocart-io/plans/avocart-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avocart-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/avocart-io/authentication/avocart-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avocart-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avocart-io/scopes/avocart-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avocart-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/avocart-io/conformance/avocart-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avocart-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avocart-io/llms/avocart-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avocart-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/avocart-io/well-known/avocart-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avocart-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/avocart-io/hosts/avocart-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/avocart-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/avocart-io/integrations/avocart-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/avocart-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/avocart-io/security/avocart-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avocart-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avocart.io/
- group: docs
  title: ''
  type: Documentation
  url: https://avocart.io/assistants
- group: start
  title: ''
  type: GettingStarted
  url: https://avocart.io/connect
- group: company
  title: ''
  type: Blog
  url: https://avocart.io/blog
- group: operate
  title: ''
  type: Support
  url: https://avocart.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avocart.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avocart.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://avocart.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://avocart.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://avocart.io/mcp
  - status: 200
    url: https://avocart.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Avocart, made by Waypost LLC of Los Angeles, is an iPhone meal planning app that plans meals around each household member's daily activity (from Apple Health, WHOOP or Oura), goals and diet, computes per-serving nutrition from USDA nutrient data, and sends groceries to Instacart as one shopping list. It runs a remote MCP server (Streamable HTTP, OAuth with in-app approval) so ChatGPT, Claude, Cursor, VS Code and other MCP assistants can read the household, suggest and adapt meals, log food and fill the cart, but never place an order or pay.
image: https://avocart.io/media/share-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at avocart.io over streamable HTTP requiring OAuth.
  name: Avocart MCP Server
  slug: io-avocart-avocart
modified: '2026-12-24'
name: Avocart
nav: Providers
network: true
overview: 'Avocart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Planning, Nutrition, Groceries, and Health.


  Avocart''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 13 more developer resources.'
plans:
- name: Avocart Plans Pricing
  plan_count: 1
  slug: avocart-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Avocart Rate Limits
  slug: avocart-io-rate-limits
scopes:
- name: Avocart Scopes
  scope_count: 1
  slug: avocart-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 12.1
      score: 28.5
      weight: 0.15
    base: 24.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Avocart Authentication
  slug: avocart-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Avocart Domain Security
  slug: avocart-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avocart-io
tags:
- Company
- Meal Planning
- Nutrition
- Groceries
- Health
- MCP
- Consumer
- Mobile App
website: https://avocart.io/
---
