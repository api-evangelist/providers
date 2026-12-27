---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 3
  name: Tecovas Agentic Access
  operation_count: 17
  slug: tecovas-agentic-access
  summary_line: 17 operations · 9 acting · 3 human-in-the-loop
api_count: 3
apis:
- description: Read-only JSON endpoints on the Tecovas storefront host, published in the company's own RFC 9727 api-catalog linkset and documented in its agents.md. Covers product detail by slug, collection metadata
  name: Tecovas Storefront Content API
  slug: tecovas-storefront-content-api
- description: 'The Shopify Storefront GraphQL API as deployed on the Tecovas checkout host. Anonymous introspection succeeds (424 types, 35 query fields, 41 mutations), covering products, collections, carts, blogs, '
  name: Tecovas Storefront GraphQL API
  slug: tecovas-storefront-graphql-api
- description: Tecovas implements the Universal Commerce Protocol 2026-04-08 on its Shopify checkout host, exposing an MCP endpoint whose tools/list returns 13 tools with full JSON Schema inputs for catalog search a
  name: Tecovas Agentic Commerce (UCP/MCP)
  slug: tecovas-ucp-agentic-commerce
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.tecovas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tecovas.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.tecovas.com/.well-known/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tecovas.com/agents.md#typical-agent-flow
- group: operate
  title: ''
  type: Support
  url: https://www.tecovas.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.tecovas.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tecovas.com/p/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tecovas.com/p/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/tecovas/llms/tecovas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tecovas-llms.txt
- group: agent
  href: https://artifacts.apis.io/tecovas/well-known/tecovas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tecovas-well-known.yml
- group: other
  href: https://artifacts.apis.io/tecovas/well-known/tecovas-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/tecovas-api-catalog.json
- group: other
  href: https://artifacts.apis.io/tecovas/well-known/tecovas-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/tecovas-robots.txt
- group: agent
  href: https://artifacts.apis.io/tecovas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tecovas/mcp/tecovas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tecovas-mcp.yml
- group: build
  href: https://artifacts.apis.io/tecovas/mcp/tecovas-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tecovas-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/tecovas/graphql/tecovas-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/tecovas-storefront.graphql
- group: auth
  href: https://artifacts.apis.io/tecovas/authentication/tecovas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tecovas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tecovas/scopes/tecovas-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tecovas-scopes.yml
- group: design
  href: https://artifacts.apis.io/tecovas/conventions/tecovas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tecovas-conventions.yml
- group: design
  href: https://artifacts.apis.io/tecovas/conformance/tecovas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tecovas-conformance.yml
- group: design
  href: https://artifacts.apis.io/tecovas/lifecycle/tecovas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tecovas-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tecovas/security/tecovas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tecovas-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tecovas/agentic-access/tecovas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tecovas-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tecovas/data-model/tecovas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tecovas-data-model.yml
- group: design
  href: https://artifacts.apis.io/tecovas/errors/tecovas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tecovas-problem-types.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/tecovas_stock/
- group: other
  href: https://artifacts.apis.io/tecovas/privacy/tecovas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tecovas-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.tecovas.com/.well-known/agent-skills/index.json
created: '2026-08-05'
description: 'Tecovas is an Austin, Texas direct-to-consumer Western wear brand selling handcrafted cowboy boots, work boots, hats, leather goods and apparel for men, women and kids, made by artisans in Leon, Mexico and sold online and through its own US retail stores. Its storefront runs on Shopify Hydrogen (React Router 7) with Sanity content and Algolia search, and it publishes an unusually complete agent-facing surface for a retailer: an llms.txt, an agents.md, an RFC 9727 api-catalog linkset of read-only JSON endpoints, a Cloudflare-style agent-skills discovery index, an anonymously introspectable Shopify Storefront GraphQL API, and a Universal Commerce Protocol (UCP) MCP endpoint on its Shopify checkout host for agent-driven cart and checkout.'
image: https://cdn.sanity.io/images/v8kybopt/production/073bf9cd1134041e2c334a569e22504347e336eb-8108x5289.jpg?auto=format&fit=max&w=1200
layout: provider
mcp_servers:
- description: Remote MCP server at checkout.tecovas.com over HTTP; 13 tools listed.
  name: Tecovas MCP Server
  slug: tecovas-ucp-shopping
modified: '2026-08-05'
name: Tecovas
nav: Providers
network: true
overview: 'Tecovas is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Footwear.


  Tecovas'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 22 more developer resources.'
random_paper: 37
scopes:
- name: Tecovas Scopes
  scope_count: 4
  slug: tecovas-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 28.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 53.5
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tecovas/tecovas-2026-09-02T162710.png
security:
- kind: authentication
  name: Tecovas Authentication
  slug: tecovas-authentication
  summary_line: none/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Tecovas Domain Security
  slug: tecovas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tecovas
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Footwear
- Direct to Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- Product Catalog
website: https://www.tecovas.com/
---
