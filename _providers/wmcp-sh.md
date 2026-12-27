---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebMCP provides a hosted MCP server with tools for price, stock, and cart actions via a machine-call protocol. Documentation is at https://wmcp.sh/integration/openapi. No machine-readable OpenAPI spec
  name: WebMCP API
  slug: webmcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wmcp-sh/plans/wmcp-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wmcp-sh-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/wmcp-sh/authentication/wmcp-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wmcp-sh-authentication.yml
- group: agent
  href: https://artifacts.apis.io/wmcp-sh/llms/wmcp-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wmcp-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/wmcp-sh/hosts/wmcp-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wmcp-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/wmcp-sh/vendors/wmcp-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wmcp-sh-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wmcp.sh/for/media
- group: auth
  href: https://artifacts.apis.io/wmcp-sh/security/wmcp-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wmcp-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wmcp.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://wmcp.sh/guides
- group: docs
  title: ''
  type: APIReference
  url: https://wmcp.sh/integration/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://wmcp.sh/connect
- group: operate
  title: ''
  type: Support
  url: https://wmcp.sh/privacy
- group: company
  title: ''
  type: Blog
  url: https://alexishearts.substack.com/p/webmcp-and-me
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/New1Direction
- group: commercial
  title: ''
  type: Pricing
  url: https://wmcp.sh/pricing
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's documentation pages.
  evidence:
  - status: 200
    url: https://wmcp.sh/integration/openapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WebMCP provides a hosted MCP (Machine Call Protocol) server that transforms any public URL, especially Shopify storefronts, into agent‑callable tools. It offers free and paid plans, supports OpenAPI, JSON‑LD, and integrates with AI agents like Claude, Cursor, and Codex. Users can retrieve price, stock, add to cart, and more without needing store credentials, leveraging cached schemas and live execution for real‑time commerce interactions.
image: https://wmcp.sh/og.png
layout: provider
modified: '2026-11-28'
name: WebMCP
nav: Providers
network: true
overview: 'WebMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Shopper‑side tools, Shopify, OpenAPI, and AI shopping agents.


  WebMCP''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: WebMCP Plans Pricing
  plan_count: 7
  slug: wmcp-sh-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WebMCP Authentication
  slug: wmcp-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WebMCP Domain Security
  slug: wmcp-sh-domain-security
  summary_line: TLSv1.3
slug: wmcp-sh
tags:
- MCP
- Shopper‑side tools
- Shopify
- OpenAPI
- AI shopping agents
- E‑commerce Integration
website: https://wmcp.sh/
---
