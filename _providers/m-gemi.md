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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Universal Commerce Protocol (UCP) shopping service for the M.Gemi store, exposed over Model Context Protocol at https://mgemi.com/api/ucp/mcp. An anonymous tools/list returns 13 tools with full JS
  name: M.Gemi UCP Commerce MCP API
  slug: mgemi-ucp-commerce-mcp-api
- description: 'The read-only Shopify storefront JSON surface for the M.Gemi catalog, documented by the store''s own /llms.txt for agents that only need to read store data without transacting: /products.json, /product'
  name: M.Gemi Storefront Product JSON
  slug: mgemi-storefront-product-json
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://mgemi.com
- group: docs
  title: ''
  type: Documentation
  url: https://mgemi.com/agents.md
- group: agent
  href: https://artifacts.apis.io/m-gemi/llms/m-gemi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m-gemi-llms.txt
- group: agent
  href: https://artifacts.apis.io/m-gemi/mcp/m-gemi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/m-gemi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/m-gemi/well-known/m-gemi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/m-gemi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/m-gemi/authentication/m-gemi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/m-gemi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/m-gemi/scopes/m-gemi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/m-gemi-scopes.yml
- group: design
  href: https://artifacts.apis.io/m-gemi/conventions/m-gemi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/m-gemi-conventions.yml
- group: design
  href: https://artifacts.apis.io/m-gemi/conventions/m-gemi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/m-gemi-conventions.yml
- group: design
  href: https://artifacts.apis.io/m-gemi/conformance/m-gemi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/m-gemi-conformance.yml
- group: operate
  href: https://artifacts.apis.io/m-gemi/rate-limits/m-gemi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/m-gemi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/m-gemi/errors/m-gemi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/m-gemi-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/m-gemi/plans/m-gemi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/m-gemi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/m-gemi/lifecycle/m-gemi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/m-gemi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/m-gemi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/m-gemi/security/m-gemi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m-gemi-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://mgemi.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://mgemi.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://mgemi.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mgemi.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mgemi.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/m-gemi/terms/m-gemi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/m-gemi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/m-gemi/privacy/m-gemi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/m-gemi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/m-gemi/eligibility/m-gemi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/m-gemi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/m-gemi/data-license/m-gemi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/m-gemi-data-license.yml
created: '2026-08-25'
description: 'M.Gemi is a Boston-based direct-to-consumer footwear and leather-goods brand founded in 2015 by Maria Gangemi and Cheryl Kaplan, selling handcrafted Italian shoes and handbags made in small batches by family-owned workshops across Italy and released weekly. Its public API surface is not a developer program but an agent-commerce surface: the mgemi.com storefront publishes an /llms.txt and /agents.md agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a live, unauthenticated Model Context Protocol endpoint at /api/ucp/mcp exposing 13 tools for catalog search, cart, checkout and order retrieval, alongside the read-only Shopify storefront product JSON endpoints its own agent instructions document. Customer identity is served by a Shopify Customer Account OpenID Connect discovery document on the store host.'
image: https://cdn.shopify.com/s/files/1/0136/6648/4283/files/logomark2_d8d577da-e62c-4ca0-85a8-03466eb5c403.png?v=1632354360
layout: provider
mcp_servers:
- description: The Universal Commerce Protocol (UCP) shopping service for the M.Gemi store, exposed over Model Context Protocol. Advertised by the store's own /llms.txt and /agents.md and registered in the UCP merch
  name: M.Gemi UCP Commerce MCP Server
  slug: m-gemi-ucp-commerce-mcp-server
modified: '2026-08-25'
name: M.Gemi
nav: Providers
network: true
overview: 'M.Gemi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Footwear.


  M.Gemi''s developer surface includes documentation, authentication, support, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: M.Gemi Plans Pricing
  plan_count: 0
  slug: m-gemi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: M.Gemi Rate Limits
  slug: m-gemi-rate-limits
scopes:
- name: M.Gemi Scopes
  scope_count: 4
  slug: m-gemi-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/m-gemi/m-gemi-2026-09-02T150434.png
security:
- kind: authentication
  name: M.Gemi Authentication
  slug: m-gemi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: M.Gemi Domain Security
  slug: m-gemi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: m-gemi-agentic-purchase
  slug: m-gemi-agentic-purchase
  url: https://artifacts.apis.io/m-gemi/skills/m-gemi-agentic-purchase.md
- name: m-gemi-catalog-search
  slug: m-gemi-catalog-search
  url: https://artifacts.apis.io/m-gemi/skills/m-gemi-catalog-search.md
slug: m-gemi
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Footwear
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Catalog
- Checkout
website: https://mgemi.com
---
