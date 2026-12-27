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
- description: Universal Commerce Protocol (UCP) shopping service, exposed over MCP at https://offgridstores.com/api/ucp/mcp. The server identifies itself as "universal-commerce" 0.1.0 speaking MCP protocol 2025-06-
  name: Off Grid Stores UCP Commerce MCP Server
  slug: offgridstores-ucp-commerce-mcp
- description: Shopify Storefront MCP server at https://offgridstores.com/api/mcp, identifying itself as "storefront-renderer" 0.1.0 on MCP protocol 2025-06-18. Five tools that answer anonymously end to end — search
  name: Off Grid Stores Storefront MCP Server
  slug: offgridstores-storefront-mcp
- description: 'Shopify Storefront GraphQL API served on the company''s own host at https://offgridstores.com/api/2025-10/graphql.json. Full introspection answers anonymously: 422 types, 34 query root fields and 41 mu'
  name: Off Grid Stores Storefront GraphQL API
  slug: offgridstores-storefront-graphql
- description: 'Anonymous read-only JSON over the storefront: /products.json and /collections.json for the catalog, /products/{handle}.json and /collections/{handle}/products.json for single resources, and /cart.js f'
  name: Off Grid Stores Storefront JSON Endpoints
  slug: offgridstores-storefront-json
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://offgridstores.com
- group: docs
  title: ''
  type: Documentation
  url: https://offgridstores.com/agents.md
- group: agent
  href: https://artifacts.apis.io/offgridstores/llms/offgridstores-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offgridstores-llms.txt
- group: other
  href: https://artifacts.apis.io/offgridstores/llms/offgridstores-agents.md
  title: ''
  type: AgentInstructions
  url: llms/offgridstores-agents.md
- group: company
  title: ''
  type: Blog
  url: https://offgridstores.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://offgridstores.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://offgridstores.com/pages/faqs
- group: start
  title: ''
  type: SignUp
  url: https://offgridstores.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offgridstores.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offgridstores.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://offgridstores.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://offgridstores.com/policies/shipping-policy
- group: agent
  href: https://artifacts.apis.io/offgridstores/well-known/offgridstores-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offgridstores-well-known.yml
- group: auth
  href: https://artifacts.apis.io/offgridstores/authentication/offgridstores-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offgridstores-authentication.yml
- group: auth
  href: https://artifacts.apis.io/offgridstores/scopes/offgridstores-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/offgridstores-scopes.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/conformance/offgridstores-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offgridstores-conformance.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/lifecycle/offgridstores-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/offgridstores-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/conventions/offgridstores-conventions.yml
  title: ''
  type: Conventions
  url: conventions/offgridstores-conventions.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/conventions/offgridstores-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/offgridstores-conventions.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/errors/offgridstores-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/offgridstores-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/offgridstores/rate-limits/offgridstores-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offgridstores-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/offgridstores/plans/offgridstores-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offgridstores-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/offgridstores/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/offgridstores/data-model/offgridstores-data-model.yml
  title: ''
  type: DataModel
  url: data-model/offgridstores-data-model.yml
- group: build
  href: https://artifacts.apis.io/offgridstores/mcp/offgridstores-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/offgridstores-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/offgridstores/mcp/offgridstores-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/offgridstores-mcp.yml
- group: docs
  href: https://artifacts.apis.io/offgridstores/graphql/offgridstores-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/offgridstores-storefront.graphql
- group: auth
  href: https://artifacts.apis.io/offgridstores/security/offgridstores-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offgridstores-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/offgridstores/terms/offgridstores-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offgridstores-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offgridstores/privacy/offgridstores-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offgridstores-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offgridstores/eligibility/offgridstores-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offgridstores-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/offgridstores/ai-preferences/offgridstores-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/offgridstores-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/offgridstores/data-license/offgridstores-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/offgridstores-data-license.yml
created: '2026-08-26'
description: 'Off Grid Stores is a US direct-to-consumer retailer of off-grid solar equipment — solar generators and kits, portable and rigid panels, LiFePO4 battery banks, inverters, charge controllers and composting toilets — operating from offgridstores.com. It publishes no traditional developer program, but its Shopify-hosted storefront exposes a substantial, entirely anonymous machine surface on its own domain: an agents.md/llms.txt agent contract (indexed by a dedicated /sitemap_agentic_discovery.xml), a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp declaring UCP 2026-04-08, two live Model Context Protocol servers (a 13-tool UCP commerce server and a 5-tool Storefront MCP server), an anonymously introspectable Storefront GraphQL API of 422 types, and the storefront JSON endpoints for products, collections and cart.'
image: https://offgridstores.com/cdn/shop/files/Off_Grid_Stores_Logo_1204x630.png
layout: provider
mcp_servers:
- description: 'Off Grid Stores serves TWO live, remote Model Context Protocol servers from its own domain, both advertised in its /llms.txt and /agents.md. They are Shopify platform servers bound to this merchant''s '
  name: Off Grid Stores - All Things Off-Grid Solar MCP Server
  slug: offgridstores-mcp-yml
modified: '2026-08-26'
name: Off Grid Stores - All Things Off-Grid Solar
nav: Providers
network: true
overview: 'Off Grid Stores - All Things Off-Grid Solar is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and off-grid solar.


  Off Grid Stores - All Things Off-Grid Solar''s developer surface includes documentation, engineering blog, support, signup flow, authentication, and 28 more developer resources.'
plans:
- name: Off Grid Stores - All Things Off-Grid Solar Plans Pricing
  plan_count: 0
  slug: offgridstores-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Off Grid Stores - All Things Off-Grid Solar Rate Limits
  slug: offgridstores-rate-limits
scopes:
- name: Off Grid Stores - All Things Off-Grid Solar Scopes
  scope_count: 4
  slug: offgridstores-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 26.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offgridstores/offgridstores-2026-09-02T150831.png
security:
- kind: authentication
  name: Off Grid Stores - All Things Off-Grid Solar Authentication
  slug: offgridstores-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Off Grid Stores - All Things Off-Grid Solar Domain Security
  slug: offgridstores-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: offgridstores-agent-checkout
  slug: offgridstores-agent-checkout
  url: https://artifacts.apis.io/offgridstores/skills/offgridstores-agent-checkout.md
- name: offgridstores-browse-catalog
  slug: offgridstores-browse-catalog
  url: https://artifacts.apis.io/offgridstores/skills/offgridstores-browse-catalog.md
- name: offgridstores-build-cart
  slug: offgridstores-build-cart
  url: https://artifacts.apis.io/offgridstores/skills/offgridstores-build-cart.md
slug: offgridstores
tags:
- Company
- Commerce
- E-Commerce
- Retail
- off-grid solar
- Renewable Energy
- Backup Power
- solar generators
- LiFePO4 batteries
- Inverters
- homesteading
- Agentic Commerce
- MCP
- GraphQL
- Universal Commerce Protocol
website: https://offgridstores.com
---
