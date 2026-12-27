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
api_count: 1
apis:
- description: The anonymous Model Context Protocol endpoint ZBiotics serves on its own domain, implementing the Universal Commerce Protocol dev.ucp.shopping service at version 2026-08-25. tools/list answers without
  name: ZBiotics Universal Commerce MCP API
  slug: zbiotics-universal-commerce-mcp-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://zbiotics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zbiotics.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://zbiotics.com/pages/faqs
- group: company
  title: ''
  type: Blog
  url: https://zbiotics.com/blogs/journal
- group: company
  title: ''
  type: BlogRSS
  url: https://zbiotics.com/blogs/journal.atom
- group: commercial
  title: ''
  type: Pricing
  url: https://zbiotics.com/products/zbiotics
- group: start
  title: ''
  type: SignUp
  url: https://zbiotics.com/a/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zbiotics.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zbiotics.com/pages/privacy-policy
- group: agent
  href: https://artifacts.apis.io/zbiotics/mcp/zbiotics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zbiotics-mcp.yml
- group: build
  href: https://artifacts.apis.io/zbiotics/mcp/zbiotics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zbiotics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zbiotics/llms/zbiotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zbiotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/zbiotics/well-known/zbiotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zbiotics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zbiotics/authentication/zbiotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zbiotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zbiotics/scopes/zbiotics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zbiotics-scopes.yml
- group: design
  href: https://artifacts.apis.io/zbiotics/conformance/zbiotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zbiotics-conformance.yml
- group: design
  href: https://artifacts.apis.io/zbiotics/conventions/zbiotics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zbiotics-conventions.yml
- group: design
  href: https://artifacts.apis.io/zbiotics/errors/zbiotics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zbiotics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zbiotics/lifecycle/zbiotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zbiotics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zbiotics/data-model/zbiotics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zbiotics-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/zbiotics/plans/zbiotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zbiotics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zbiotics/rate-limits/zbiotics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zbiotics-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/zbiotics/security/zbiotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zbiotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zbiotics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/zbiotics/terms/zbiotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zbiotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zbiotics/privacy/zbiotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zbiotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zbiotics/eligibility/zbiotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zbiotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zbiotics/ai-preferences/zbiotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zbiotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zbiotics/data-license/zbiotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zbiotics-data-license.yml
created: '2026-09-05'
description: 'ZBiotics is a San Francisco biotechnology company that makes the world''s first genetically engineered probiotics, sold direct to consumers - Pre-Alcohol, a drink containing the patented B. subtilis ZB183 strain engineered to break down acetaldehyde after drinking, and Sugar-to-Fiber, which converts dietary sugar into fiber in the gut. It publishes no developer program, no OpenAPI and no SDKs, but its storefront is a fully instrumented agentic-commerce surface: an anonymous Model Context Protocol server at zbiotics.com/api/ucp/mcp implementing the Universal Commerce Protocol dev.ucp.shopping service with 13 catalog, cart, checkout and order tools; a /.well-known/ucp.json merchant manifest; OIDC and RFC 9728 discovery documents for customer accounts; and a first-party /llms.txt and /agents.md that tell agents how to transact.'
image: https://zbiotics.com/cdn/shop/files/zbiotics-logo.svg?v=1714027569
layout: provider
mcp_servers:
- description: ZBiotics exposes a live Model Context Protocol server on its own domain at /api/ucp/mcp. It implements the Universal Commerce Protocol (UCP) dev.ucp.shopping service and answers tools/list and initial
  name: ZBiotics Universal Commerce (UCP) MCP Server
  slug: zbiotics-universal-commerce-ucp-mcp-server
modified: '2026-09-05'
name: ZBiotics
nav: Providers
network: true
overview: 'ZBiotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Probiotics, Consumer Health, Direct to Consumer, and E-Commerce.


  ZBiotics'' developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
plans:
- name: ZBiotics Plans Pricing
  plan_count: 0
  slug: zbiotics-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: ZBiotics Rate Limits
  slug: zbiotics-rate-limits
scopes:
- name: ZBiotics Scopes
  scope_count: 4
  slug: zbiotics-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 30.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
security:
- kind: authentication
  name: ZBiotics Authentication
  slug: zbiotics-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ZBiotics Domain Security
  slug: zbiotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: zbiotics-agent-purchase
  slug: zbiotics-agent-purchase
  url: https://artifacts.apis.io/zbiotics/skills/zbiotics-agent-purchase.md
- name: zbiotics-catalog-browse
  slug: zbiotics-catalog-browse
  url: https://artifacts.apis.io/zbiotics/skills/zbiotics-catalog-browse.md
slug: zbiotics
tags:
- Biotechnology
- Probiotics
- Consumer Health
- Direct to Consumer
- E-Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- Company
website: https://zbiotics.com/
---
