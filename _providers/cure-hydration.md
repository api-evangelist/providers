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
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 42.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'A live, first-party, anonymously discoverable Model Context Protocol server implementing the Shopify Universal Commerce Protocol shopping service for the CURE storefront. Thirteen tools cover catalog '
  name: CURE Universal Commerce Protocol (UCP) MCP Server
  slug: cure-universal-commerce-protocol-ucp-mcp-server
- description: 'The Shopify Storefront GraphQL API served on Cure Hydration''s own apex domain, pinned to API version 2026-04. Full introspection answered anonymously on 2026-08-11 — 416 types, 35 root queries and 41 '
  name: CURE Storefront GraphQL API
  slug: cure-storefront-graphql-api
- description: Read-only, unauthenticated JSON endpoints the store documents for agents in /agents.md — product list, product detail by handle, collection list, collection products, store metadata and search. Unvers
  name: CURE Storefront JSON Endpoints
  slug: cure-storefront-json-endpoints
artifact_total: 14
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.curehydration.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://www.curehydration.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.curehydration.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.curehydration.com/llms.txt
- group: start
  href: https://artifacts.apis.io/cure-hydration/skills/cure-hydration-browse-catalog.md
  title: ''
  type: GettingStarted
  url: skills/cure-hydration-browse-catalog.md
- group: operate
  title: ''
  type: Support
  url: https://www.curehydration.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.curehydration.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://www.curehydration.com/blogs/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.curehydration.com/collections/shop-all
- group: start
  title: ''
  type: SignUp
  url: https://www.curehydration.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curehydration.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curehydration.com/policies/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.curehydration.com/pages/about-us
- group: agent
  href: https://artifacts.apis.io/cure-hydration/llms/cure-hydration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cure-hydration-llms.txt
- group: agent
  href: https://artifacts.apis.io/cure-hydration/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cure-hydration/mcp/cure-hydration-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cure-hydration-mcp.yml
- group: build
  href: https://artifacts.apis.io/cure-hydration/mcp/cure-hydration-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cure-hydration-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/cure-hydration/graphql/cure-hydration-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/cure-hydration-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/cure-hydration/well-known/cure-hydration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cure-hydration-well-known.yml
- group: other
  href: https://artifacts.apis.io/cure-hydration/well-known/cure-hydration-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/cure-hydration-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/cure-hydration/authentication/cure-hydration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cure-hydration-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cure-hydration/scopes/cure-hydration-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cure-hydration-scopes.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/conventions/cure-hydration-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cure-hydration-conventions.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/conventions/cure-hydration-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cure-hydration-conventions.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/errors/cure-hydration-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cure-hydration-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/cure-hydration/rate-limits/cure-hydration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cure-hydration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cure-hydration/plans/cure-hydration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cure-hydration-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/lifecycle/cure-hydration-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cure-hydration-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/conformance/cure-hydration-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cure-hydration-conformance.yml
- group: design
  href: https://artifacts.apis.io/cure-hydration/data-model/cure-hydration-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cure-hydration-data-model.yml
- group: build
  href: https://artifacts.apis.io/cure-hydration/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: auth
  href: https://artifacts.apis.io/cure-hydration/security/cure-hydration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cure-hydration-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cure-hydration/terms/cure-hydration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cure-hydration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cure-hydration/privacy/cure-hydration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cure-hydration-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cure-hydration/eligibility/cure-hydration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cure-hydration-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cure-hydration/ai-preferences/cure-hydration-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cure-hydration-ai-preferences.yml
created: '2026-08-11'
description: 'Cure Hydration (CURE) is a New York based direct-to-consumer beverage brand founded in 2019 by Lauren Picasso, selling plant-based electrolyte drink mixes built on the World Health Organization''s Oral Rehydration Solution formula — organic coconut water, pink Himalayan salt, no added sugar. It is not a software company and it runs no developer programme, but its Shopify storefront serves a substantive first-party machine surface: a live Universal Commerce Protocol (UCP 2026-04-08) MCP server at /api/ucp/mcp with 13 catalog, cart, checkout and order tools, an anonymously introspectable Storefront GraphQL API, agent instructions at /agents.md and /llms.txt, a dedicated agent-discovery sitemap, and OpenID Connect discovery for shopper accounts. This profile records that surface as probed.'
examples:
- key_count: 1
  name: Cure Hydration Collections Example
  slug: cure-hydration-collections-example
- key_count: 16
  name: Cure Hydration Meta Example
  slug: cure-hydration-meta-example
- key_count: 1
  name: Cure Hydration Products Example
  slug: cure-hydration-products-example
image: https://www.curehydration.com/cdn/shop/files/cure-logo1.jpg?v=1646413004
layout: provider
mcp_servers:
- description: CURE (Cure Hydration) serves a live, first-party, anonymously reachable Model Context Protocol server on its own domain at /api/ucp/mcp. It is the Shopify Universal Commerce Protocol (UCP) shopping se
  name: CURE Universal Commerce Protocol (UCP) MCP Server
  slug: cure-universal-commerce-protocol-ucp-mcp-server
modified: '2026-10-06'
name: Cure Hydration
nav: Providers
network: true
overview: 'Cure Hydration is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Beverages, Health and Wellness, and E-Commerce.


  Cure Hydration''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Cure Hydration Plans Pricing
  plan_count: 0
  slug: cure-hydration-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Cure Hydration Rate Limits
  slug: cure-hydration-rate-limits
scopes:
- name: Cure Hydration Scopes
  scope_count: 4
  slug: cure-hydration-scopes
  summary_line: 4 scopes · authorization_code/refresh_token/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 17.9
    developer_ergonomics: 53.5
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 35.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cure-hydration/cure-hydration-2026-08-17T080844.png
security:
- kind: authentication
  name: Cure Hydration Authentication
  slug: cure-hydration-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cure Hydration Domain Security
  slug: cure-hydration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: agentic-purchase
  slug: cure-hydration-agentic-purchase
  url: https://artifacts.apis.io/cure-hydration/skills/cure-hydration-agentic-purchase.md
- name: browse-catalog
  slug: cure-hydration-browse-catalog
  url: https://artifacts.apis.io/cure-hydration/skills/cure-hydration-browse-catalog.md
slug: cure-hydration
tags:
- Company
- Consumer Packaged Goods
- Beverages
- Health and Wellness
- E-Commerce
- Direct to Consumer
- Retail
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- GraphQL
website: https://www.curehydration.com
---
