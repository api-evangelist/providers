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
    dynamic_client_registration: true
    error_semantics: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous, live Model Context Protocol server for the Oishii storefront, served from oishii.com and provided by the Shopify storefront-renderer platform. A tools/list call returns five tools with full
  name: Oishii Storefront MCP Server
  slug: oishii-storefront-mcp-server
- description: 'Universal Commerce Protocol (UCP) endpoint for agent-driven purchasing from the Oishii store, advertised in the merchant profile at https://oishii.com/.well-known/ucp with supported protocol versions '
  name: Oishii UCP Agentic Commerce Endpoint
  slug: oishii-ucp-agentic-commerce-endpoint
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/oishii/security/oishii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oishii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oishii.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/oishii_stock/
- group: docs
  title: ''
  type: Documentation
  url: https://oishii.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://oishii.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://oishii.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://oishii.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://oishii.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oishii.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oishii.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/oishii/llms/oishii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oishii-llms.txt
- group: agent
  href: https://artifacts.apis.io/oishii/well-known/oishii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oishii-well-known.yml
- group: agent
  href: https://artifacts.apis.io/oishii/mcp/oishii-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oishii-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oishii/authentication/oishii-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oishii-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oishii/scopes/oishii-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oishii-scopes.yml
- group: design
  href: https://artifacts.apis.io/oishii/conformance/oishii-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oishii-conformance.yml
- group: design
  href: https://artifacts.apis.io/oishii/conventions/oishii-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oishii-conventions.yml
- group: design
  href: https://artifacts.apis.io/oishii/errors/oishii-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oishii-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oishii/lifecycle/oishii-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oishii-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oishii/data-model/oishii-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oishii-data-model.yml
- group: agent
  href: https://artifacts.apis.io/oishii/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oishii/terms/oishii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oishii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oishii/privacy/oishii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oishii-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oishii/eligibility/oishii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oishii-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oishii/ai-preferences/oishii-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oishii-ai-preferences.yml
created: '2026-08-04'
description: 'Oishii is a US vertical-farming company founded in 2016 and headquartered in Jersey City, New Jersey, that grows pesticide-free Japanese strawberry varieties — the Omakase Berry and Koyo Berry — plus the Rubi Tomato inside robot-assisted, bee-pollinated indoor "Smart Farms" in New Jersey, and sells them direct-to-consumer and through grocery retail across the United States and Canada. Oishii publishes no traditional developer program, but its direct-to-consumer storefront at oishii.com runs on Shopify and therefore exposes a real, anonymous, machine-readable agent-commerce surface: an /agents.md and /llms.txt agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, OAuth 2.0 and OpenID Connect discovery documents, a live storefront MCP server at /api/mcp exposing catalog search, cart, product-detail and policy-lookup tools, and a UCP checkout MCP endpoint at /api/ucp/mcp that is gated behind an agent profile URI.'
image: https://oishii.com/cdn/shop/files/OishiiOGImage_24043e78-29c0-4975-8026-ea0399740ae4.jpg?v=1655908654
layout: provider
mcp_servers:
- description: Remote MCP server at oishii.com; 5 tools listed.
  name: Oishii MCP Server
  slug: oishii-mcp-yml
modified: '2026-08-04'
name: Oishii
nav: Providers
network: true
overview: 'Oishii is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Vertical Farming, Food and Beverage, and Consumer Products.


  Oishii''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 20 more developer resources.'
random_paper: 5
scopes:
- name: Oishii Scopes
  scope_count: 4
  slug: oishii-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.0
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
screenshot: https://apis.io/screenshots/oishii/oishii-2026-08-07T190044.png
security:
- kind: authentication
  name: Oishii Authentication
  slug: oishii-authentication
  summary_line: none/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Oishii Domain Security
  slug: oishii-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Shop the Oishii storefront via MCP
  slug: oishii-storefront-shopping
  url: https://artifacts.apis.io/oishii/skills/oishii-storefront-shopping.md
slug: oishii
tags:
- Company
- Agriculture
- Vertical Farming
- Food and Beverage
- Consumer Products
- E-Commerce
- Retail
- Agentic Commerce
- Shopify
- MCP
- Universal Commerce Protocol
website: https://oishii.com/
---
