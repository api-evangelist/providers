---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 3 published API entries'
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
    error_semantics: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Anonymous Model Context Protocol server served from the Feastables origin. Answers initialize and tools/list with no credential (probed 2026-08-01, HTTP 200) and returns five tools with full JSON Sche
  name: Feastables Storefront MCP
  slug: feastables-storefront-mcp
- description: Universal Commerce Protocol shopping service over MCP transport, advertised in the store's own /.well-known/ucp profile at UCP version 2026-04-08 (also serving 2026-01-23). Carries the full commerce l
  name: Feastables UCP Shopping Service
  slug: feastables-ucp-shopping-service
- description: Read-only JSON endpoints the store documents in /agents.md for agents that only need to read store data without transacting - GET /products.json, /products/{handle}.json, /collections/{handle}/product
  name: Feastables Storefront JSON
  slug: feastables-storefront-json
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://feastables.com
- group: docs
  title: ''
  type: Documentation
  url: https://feastables.com/agents.md
- group: agent
  href: https://artifacts.apis.io/feastables/llms/feastables-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feastables-llms.txt
- group: agent
  href: https://artifacts.apis.io/feastables/well-known/feastables-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feastables-well-known.yml
- group: agent
  href: https://artifacts.apis.io/feastables/mcp/feastables-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/feastables-mcp.yml
- group: build
  href: https://artifacts.apis.io/feastables/mcp/feastables-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/feastables-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/feastables/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/feastables/authentication/feastables-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feastables-authentication.yml
- group: auth
  href: https://artifacts.apis.io/feastables/scopes/feastables-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/feastables-scopes.yml
- group: design
  href: https://artifacts.apis.io/feastables/conformance/feastables-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feastables-conformance.yml
- group: design
  href: https://artifacts.apis.io/feastables/conventions/feastables-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feastables-conventions.yml
- group: design
  href: https://artifacts.apis.io/feastables/conventions/feastables-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/feastables-conventions.yml
- group: design
  href: https://artifacts.apis.io/feastables/errors/feastables-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feastables-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feastables/lifecycle/feastables-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feastables-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/feastables/data-model/feastables-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feastables-data-model.yml
- group: auth
  href: https://artifacts.apis.io/feastables/security/feastables-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feastables-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://feastables.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://feastables.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feastables.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feastables.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Feastables-Inc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/feastables_stock/
- group: commercial
  href: https://artifacts.apis.io/feastables/terms/feastables-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feastables-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feastables/privacy/feastables-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feastables-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feastables/eligibility/feastables-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feastables-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/feastables/data-license/feastables-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feastables-data-license.yml
created: '2026-08-01'
description: 'Feastables is the consumer snack brand founded by Jimmy Donaldson (MrBeast), selling chocolate bars, peanut butter cups, sour gummies, milk and variety boxes direct at feastables.com and across roughly 30,000 retail locations in the US, Canada and Mexico. Its stated mission is to eradicate child labor in the chocolate industry. Feastables ships no developer API and no OpenAPI, but its Shopify-hosted storefront exposes a substantial agentic-commerce surface on its own origin: an /agents.md and mirrored /llms.txt declaring how AI agents should transact, a dedicated agentic-discovery sitemap, a Universal Commerce Protocol merchant profile at /.well-known/ucp, OAuth 2.0 and OpenID Connect discovery documents for customer accounts, an anonymous Storefront MCP server at /api/mcp answering tools/list with five real tools, and a gated UCP Shopping MCP server at /api/ucp/mcp carrying the cart, checkout, fulfillment and discount capabilities.'
image: https://feastables.com/cdn/shop/files/Feastables_Logo_2024.png
layout: provider
mcp_servers:
- description: Feastables runs its direct-to-consumer store on Shopify and exposes two live Model Context Protocol servers on its own feastables.com origin. The Storefront MCP server at /api/mcp answers tools/list a
  name: Feastables MCP Server
  slug: feastables-mcp-yml
modified: '2026-08-01'
name: Feastables
nav: Providers
network: true
overview: 'Feastables is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Food and Beverage, Chocolate, and E-Commerce.


  Feastables'' developer surface includes documentation, authentication, support, and 23 more developer resources.'
random_paper: 10
scopes:
- name: Feastables Scopes
  scope_count: 4
  slug: feastables-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 24.7
  provenance:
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
screenshot: https://apis.io/screenshots/feastables/feastables-2026-08-07T165236.png
security:
- kind: authentication
  name: Feastables Authentication
  slug: feastables-authentication
  summary_line: none/oauth2/openIdConnect/ucp-agent-profile · 5 schemes
- kind: domain-security
  name: Feastables Domain Security
  slug: feastables-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Build a cart and complete a Feastables checkout over UCP
  slug: feastables-agentic-checkout
  url: https://artifacts.apis.io/feastables/skills/feastables-agentic-checkout.md
- name: Browse and search the Feastables catalog
  slug: feastables-shop-catalog
  url: https://artifacts.apis.io/feastables/skills/feastables-shop-catalog.md
slug: feastables
tags:
- Company
- Consumer Packaged Goods
- Food and Beverage
- Chocolate
- E-Commerce
- Retail
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://feastables.com
---
