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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous JSON-RPC 2.0 / Model Context Protocol endpoint implementing the Universal Commerce Protocol shopping service (version 2026-04-08). A tools/list call returns 13 tools with JSON Schema input c
  name: Flying Embers Commerce API (UCP over MCP)
  slug: flying-embers-commerce-mcp
- description: 'Unauthenticated read-only storefront JSON the merchant documents for agents that only need to read store data: product and collection JSON, product search, and the sitemap. Documented in the merchant'''
  name: Flying Embers Storefront Product JSON
  slug: flying-embers-storefront-json
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/flying-embers/security/flying-embers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flying-embers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flyingembers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flyingembers.com/agents.md
- group: company
  title: ''
  type: Blog
  url: https://www.flyingembers.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.flyingembers.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.flyingembers.com/pages/faq
- group: start
  title: ''
  type: Login
  url: https://www.flyingembers.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flyingembers.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flyingembers.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/flying-embers/mcp/flying-embers-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flying-embers-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flying-embers/llms/flying-embers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flying-embers-llms.txt
- group: agent
  href: https://artifacts.apis.io/flying-embers/well-known/flying-embers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flying-embers-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flying-embers/authentication/flying-embers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flying-embers-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flying-embers/scopes/flying-embers-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flying-embers-scopes.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/conventions/flying-embers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flying-embers-conventions.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/conventions/flying-embers-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flying-embers-conventions.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/conformance/flying-embers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flying-embers-conformance.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/errors/flying-embers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flying-embers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/lifecycle/flying-embers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flying-embers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flying-embers/data-model/flying-embers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flying-embers-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flying-embers/rate-limits/flying-embers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flying-embers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flying-embers/plans/flying-embers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flying-embers-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/flying-embers/packages/flying-embers-packages.yml
  title: ''
  type: Packages
  url: packages/flying-embers-packages.yml
- group: agent
  href: https://artifacts.apis.io/flying-embers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: Forge Global listing
  type: SecondaryMarket
  url: https://forgeglobal.com/flying-embers_stock/
- group: commercial
  href: https://artifacts.apis.io/flying-embers/terms/flying-embers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flying-embers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flying-embers/privacy/flying-embers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flying-embers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flying-embers/eligibility/flying-embers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flying-embers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flying-embers/ai-preferences/flying-embers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flying-embers-ai-preferences.yml
created: '2026-08-16'
description: 'Flying Embers is a Ventura, California beverage company founded in 2017 by Bill Moses (co-founder of KeVita) that brews USDA-organic hard kombucha, canned cocktails and hard seltzers, sold in retail across the United States and direct-to-consumer from flyingembers.com. It is not a software vendor and runs no developer program, but its Shopify-hosted storefront serves a real, live agent surface from its own domain: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an anonymous Model Context Protocol endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools with full JSON Schema input contracts, a published /llms.txt and /agents.md carrying agent operating instructions, and OIDC/OAuth 2.0 discovery documents for customer accounts. Payment completion is explicitly gated on contemporaneous human approval and on an idempotency key.'
image: https://www.flyingembers.com/cdn/shop/files/fe-social-logo.png?v=1692298714
layout: provider
mcp_servers:
- description: Flying Embers serves a live, unauthenticated Model Context Protocol endpoint on its own domain as part of the Universal Commerce Protocol (UCP) shopping service. A tools/list call returns 13 real tool
  name: Flying Embers Commerce MCP (UCP)
  slug: flying-embers-ucp-shopping
modified: '2026-08-16'
name: Flying Embers
nav: Providers
network: true
overview: 'Flying Embers is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Beverages.


  Flying Embers'' developer surface includes documentation, engineering blog, support, authentication, and 25 more developer resources.'
plans:
- name: Flying Embers Plans Pricing
  plan_count: 0
  slug: flying-embers-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Flying Embers Rate Limits
  slug: flying-embers-rate-limits
scopes:
- name: Flying Embers Scopes
  scope_count: 4
  slug: flying-embers-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 27.4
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
screenshot: https://apis.io/screenshots/flying-embers/flying-embers-2026-09-02T145532.png
security:
- kind: authentication
  name: Flying Embers Authentication
  slug: flying-embers-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Flying Embers Domain Security
  slug: flying-embers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse and look up the Flying Embers catalog
  slug: flying-embers-browse-catalog
  url: https://artifacts.apis.io/flying-embers/skills/flying-embers-browse-catalog.md
- name: Build and manage a Flying Embers cart
  slug: flying-embers-build-a-cart
  url: https://artifacts.apis.io/flying-embers/skills/flying-embers-build-a-cart.md
- name: Complete a Flying Embers checkout with human approval
  slug: flying-embers-checkout-with-human-approval
  url: https://artifacts.apis.io/flying-embers/skills/flying-embers-checkout-with-human-approval.md
slug: flying-embers
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Beverages
- Consumer Packaged Goods
- Agentic Commerce
- MCP
- Shopify
- Direct to Consumer
website: https://www.flyingembers.com/
---
