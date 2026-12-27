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
    agentic_access: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: ColdSnap Agentic Access
  operation_count: 16
  slug: coldsnap-agentic-access
  summary_line: 16 operations · 10 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: 'The live Shopify Storefront GraphQL API served from the ColdSnap primary domain. Anonymously introspectable: a full introspection query returns 428 types, 35 root query fields and 41 mutations coverin'
  name: ColdSnap Storefront GraphQL API
  slug: coldsnap-storefront-graphql-api
- description: 'An anonymous, production Model Context Protocol server served from the ColdSnap domain at /api/mcp. A live tools/list returns five tools with full JSON Schema input contracts: search_catalog, get_prod'
  name: ColdSnap Storefront MCP Server
  slug: coldsnap-storefront-mcp-server
- description: 'The unauthenticated read-only JSON surface Shopify serves from the ColdSnap storefront and which the store''s own agents.md advertises to agents: /products.json and /collections.json catalog listings, '
  name: ColdSnap Store JSON (Ajax) API
  slug: coldsnap-store-json-ajax-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://coldsnap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coldsnap.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://coldsnap.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://coldsnap.com/pages/customer-service
- group: operate
  title: ''
  type: HelpCenter
  url: https://coldsnap.com/pages/faq
- group: operate
  title: ''
  type: Contact
  url: https://coldsnap.com/pages/get-in-touch
- group: company
  title: ''
  type: Blog
  url: https://coldsnap.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://coldsnap.com/blogs/blog.atom
- group: commercial
  title: ''
  type: Pricing
  url: https://coldsnap.com/collections/machine
- group: start
  title: ''
  type: Login
  url: https://coldsnap.com/customer_authentication/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coldsnap.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coldsnap.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://coldsnap.com/policies/refund-policy
- group: company
  title: ''
  type: Press
  url: https://coldsnap.com/pages/press
- group: company
  title: ''
  type: Investors
  url: https://coldsnap.com/pages/investors
- group: other
  title: ''
  type: Patents
  url: https://coldsnap.com/pages/patents
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/coldsnap_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coldsnapchill/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coldsnap_chill/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/coldsnapchill
- group: docs
  href: https://artifacts.apis.io/coldsnap/graphql/coldsnap-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/coldsnap-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/coldsnap/mcp/coldsnap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coldsnap-mcp.yml
- group: build
  href: https://artifacts.apis.io/coldsnap/mcp/coldsnap-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coldsnap-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coldsnap/agentic-access/coldsnap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coldsnap-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/coldsnap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coldsnap/llms/coldsnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldsnap-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldsnap/well-known/coldsnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coldsnap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coldsnap/authentication/coldsnap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldsnap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coldsnap/scopes/coldsnap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coldsnap-scopes.yml
- group: design
  href: https://artifacts.apis.io/coldsnap/conformance/coldsnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldsnap-conformance.yml
- group: design
  href: https://artifacts.apis.io/coldsnap/conventions/coldsnap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coldsnap-conventions.yml
- group: design
  href: https://artifacts.apis.io/coldsnap/errors/coldsnap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coldsnap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coldsnap/lifecycle/coldsnap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coldsnap-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://shopify.dev/docs/api/usage/versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://www.shopifystatus.com/
- group: operate
  href: https://artifacts.apis.io/coldsnap/changelog/coldsnap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coldsnap-changelog.yml
- group: docs
  title: ''
  type: APIReference
  url: https://shopify.dev/docs/api/storefront
- group: design
  href: https://artifacts.apis.io/coldsnap/data-model/coldsnap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coldsnap-data-model.yml
- group: auth
  href: https://artifacts.apis.io/coldsnap/security/coldsnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldsnap-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coldsnap/terms/coldsnap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coldsnap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coldsnap/privacy/coldsnap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coldsnap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coldsnap/eligibility/coldsnap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coldsnap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coldsnap/data-license/coldsnap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coldsnap-data-license.yml
created: '2026-08-02'
description: ColdSnap (formerly Sigma Phase, Corp.) is a Billerica, Massachusetts hardware and frozen-confection company founded in October 2018 by Matt Fonte, whose plug-and-play countertop appliance chills and churns a single serving of premium ice cream, frozen yogurt, non-dairy dessert, frozen latte, protein shake, smoothie or frozen cocktail from a shelf-stable recyclable pod in about two minutes, with no refrigeration, plumbing or cleaning between servings. The company commercially launched in April 2024 and sells machines, pods and accessories to restaurants and bars, hotels, golf and sports clubs, colleges, senior living, car dealerships, offices, convenience stores and micro markets. Its digital surface is a Shopify-hosted commerce storefront at coldsnap.com serving a live, anonymously introspectable Storefront GraphQL API, an anonymous Model Context Protocol server at /api/mcp, a Universal Commerce Protocol (UCP) merchant profile and agentic-commerce endpoint, plus published llms.txt
  and agents.md agent-instruction documents.
image: https://cdn.shopify.com/s/files/1/0973/7895/9650/files/ColdSnap-Logo-0923-FullColor_Horizontal.png?v=1763516060
layout: provider
mcp_servers:
- description: Remote MCP server at coldsnap.com over HTTP; 5 tools listed.
  name: ColdSnap MCP Server
  slug: coldsnap-storefront
modified: '2026-08-04'
name: ColdSnap
nav: Providers
network: true
overview: 'ColdSnap is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Food and Beverage.


  ColdSnap''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, YouTube channel, authentication, and 36 more developer resources.'
random_paper: 12
scopes:
- name: ColdSnap Scopes
  scope_count: 4
  slug: coldsnap-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 48.3
    discoverability: 73.3
    operational_transparency: 35.7
  previous_composite: 38.7
  provenance:
    agentic_access: derived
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
screenshot: https://apis.io/screenshots/coldsnap/coldsnap-2026-08-07T163559.png
security:
- kind: authentication
  name: ColdSnap Authentication
  slug: coldsnap-authentication
  summary_line: none/openIdConnect/oauth2/apiKey · 6 schemes
- kind: domain-security
  name: ColdSnap Domain Security
  slug: coldsnap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Answer questions about ColdSnap's policies, shipping and store facts
  slug: coldsnap-answer-store-questions
  url: https://artifacts.apis.io/coldsnap/skills/coldsnap-answer-store-questions.md
- name: Build a ColdSnap cart and hand off to a human for checkout
  slug: coldsnap-build-a-cart
  url: https://artifacts.apis.io/coldsnap/skills/coldsnap-build-a-cart.md
- name: Find and price a ColdSnap product
  slug: coldsnap-find-and-price-a-product
  url: https://artifacts.apis.io/coldsnap/skills/coldsnap-find-and-price-a-product.md
slug: coldsnap
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Food and Beverage
- Consumer Products
- Hardware
- Appliances
- Food Service
- Agentic Commerce
- Shopify
- GraphQL
- MCP
- Universal Commerce Protocol
website: https://coldsnap.com/
---
