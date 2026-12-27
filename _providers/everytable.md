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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Everytable Agentic Access
  operation_count: 6
  slug: everytable-agentic-access
  summary_line: 6 operations
api_count: 3
apis:
- description: Everytable's Shopify storefront implements the Universal Commerce Protocol (UCP) and exposes it to agents as a Model Context Protocol (MCP) endpoint at https://everytable.com/api/ucp/mcp. The store ad
  name: Everytable Agentic Commerce API (UCP over MCP)
  slug: everytable-agentic-commerce-api-ucp-over-mcp
- description: 'Read-only product and collection JSON surfaced by the Everytable Shopify storefront and documented by Everytable in its own /llms.txt: product JSON at /products/{handle}.json, collection product JSON '
  name: Everytable Storefront Catalog (JSON)
  slug: everytable-storefront-catalog-json
- description: Shopify Customer Accounts authorization server for Everytable, discoverable anonymously at https://everytable.com/.well-known/openid-configuration and /.well-known/oauth-authorization-server. Issuer h
  name: Everytable Customer Account (OAuth 2.0 / OpenID Connect)
  slug: everytable-customer-account-oauth-20-openid-connect
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://everytable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://everytable.com/agents.md
- group: company
  title: ''
  type: Blog
  url: https://everytable.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://everytable.com/pages/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://everytable.com/pages/subscriptions
- group: start
  title: ''
  type: Login
  url: https://everytable.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everytable.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everytable.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://everytable.com/policies/refund-policy
- group: agent
  href: https://artifacts.apis.io/everytable/llms/everytable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everytable-llms.txt
- group: agent
  href: https://artifacts.apis.io/everytable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/everytable/mcp/everytable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everytable-mcp.yml
- group: agent
  href: https://artifacts.apis.io/everytable/agentic-access/everytable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everytable-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/everytable/well-known/everytable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everytable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/everytable/authentication/everytable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everytable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everytable/scopes/everytable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everytable-scopes.yml
- group: design
  href: https://artifacts.apis.io/everytable/conformance/everytable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everytable-conformance.yml
- group: design
  href: https://artifacts.apis.io/everytable/errors/everytable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everytable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everytable/lifecycle/everytable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everytable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everytable/conventions/everytable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everytable-conventions.yml
- group: design
  href: https://artifacts.apis.io/everytable/conventions/everytable-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everytable-conventions.yml
- group: operate
  href: https://artifacts.apis.io/everytable/rate-limits/everytable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everytable-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/everytable/security/everytable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everytable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/everytable/terms/everytable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everytable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everytable/privacy/everytable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everytable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everytable/eligibility/everytable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everytable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everytable/ai-preferences/everytable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everytable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everytable/data-license/everytable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everytable-data-license.yml
created: '2026-08-04'
description: Everytable is a Los Angeles-based food company and social enterprise founded in 2015 by Sam Polk that sells scratch-cooked, ready-to-eat meals — bowls, salads, wraps, sandwiches, soups, kids meals and breakfast — through grab-and-go storefronts across Southern California and New York City, a home meal-delivery subscription, and food-service programs for workplaces (Everytable@WORK) and K-12 schools. Its variable-pricing model sets meal prices against the income level of each neighborhood it serves. Everytable runs no traditional developer program; its machine-readable surface is its Shopify storefront, which publishes agent-facing instructions at /agents.md and /llms.txt and implements the Universal Commerce Protocol (UCP) over an MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout, backed by Shopify Customer Account OAuth 2.0 / OpenID Connect.
image: https://everytable.com/cdn/shop/files/Favicon.png?v=1750436309
layout: provider
mcp_servers:
- description: Remote MCP server at everytable.com over HTTP.
  name: Everytable MCP Server
  slug: everytable-ucp-shopping
modified: '2026-08-04'
name: Everytable
nav: Providers
network: true
overview: 'Everytable is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Restaurant, Meal Delivery, and E-Commerce.


  Everytable''s developer surface includes documentation, engineering blog, support, pricing, authentication, and 23 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 0
  name: Everytable Rate Limits
  slug: everytable-rate-limits
scopes:
- name: Everytable Scopes
  scope_count: 4
  slug: everytable-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.5
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/everytable/everytable-2026-08-07T165045.png
security:
- kind: authentication
  name: Everytable Authentication
  slug: everytable-authentication
  summary_line: openIdConnect/oauth2/none · 3 schemes
- kind: domain-security
  name: Everytable Domain Security
  slug: everytable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everytable
tags:
- Company
- Food
- Restaurant
- Meal Delivery
- E-Commerce
- Agentic Commerce
- Shopify
- Social Enterprise
- Nutrition
- Subscription
website: https://everytable.com/
---
