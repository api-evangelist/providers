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
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Voyage Foods Agentic Access
  operation_count: 13
  slug: voyage-foods-agentic-access
  summary_line: 13 operations · 8 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Voyage Foods storefront implements the Universal Commerce Protocol (UCP) for agent-driven commerce over MCP. A JSON-RPC 2.0 endpoint at /api/ucp/mcp answers tools/list anonymously with thirteen to
  name: Voyage Foods UCP Commerce MCP API
  slug: voyage-foods-ucp-commerce-mcp
- description: The Shopify Storefront GraphQL API as deployed on the voyagefoods.com host at /api/2026-04/graphql.json. Anonymous introspection is open and returns a 416-type schema with 35 QueryRoot fields (product
  name: Voyage Foods Storefront GraphQL API
  slug: voyage-foods-storefront-graphql
- description: The read-only, unauthenticated product and collection JSON endpoints the store documents for agents in agents.md — /products.json, /products/{handle}.json, /collections/{handle}/products.json and /sea
  name: Voyage Foods Storefront Product JSON API
  slug: voyage-foods-storefront-json
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://voyagefoods.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/voyage-foods_stock/
- group: docs
  title: ''
  type: Documentation
  url: https://voyagefoods.com/agents.md
- group: agent
  href: https://artifacts.apis.io/voyage-foods/llms/voyage-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyage-foods-llms.txt
- group: agent
  href: https://artifacts.apis.io/voyage-foods/well-known/voyage-foods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voyage-foods-well-known.yml
- group: agent
  href: https://artifacts.apis.io/voyage-foods/mcp/voyage-foods-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voyage-foods-mcp.yml
- group: build
  href: https://artifacts.apis.io/voyage-foods/mcp/voyage-foods-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/voyage-foods-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/voyage-foods/graphql/voyage-foods-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/voyage-foods-storefront.graphql
- group: auth
  href: https://artifacts.apis.io/voyage-foods/authentication/voyage-foods-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voyage-foods-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voyage-foods/scopes/voyage-foods-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voyage-foods-scopes.yml
- group: other
  href: https://artifacts.apis.io/voyage-foods/well-known/voyage-foods-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/voyage-foods-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/voyage-foods/conventions/voyage-foods-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voyage-foods-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyage-foods/conventions/voyage-foods-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voyage-foods-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyage-foods/errors/voyage-foods-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyage-foods-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voyage-foods/lifecycle/voyage-foods-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voyage-foods-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voyage-foods/conformance/voyage-foods-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyage-foods-conformance.yml
- group: auth
  href: https://artifacts.apis.io/voyage-foods/security/voyage-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyage-foods-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/voyage-foods/agentic-access/voyage-foods-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voyage-foods-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/voyage-foods/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voyage-foods/data-model/voyage-foods-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voyage-foods-data-model.yml
- group: company
  title: ''
  type: Blog
  url: https://voyagefoods.com/blogs/partnerwithus
- group: operate
  title: ''
  type: Support
  url: https://voyagefoods.com/pages/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://voyagefoods.com/collections/samples
- group: start
  title: ''
  type: SignUp
  url: https://voyagefoods.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voyagefoods.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyagefoods.com/pages/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/voyage-foods/terms/voyage-foods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voyage-foods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voyage-foods/privacy/voyage-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voyage-foods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voyage-foods/eligibility/voyage-foods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voyage-foods-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voyage-foods/ai-preferences/voyage-foods-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voyage-foods-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voyage-foods/data-license/voyage-foods-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voyage-foods-data-license.yml
created: '2026-08-05'
description: 'Voyage Foods is an Oakland, California food-technology company that reengineers supply-chain-constrained foods from widely available inputs — cocoa-free chocolate, bean-free coffee, and peanut-free and hazelnut-free spreads built from seeds, grape seed and grains — sold direct to consumers and to CPG manufacturers as bulk ingredient. Its public API surface is its commerce surface: the voyagefoods.com storefront publishes a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live agent-facing MCP endpoint at /api/ucp/mcp exposing thirteen catalog, cart, checkout and order tools, an anonymously introspectable Shopify Storefront GraphQL API, read-only product and collection JSON endpoints, and an agents.md / llms.txt pair stating the store''s agent access policy.'
image: https://voyagefoods.com/cdn/shop/files/ComboTabletop_0035_1_5.jpg?v=1697240864
layout: provider
mcp_servers:
- description: Remote MCP server at voyagefoods.com over HTTP; 13 tools listed.
  name: Voyage Foods MCP Server
  slug: voyage-foods-ucp-shopping
modified: '2026-08-05'
name: Voyage Foods
nav: Providers
network: true
overview: 'Voyage Foods is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, E-Commerce, and Agentic Commerce.


  Voyage Foods'' developer surface includes documentation, authentication, engineering blog, support, pricing, signup flow, and 25 more developer resources.'
random_paper: 35
scopes:
- name: Voyage Foods Scopes
  scope_count: 4
  slug: voyage-foods-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 11.9
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 29.8
  provenance:
    agentic_access: first-party
    conformance: derived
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
screenshot: https://apis.io/screenshots/voyage-foods/voyage-foods-2026-09-02T170301.png
security:
- kind: authentication
  name: Voyage Foods Authentication
  slug: voyage-foods-authentication
  summary_line: openIdConnect/oauth2/http/none/agent-profile · 6 schemes
- kind: domain-security
  name: Voyage Foods Domain Security
  slug: voyage-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Take a Voyage Foods cart through checkout with buyer approval
  slug: voyage-foods-cart-to-checkout
  url: https://artifacts.apis.io/voyage-foods/skills/voyage-foods-cart-to-checkout.md
- name: Discover the Voyage Foods catalog
  slug: voyage-foods-discover-catalog
  url: https://artifacts.apis.io/voyage-foods/skills/voyage-foods-discover-catalog.md
- name: Read the Voyage Foods storefront with anonymous GraphQL
  slug: voyage-foods-graphql-storefront-read
  url: https://artifacts.apis.io/voyage-foods/skills/voyage-foods-graphql-storefront-read.md
slug: voyage-foods
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- GraphQL
- Shopify
- Food Technology
website: https://voyagefoods.com/
---
