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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the drinkhint.com storefront. Discovery is published at https://www.drinkhint.com/.well-known/ucp (Universal Commerce Protocol merchant profile, versions 2026-04-0
  name: Hint Agentic Commerce (UCP / MCP)
  slug: hint-agentic-commerce-ucp-mcp
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/hint/security/hint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drinkhint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.drinkhint.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://www.drinkhint.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.drinkhint.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://www.drinkhint.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drinkhint.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drinkhint.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/hint/mcp/hint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hint/llms/hint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hint-llms.txt
- group: agent
  href: https://artifacts.apis.io/hint/well-known/hint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hint/authentication/hint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hint/scopes/hint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hint-scopes.yml
- group: design
  href: https://artifacts.apis.io/hint/conventions/hint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hint-conventions.yml
- group: design
  href: https://artifacts.apis.io/hint/conventions/hint-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hint-conventions.yml
- group: design
  href: https://artifacts.apis.io/hint/errors/hint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hint/conformance/hint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hint-conformance.yml
- group: design
  href: https://artifacts.apis.io/hint/lifecycle/hint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hint-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hint/rate-limits/hint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hint/plans/hint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hint-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hint/data-model/hint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hint-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hint/terms/hint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hint/privacy/hint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hint-privacy-policy.yml
created: '2026-08-22'
description: 'Hint Inc. is a San Francisco based beverage company founded in 2005 by Kara Goldin, known for fruit-infused unsweetened water sold in still, sparkling, caffeinated and kids formats across 25+ flavors. A large share of its business is direct-to-consumer through its own storefront at drinkhint.com, which runs on Shopify. Hint publishes no traditional developer program, SDKs or OpenAPI, but the storefront does expose a live, anonymous agent surface: an agents.md / llms.txt agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a Model Context Protocol endpoint at /api/ucp/mcp that answers tools/list with 13 real catalog, cart, checkout and order tools. Checkout explicitly requires contemporaneous human approval before payment.'
image: https://www.drinkhint.com/cdn/shop/files/Logo_Hint-Wordmark-Droplet-Secondary-2_Color.png?v=1762813167
layout: provider
mcp_servers:
- description: drinkhint.com serves a live Model Context Protocol endpoint for agent-driven commerce against Hint's own product catalog. It is reachable anonymously — an unauthenticated POST of {"jsonrpc":"2.0","id"
  name: Hint Storefront Agentic Commerce MCP
  slug: hint-storefront-agentic-commerce-mcp
modified: '2026-08-22'
name: Hint
nav: Providers
network: true
overview: 'Hint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Consumer Packaged Goods, E-Commerce, and Direct to Consumer.


  Hint''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Hint Plans Pricing
  plan_count: 0
  slug: hint-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Hint Rate Limits
  slug: hint-rate-limits
scopes:
- name: Hint Scopes
  scope_count: 4
  slug: hint-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.1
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
screenshot: https://apis.io/screenshots/hint/hint-2026-09-02T145732.png
security:
- kind: authentication
  name: Hint Authentication
  slug: hint-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hint Domain Security
  slug: hint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hint-cart-to-checkout
  slug: hint-cart-to-checkout
  url: https://artifacts.apis.io/hint/skills/hint-cart-to-checkout.md
- name: hint-catalog-discovery
  slug: hint-catalog-discovery
  url: https://artifacts.apis.io/hint/skills/hint-catalog-discovery.md
slug: hint
tags:
- Company
- Beverages
- Consumer Packaged Goods
- E-Commerce
- Direct to Consumer
- Retail
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://www.drinkhint.com/
---
