---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.estoca.com.br
  baseurl_source: declared
  description: Estoca REST API for e-commerces, stores and warehouses integrating with its OMS, WMS and TMS - products, inbounds, inventories, sales orders (outbounds), invoices, return invoices, labels and tracking
  name: Estoca API
  slug: estoca-api
- description: Remote MCP server for AI assistants, documented on the Estoca developer portal; users sign in with an individual id.estoca.com.br account (OAuth). Anonymous initialize returns 401 invalid_token and it
  name: Estoca MCP Server
  slug: estoca-mcp
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/estoca/integrations/estoca-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/estoca-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/estoca/rate-limits/estoca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estoca-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/estoca/rules/estoca-rules.yml
  title: ''
  type: Spectral
  url: rules/estoca-rules.yml
- group: design
  href: https://artifacts.apis.io/estoca/vocabulary/estoca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/estoca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/estoca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/estoca/changelog/estoca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/estoca-changelog.yml
- group: design
  href: https://artifacts.apis.io/estoca/conventions/estoca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/estoca-conventions.yml
- group: start
  href: https://artifacts.apis.io/estoca/sandbox/estoca-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/estoca-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/estoca/authentication/estoca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estoca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/estoca/scopes/estoca-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/estoca-scopes.yml
- group: design
  href: https://artifacts.apis.io/estoca/lifecycle/estoca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/estoca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/estoca/errors/estoca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/estoca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/estoca/conformance/estoca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estoca-conformance.yml
- group: other
  href: https://artifacts.apis.io/estoca/overlays/estoca-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/estoca-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/estoca/llms/estoca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estoca-llms.txt
- group: build
  href: https://artifacts.apis.io/estoca/mcp/estoca-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/estoca-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/estoca/well-known/estoca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estoca-well-known.yml
- group: other
  href: https://artifacts.apis.io/estoca/hosts/estoca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estoca-hosts.yml
- group: other
  href: https://artifacts.apis.io/estoca/vendors/estoca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/estoca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/estoca/security/estoca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estoca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.estoca.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.estoca.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.estoca.com.br/api-docs/concepts
- group: docs
  title: ''
  type: APIReference
  url: https://developers.estoca.com.br/api-docs/v1
- group: auth
  title: ''
  type: Authentication
  url: https://developers.estoca.com.br/api-docs/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.estoca.com.br/others/changelogs
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.estoca.com.br/mcp-estoca/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.estoca.com.br/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.estoca.com.br/status/production
- group: operate
  title: ''
  type: Support
  url: https://suporte.estoca.com.br/hc/pt-br
- group: operate
  title: ''
  type: FAQ
  url: https://estoca.com.br/faq
- group: build
  title: ''
  type: Integrations
  url: https://www.estoca.com.br/integracoes
- group: operate
  title: ''
  type: Contact
  url: https://www.estoca.com.br/contato
- group: company
  title: ''
  type: Blog
  url: https://estoca.com.br/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/estoca
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/estoca
created: '2026-12-15'
description: 'Estoca is a Brazilian logtech offering e-commerce fulfillment for digital brands: it stores, receives, picks, packs and dispatches orders for own-site stores, marketplaces, TikTok Shop and B2B channels from its own distribution centers, running a proprietary platform (WMS, OMS and TMS) with a carrier hub that auctions each order among partner carriers. Its developer portal documents REST APIs for products, inbounds, inventories, outbound sales orders, invoices, labels and trackings, webhook notifications, and an MCP server for AI assistants. Backed by Y Combinator.'
image: https://avatars.githubusercontent.com/u/89421757?s=280&v=4
layout: provider
mcp_servers:
- description: ''
  name: Estoca MCP Server
  slug: mcp
modified: '2026-12-15'
name: Estoca
nav: Providers
network: true
overview: 'Estoca publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Fulfillment, Logistics, E-Commerce, and Warehouse Management.


  The Estoca catalog on APIs.io includes 1 Spectral governance ruleset.


  Estoca''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, FAQ, and 29 more developer resources.'
plans:
- name: Estoca Plans Pricing
  plan_count: 0
  slug: estoca-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Estoca Rate Limits
  slug: estoca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Estoca API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: estoca-rules
scopes:
- name: Estoca Scopes
  scope_count: 1
  slug: estoca-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 31.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.02
  coverage:
    artifact_dirs: 26
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.9
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 57.1
    discoverability: 75.0
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Estoca Authentication
  slug: estoca-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Estoca Domain Security
  slug: estoca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: estoca-track-a-sales-order
  slug: estoca-track-a-sales-order
  url: https://artifacts.apis.io/estoca/skills/estoca-track-a-sales-order.md
slug: estoca
tags:
- Company
- Fulfillment
- Logistics
- E-Commerce
- Warehouse Management
- Shipping
- Brazil
website: https://www.estoca.com.br/
---
