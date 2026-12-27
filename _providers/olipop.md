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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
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
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Olipop Agentic Access
  operation_count: 13
  slug: olipop-agentic-access
  summary_line: 13 operations · 8 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Agent-facing commerce surface for the OLIPOP storefront, implementing the Universal Commerce Protocol (UCP) shopping service over MCP JSON-RPC. The merchant profile at /.well-known/ucp declares protoc
  name: OLIPOP Agent Commerce API (UCP over MCP)
  slug: olipop-agent-commerce-api-ucp-over-mcp
- description: Shopify Storefront GraphQL API served on the OLIPOP domain, exposing 35 root query fields and 41 mutations across products, collections, search, blogs, pages, menus, metaobjects, localization, cart an
  name: OLIPOP Storefront GraphQL API
  slug: olipop-storefront-graphql-api
- description: Unauthenticated read-only JSON endpoints the store's own agent instructions publish for agents that only need to read catalog data - all products, a single product by handle, and the products in a col
  name: OLIPOP Storefront Product JSON
  slug: olipop-storefront-product-json
artifact_total: 11
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://drinkolipop.com/blogs/digest.atom
- group: company
  title: ''
  type: Website
  url: https://drinkolipop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://drinkolipop.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://drinkolipop.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://drinkolipop.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://drinkolipop.com/blogs/digest
- group: start
  title: ''
  type: SignUp
  url: https://drinkolipop.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkolipop.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkolipop.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/olipop/llms/olipop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olipop-llms.txt
- group: agent
  href: https://artifacts.apis.io/olipop/mcp/olipop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/olipop-mcp.yml
- group: build
  href: https://artifacts.apis.io/olipop/mcp/olipop-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/olipop-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/olipop/graphql/olipop-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/olipop-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/olipop/well-known/olipop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olipop-well-known.yml
- group: auth
  href: https://artifacts.apis.io/olipop/authentication/olipop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olipop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/olipop/scopes/olipop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/olipop-scopes.yml
- group: other
  href: https://artifacts.apis.io/olipop/well-known/olipop-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/olipop-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/olipop/conventions/olipop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/olipop-conventions.yml
- group: design
  href: https://artifacts.apis.io/olipop/conventions/olipop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/olipop-conventions.yml
- group: design
  href: https://artifacts.apis.io/olipop/conformance/olipop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olipop-conformance.yml
- group: design
  href: https://artifacts.apis.io/olipop/lifecycle/olipop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/olipop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/olipop/errors/olipop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/olipop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/olipop/data-model/olipop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/olipop-data-model.yml
- group: agent
  href: https://artifacts.apis.io/olipop/agentic-access/olipop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/olipop-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/olipop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/olipop/security/olipop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olipop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/olipop/terms/olipop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/olipop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/olipop/privacy/olipop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/olipop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/olipop/eligibility/olipop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/olipop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/olipop/ai-preferences/olipop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/olipop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/olipop/data-license/olipop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/olipop-data-license.yml
created: '2026-07-31'
description: 'OLIPOP PBC is an Oakland, California prebiotic soda maker founded in 2018 by Ben Goodwin and David Lester, built around its trademarked OLISMART blend of plant fibers, prebiotics and botanicals, sold across tens of thousands of US retail locations and direct to consumers at drinkolipop.com. It has no traditional developer program, but its Shopify-hosted storefront is a genuinely agent-native commerce surface: the domain publishes a first-party llms.txt and agents.md describing how AI agents may interact with the store, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live UCP/MCP JSON-RPC endpoint at /api/ucp/mcp for catalog search, cart, checkout and order tools, an anonymously introspectable Shopify Storefront GraphQL API, unauthenticated product/collection JSON endpoints, and OpenID Connect discovery for customer accounts. Checkout is explicitly gated on contemporaneous human buyer approval.'
image: https://cdn.shopify.com/s/files/1/0034/6610/0806/files/Website_-_Social_-_Share_-_V1.png?v=1639521624
layout: provider
mcp_servers:
- description: Remote MCP server at drinkolipop.com over HTTP; 13 tools listed.
  name: Olipop MCP Server
  slug: olipop-ucp-shopping
modified: '2026-10-06'
name: Olipop
nav: Providers
network: true
overview: 'Olipop is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Consumer Packaged Goods, Direct to Consumer, E-Commerce, and Retail.


  Olipop''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 26 more developer resources.'
random_paper: 19
scopes:
- name: Olipop Scopes
  scope_count: 4
  slug: olipop-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 36.6
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 31.3
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/olipop/olipop-2026-08-07T190120.png
security:
- kind: authentication
  name: Olipop Authentication
  slug: olipop-authentication
  summary_line: none/apiKey/oauth2/openIdConnect/agent-profile · 5 schemes
- kind: domain-security
  name: Olipop Domain Security
  slug: olipop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy OLIPOP as an agent over UCP/MCP
  slug: olipop-agent-purchase
  url: https://artifacts.apis.io/olipop/skills/olipop-agent-purchase.md
- name: Browse the OLIPOP catalog without enrolling
  slug: olipop-browse-catalog
  url: https://artifacts.apis.io/olipop/skills/olipop-browse-catalog.md
- name: Query the OLIPOP storefront with GraphQL
  slug: olipop-storefront-graphql
  url: https://artifacts.apis.io/olipop/skills/olipop-storefront-graphql.md
slug: olipop
tags:
- Beverages
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Retail
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- GraphQL
- Shopify
- Prebiotic Soda
- Functional Beverage
website: https://drinkolipop.com/
---
