---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Universal Commerce Protocol (UCP) shopping service, exposed over MCP at https://mudwtr.com/api/ucp/mcp. Server identifies itself as "universal-commerce" 0.1.0 speaking MCP protocol 2025-06-18 and UCP '
  name: MUD\WTR UCP Commerce MCP Server
  slug: mud-wtr-ucp-commerce-mcp
- description: 'Shopify Storefront MCP server at https://mudwtr.com/api/mcp, identifying itself as "storefront-renderer" 0.1.0 on MCP protocol 2025-06-18. Five anonymous tools: search_catalog, get_product_details, ge'
  name: MUD\WTR Storefront MCP Server
  slug: mud-wtr-storefront-mcp
- description: 'Shopify Storefront GraphQL API served on the company''s own host at https://mudwtr.com/api/2025-10/graphql.json. Full introspection answers anonymously: 414 types, 34 query root fields and 41 mutations'
  name: MUD\WTR Storefront GraphQL API
  slug: mud-wtr-storefront-graphql
- description: 'Anonymous read-only JSON over the storefront: /products.json and /collections.json for the catalog, /products/{handle}.json and /collections/{handle}/products.json for single resources, and /cart.js f'
  name: MUD\WTR Storefront JSON Endpoints
  slug: mud-wtr-storefront-json
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/mud-wtr/security/mud-wtr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mud-wtr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mudwtr.com
- group: company
  title: ''
  type: Blog
  url: https://mudwtr.com/blogs/trends-with-benefits
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mudwtr.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mudwtr.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://mudwtr.com/policies/refund-policy
- group: start
  title: ''
  type: SignUp
  url: https://mudwtr.com/account/login
- group: other
  title: ''
  type: Wholesale
  url: https://mudwtr.com/pages/wholesale
- group: agent
  href: https://artifacts.apis.io/mud-wtr/llms/mud-wtr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mud-wtr-llms.txt
- group: other
  href: https://artifacts.apis.io/mud-wtr/llms/mud-wtr-agents.md
  title: ''
  type: AgentInstructions
  url: llms/mud-wtr-agents.md
- group: agent
  href: https://artifacts.apis.io/mud-wtr/well-known/mud-wtr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mud-wtr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mud-wtr/authentication/mud-wtr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mud-wtr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mud-wtr/scopes/mud-wtr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mud-wtr-scopes.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/conformance/mud-wtr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mud-wtr-conformance.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/lifecycle/mud-wtr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mud-wtr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/conventions/mud-wtr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mud-wtr-conventions.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/conventions/mud-wtr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mud-wtr-conventions.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/errors/mud-wtr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mud-wtr-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/mud-wtr/rate-limits/mud-wtr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mud-wtr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mud-wtr/plans/mud-wtr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mud-wtr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mud-wtr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mud-wtr/data-model/mud-wtr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mud-wtr-data-model.yml
- group: build
  href: https://artifacts.apis.io/mud-wtr/mcp/mud-wtr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mud-wtr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mud-wtr/mcp/mud-wtr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mud-wtr-mcp.yml
- group: docs
  href: https://artifacts.apis.io/mud-wtr/graphql/mud-wtr-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/mud-wtr-storefront.graphql
- group: commercial
  href: https://artifacts.apis.io/mud-wtr/terms/mud-wtr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mud-wtr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mud-wtr/privacy/mud-wtr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mud-wtr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mud-wtr/eligibility/mud-wtr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mud-wtr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mud-wtr/ai-preferences/mud-wtr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mud-wtr-ai-preferences.yml
created: '2026-08-26'
description: 'MUD\WTR is a certified-organic coffee alternative built on adaptogenic mushrooms and botanicals, sold direct-to-consumer from mudwtr.com. It publishes no traditional developer program, but its Shopify-hosted storefront exposes a substantial, entirely anonymous machine surface on its own domain: an agents.md/llms.txt agent contract, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, two live Model Context Protocol servers (a 13-tool UCP commerce server and a 5-tool Storefront MCP server), an anonymously introspectable Storefront GraphQL API, and the storefront JSON endpoints for products, collections and cart.'
image: https://mudwtr.com/cdn/shop/files/mud-tin_1200x1200.jpg?v=1614300033
layout: provider
mcp_servers:
- description: MUD\WTR serves TWO live, remote Model Context Protocol servers from its own domain, both advertised in its robots.txt, /agents.md and /llms.txt. They are Shopify platform servers bound to this merchan
  name: Mud\Wtr MCP Server
  slug: mud-wtr-mcp-yml
modified: '2026-08-26'
name: Mud\Wtr
nav: Providers
network: true
overview: 'Mud\Wtr is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Consumer Goods.


  Mud\Wtr''s developer surface includes engineering blog, signup flow, authentication, and 26 more developer resources.'
plans:
- name: Mud\Wtr Plans Pricing
  plan_count: 0
  slug: mud-wtr-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Mud\Wtr Rate Limits
  slug: mud-wtr-rate-limits
scopes:
- name: Mud\Wtr Scopes
  scope_count: 4
  slug: mud-wtr-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.35
  coverage:
    artifact_dirs: 24
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 15.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mud-wtr/mud-wtr-2026-09-02T150657.png
security:
- kind: authentication
  name: Mud\Wtr Authentication
  slug: mud-wtr-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Mud\Wtr Domain Security
  slug: mud-wtr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: mud-wtr-agent-checkout
  slug: mud-wtr-agent-checkout
  url: https://artifacts.apis.io/mud-wtr/skills/mud-wtr-agent-checkout.md
- name: mud-wtr-browse-catalog
  slug: mud-wtr-browse-catalog
  url: https://artifacts.apis.io/mud-wtr/skills/mud-wtr-browse-catalog.md
- name: mud-wtr-build-cart
  slug: mud-wtr-build-cart
  url: https://artifacts.apis.io/mud-wtr/skills/mud-wtr-build-cart.md
slug: mud-wtr
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Consumer Goods
- Food and Beverage
- Shopify
- Agentic Commerce
- MCP
- GraphQL
- Universal Commerce Protocol
website: https://mudwtr.com
---
