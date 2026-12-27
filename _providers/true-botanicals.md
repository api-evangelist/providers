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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Universal Commerce Protocol shopping service True Botanicals serves at its own domain. A POST to /api/ucp/mcp answers an unauthenticated MCP tools/list with 13 tools — search_catalog, lookup_catal
  name: True Botanicals UCP Agent Commerce (MCP)
  slug: true-botanicals-ucp-agent-commerce-mcp
- description: 'The Shopify Storefront GraphQL API as served on True Botanicals'' own domain. Introspection and catalog queries answered keyless on 2026-08-30 (424 types; shop.name returned "True Botanicals"), so the '
  name: True Botanicals Storefront GraphQL (Shopify)
  slug: true-botanicals-storefront-graphql-shopify
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://truebotanicals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://truebotanicals.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://truebotanicals.com/pages/contact-us
- group: start
  title: ''
  type: Login
  url: https://truebotanicals.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://truebotanicals.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truebotanicals.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truebotanicals.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/true-botanicals/llms/true-botanicals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/true-botanicals-llms.txt
- group: agent
  href: https://artifacts.apis.io/true-botanicals/mcp/true-botanicals-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/true-botanicals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/true-botanicals/well-known/true-botanicals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/true-botanicals-well-known.yml
- group: auth
  href: https://artifacts.apis.io/true-botanicals/authentication/true-botanicals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/true-botanicals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/true-botanicals/scopes/true-botanicals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/true-botanicals-scopes.yml
- group: design
  href: https://artifacts.apis.io/true-botanicals/conformance/true-botanicals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/true-botanicals-conformance.yml
- group: design
  href: https://artifacts.apis.io/true-botanicals/conventions/true-botanicals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/true-botanicals-conventions.yml
- group: design
  href: https://artifacts.apis.io/true-botanicals/lifecycle/true-botanicals-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/true-botanicals-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/true-botanicals/rate-limits/true-botanicals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/true-botanicals-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/true-botanicals/plans/true-botanicals-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/true-botanicals-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/true-botanicals/data-model/true-botanicals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/true-botanicals-data-model.yml
- group: design
  href: https://artifacts.apis.io/true-botanicals/errors/true-botanicals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/true-botanicals-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/true-botanicals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/true-botanicals/security/true-botanicals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true-botanicals-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/true-botanicals/terms/true-botanicals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/true-botanicals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/true-botanicals/privacy/true-botanicals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/true-botanicals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/true-botanicals/eligibility/true-botanicals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/true-botanicals-eligibility.yml
created: '2026-08-30'
description: True Botanicals is a clean-luxury skincare company selling clinically tested, MADE SAFE certified face and body products direct to consumers from truebotanicals.com. It is not a developer-tools company and publishes no developer portal, API keys or SDKs; its machine-readable surface is the agent-commerce layer its Shopify storefront exposes on its own domain — an llms.txt and agents.md at the site root, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an unauthenticated MCP endpoint at /api/ucp/mcp serving 13 catalog, cart, checkout and order tools, a keyless Shopify Storefront GraphQL endpoint, and OAuth 2.0 / OpenID Connect discovery documents for Shopify customer accounts. Every artifact in this repo was probed live from truebotanicals.com; the schemas behind them are platform-authored by Shopify and shared with every Shopify merchant, and are recorded here as served, not as contracts True Botanicals authored.
image: https://truebotanicals.com/cdn/shop/files/TB_True_Botanicals_f873166b-61da-41ce-8c3d-ea2ab3565a12.png?v=1772667499
layout: provider
mcp_servers:
- description: Remote MCP server at truebotanicals.com over HTTP; 13 tools listed.
  name: True Botanicals MCP Server
  slug: true-botanicals-ucp-shopping
modified: '2026-08-30'
name: True Botanicals
nav: Providers
network: true
overview: 'True Botanicals is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Beauty, and Skincare.


  True Botanicals'' developer surface includes documentation, support, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: True Botanicals Plans Pricing
  plan_count: 0
  slug: true-botanicals-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: True Botanicals Rate Limits
  slug: true-botanicals-rate-limits
scopes:
- name: True Botanicals Scopes
  scope_count: 4
  slug: true-botanicals-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 28.0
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
screenshot: https://apis.io/screenshots/true-botanicals/true-botanicals-2026-09-02T164331.png
security:
- kind: authentication
  name: True Botanicals Authentication
  slug: true-botanicals-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: True Botanicals Domain Security
  slug: true-botanicals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: true-botanicals-cart-and-checkout
  slug: true-botanicals-cart-and-checkout
  url: https://artifacts.apis.io/true-botanicals/skills/true-botanicals-cart-and-checkout.md
- name: true-botanicals-catalog-search
  slug: true-botanicals-catalog-search
  url: https://artifacts.apis.io/true-botanicals/skills/true-botanicals-catalog-search.md
slug: true-botanicals
tags:
- Company
- Retail
- E-Commerce
- Beauty
- Skincare
- Consumer Goods
- Direct to Consumer
- Agentic Commerce
- Shopify
- MCP
- Universal Commerce Protocol
website: https://truebotanicals.com/
---
