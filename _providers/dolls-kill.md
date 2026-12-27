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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Dolls Kill Universal Commerce Protocol (UCP) endpoint, served over MCP at /api/ucp/mcp. Anonymous tools/list returns 13 tools with full JSON Schema input contracts covering catalog search and look
  name: Dolls Kill UCP Commerce MCP API
  slug: dolls-kill-ucp-commerce-mcp-api
- description: The Shopify Storefront GraphQL API as served from Dolls Kill's own host at /api/{version}/graphql.json. Anonymous introspection succeeds without a storefront access token, returning 424 types, 31 root
  name: Dolls Kill Storefront GraphQL API
  slug: dolls-kill-storefront-graphql-api
- description: 'The read-only, unauthenticated JSON endpoints Dolls Kill documents in its own agents.md for agents that only need to browse the store: /products.json, /products/{handle}.json, /collections/{handle}/pr'
  name: Dolls Kill Storefront Product JSON API
  slug: dolls-kill-storefront-product-json-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.dollskill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dollskill.com/agents.md
- group: agent
  href: https://artifacts.apis.io/dolls-kill/llms/dolls-kill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dolls-kill-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://help.dollskill.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.dollskill.com/
- group: start
  title: ''
  type: SignUp
  url: https://account.dollskill.com/authentication/login
- group: start
  title: ''
  type: Login
  url: https://account.dollskill.com/authentication/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dollskill.com/pages/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dollskill.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dolls-kill/authentication/dolls-kill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dolls-kill-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dolls-kill/scopes/dolls-kill-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dolls-kill-scopes.yml
- group: agent
  href: https://artifacts.apis.io/dolls-kill/well-known/dolls-kill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dolls-kill-well-known.yml
- group: design
  href: https://artifacts.apis.io/dolls-kill/conventions/dolls-kill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dolls-kill-conventions.yml
- group: design
  href: https://artifacts.apis.io/dolls-kill/conventions/dolls-kill-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dolls-kill-conventions.yml
- group: design
  href: https://artifacts.apis.io/dolls-kill/errors/dolls-kill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dolls-kill-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/dolls-kill/rate-limits/dolls-kill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dolls-kill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dolls-kill/plans/dolls-kill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dolls-kill-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dolls-kill/lifecycle/dolls-kill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dolls-kill-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dolls-kill/conformance/dolls-kill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dolls-kill-conformance.yml
- group: build
  href: https://artifacts.apis.io/dolls-kill/packages/dolls-kill-packages.yml
  title: ''
  type: Packages
  url: packages/dolls-kill-packages.yml
- group: agent
  href: https://artifacts.apis.io/dolls-kill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dolls-kill/security/dolls-kill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dolls-kill-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/dolls-kill_stock/
- group: commercial
  href: https://artifacts.apis.io/dolls-kill/terms/dolls-kill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dolls-kill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dolls-kill/privacy/dolls-kill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dolls-kill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dolls-kill/eligibility/dolls-kill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dolls-kill-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dolls-kill/ai-preferences/dolls-kill-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dolls-kill-ai-preferences.yml
created: '2026-08-12'
description: 'Dolls Kill is a Los Angeles-based online fashion boutique for alternative, punk, goth, glam, rave and festival style, founded in 2011 and operating dollskill.com plus physical store locations. Its commerce platform runs on Shopify, and its public machine-readable surface is agent-facing rather than a conventional developer program: the storefront serves an agents.md / llms.txt agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live anonymous-readable MCP endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools, an openly introspectable Shopify Storefront GraphQL API, and OAuth 2.0 / OpenID Connect discovery for customer accounts. Dolls Kill publishes no developer portal, no OpenAPI, no SDKs and no API pricing — the API surface exists to let shopping agents transact, under an explicit human-approval-before-payment rule.'
image: https://www.dollskill.com/cdn/shop/files/logo.jpg?v=1709315110
layout: provider
mcp_servers:
- description: Remote MCP server at www.dollskill.com over HTTP; 13 tools listed.
  name: Dolls Kill MCP Server
  slug: universal-commerce
modified: '2026-08-12'
name: Dolls Kill
nav: Providers
network: true
overview: 'Dolls Kill is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  Dolls Kill''s developer surface includes documentation, support, signup flow, authentication, and 23 more developer resources.'
plans:
- name: Dolls Kill Plans Pricing
  plan_count: 0
  slug: dolls-kill-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Dolls Kill Rate Limits
  slug: dolls-kill-rate-limits
scopes:
- name: Dolls Kill Scopes
  scope_count: 4
  slug: dolls-kill-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 28.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 27.3
    discoverability: 71.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.8
  provenance:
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
screenshot: https://apis.io/screenshots/dolls-kill/dolls-kill-2026-10-11T103851.png
security:
- kind: authentication
  name: Dolls Kill Authentication
  slug: dolls-kill-authentication
  summary_line: none/oauth2/openIdConnect/apiKey · 4 schemes
- kind: domain-security
  name: Dolls Kill Domain Security
  slug: dolls-kill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build a Dolls Kill cart and complete checkout with buyer approval
  slug: dolls-kill-cart-and-checkout
  url: https://artifacts.apis.io/dolls-kill/skills/dolls-kill-cart-and-checkout.md
- name: Discover the Dolls Kill agent commerce surface
  slug: dolls-kill-discover-agent-surface
  url: https://artifacts.apis.io/dolls-kill/skills/dolls-kill-discover-agent-surface.md
- name: Search and read the Dolls Kill catalog
  slug: dolls-kill-search-catalog
  url: https://artifacts.apis.io/dolls-kill/skills/dolls-kill-search-catalog.md
slug: dolls-kill
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Commerce
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- GraphQL
- Direct to Consumer
website: https://www.dollskill.com/
---
