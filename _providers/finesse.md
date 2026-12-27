---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Agent-facing commerce endpoint implementing the Universal Commerce Protocol (version 2026-04-08, with 2026-01-23 also supported) over MCP/JSON-RPC 2.0. Thirteen tools cover catalog search and lookup, '
  name: FINESSE UCP Commerce MCP API
  slug: finesse-ucp-commerce-mcp-api
- description: 'Unauthenticated read-only product endpoints that FINESSE documents for agents in its own agents.md: a paged product feed at /products.json, per-product and per-collection JSON, product search, and a s'
  name: FINESSE Storefront JSON (read-only)
  slug: finesse-storefront-json-read-only
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/finesse/security/finesse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finesse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finesse.us/
- group: docs
  title: ''
  type: Documentation
  url: https://finesse.us/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://finesse.us/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://finesse.us/agents.md
- group: operate
  title: ''
  type: Support
  url: https://finesse.us/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://finesse.us/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://finesse.us/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://finesse.us/account/register
- group: start
  title: ''
  type: Login
  url: https://finesse.us/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finesse.us/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finesse.us/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/finesse/mcp/finesse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finesse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finesse/llms/finesse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finesse-llms.txt
- group: agent
  href: https://artifacts.apis.io/finesse/well-known/finesse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finesse-well-known.yml
- group: agent
  href: https://artifacts.apis.io/finesse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/finesse/authentication/finesse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finesse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finesse/scopes/finesse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finesse-scopes.yml
- group: other
  href: https://artifacts.apis.io/finesse/well-known/finesse-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/finesse-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/finesse/conventions/finesse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finesse-conventions.yml
- group: design
  href: https://artifacts.apis.io/finesse/errors/finesse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finesse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finesse/data-model/finesse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finesse-data-model.yml
- group: design
  href: https://artifacts.apis.io/finesse/lifecycle/finesse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finesse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finesse/conformance/finesse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finesse-conformance.yml
- group: operate
  href: https://artifacts.apis.io/finesse/rate-limits/finesse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finesse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finesse/plans/finesse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finesse-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/finesse/terms/finesse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finesse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finesse/privacy/finesse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finesse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finesse/eligibility/finesse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finesse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finesse/ai-preferences/finesse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finesse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finesse/data-license/finesse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finesse-data-license.yml
created: '2026-08-12'
description: 'FINESSE is a Los Angeles direct-to-consumer womenswear brand, founded in 2018, that positions itself as an AI-driven fashion house: proprietary demand-prediction models combined with weekly community votes decide which styles get produced and in what quantity, which the company frames as an answer to overproduction and fashion waste. It sells dresses, tops, bottoms, jumpsuits, outerwear, footwear and accessories in sizes XS-3X. FINESSE publishes no developer API program, but its storefront at finesse.us ships a genuine agent surface: a live Universal Commerce Protocol merchant profile at /.well-known/ucp, an unauthenticated MCP endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools with full JSON Schema inputs, an /agents.md instruction document advertised through a dedicated agentic-discovery sitemap, a mirroring /llms.txt, and OAuth 2.0 / OpenID Connect metadata for shopper accounts on account.finesse.us.'
image: https://finesse.us/cdn/shop/files/opt-1.jpg?v=1745528244
layout: provider
mcp_servers:
- description: Remote MCP server at finesse.us over HTTP; 13 tools listed.
  name: FINESSE UCP Commerce MCP
  slug: finesse-ucp-commerce-mcp
modified: '2026-08-12'
name: FINESSE
nav: Providers
network: true
overview: 'FINESSE is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  FINESSE''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 24 more developer resources.'
plans:
- name: FINESSE Plans Pricing
  plan_count: 0
  slug: finesse-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: FINESSE Rate Limits
  slug: finesse-rate-limits
scopes:
- name: FINESSE Scopes
  scope_count: 4
  slug: finesse-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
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
screenshot: https://apis.io/screenshots/finesse/finesse-2026-09-02T145514.png
security:
- kind: authentication
  name: FINESSE Authentication
  slug: finesse-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: FINESSE Domain Security
  slug: finesse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: finesse-agentic-checkout
  slug: finesse-agentic-checkout
  url: https://artifacts.apis.io/finesse/skills/finesse-agentic-checkout.md
- name: finesse-catalog-browse
  slug: finesse-catalog-browse
  url: https://artifacts.apis.io/finesse/skills/finesse-catalog-browse.md
slug: finesse
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Agent-Native
- Shopify
- Consumer
website: https://finesse.us/
---
