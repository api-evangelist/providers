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
api_count: 1
apis:
- description: The Universal Commerce Protocol shopping service Athletic Brewing's Shopify storefront serves at https://athleticbrewing.com/api/ucp/mcp. An anonymous MCP (JSON-RPC 2.0) endpoint exposing thirteen too
  name: Athletic Brewing UCP Commerce (MCP)
  slug: athletic-brewing-ucp-commerce-mcp
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://athleticbrewing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://athleticbrewing.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://help.athleticbrewing.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://athleticbrewing.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://athleticbrewing.com/blogs/news.atom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://athleticbrewing.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://athleticbrewing.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://athleticbrewing.com/account/login
- group: agent
  href: https://artifacts.apis.io/athletic-brewing/mcp/athletic-brewing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athletic-brewing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/athletic-brewing/llms/athletic-brewing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athletic-brewing-llms.txt
- group: agent
  href: https://artifacts.apis.io/athletic-brewing/well-known/athletic-brewing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athletic-brewing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/athletic-brewing/authentication/athletic-brewing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athletic-brewing-authentication.yml
- group: other
  href: https://artifacts.apis.io/athletic-brewing/well-known/athletic-brewing-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/athletic-brewing-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/athletic-brewing/scopes/athletic-brewing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athletic-brewing-scopes.yml
- group: design
  href: https://artifacts.apis.io/athletic-brewing/conventions/athletic-brewing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athletic-brewing-conventions.yml
- group: design
  href: https://artifacts.apis.io/athletic-brewing/conventions/athletic-brewing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/athletic-brewing-conventions.yml
- group: operate
  href: https://artifacts.apis.io/athletic-brewing/rate-limits/athletic-brewing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/athletic-brewing-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/athletic-brewing/errors/athletic-brewing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athletic-brewing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athletic-brewing/conformance/athletic-brewing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athletic-brewing-conformance.yml
- group: design
  href: https://artifacts.apis.io/athletic-brewing/lifecycle/athletic-brewing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athletic-brewing-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/athletic-brewing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/athletic-brewing/security/athletic-brewing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athletic-brewing-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/athletic-brewing/terms/athletic-brewing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/athletic-brewing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/athletic-brewing/privacy/athletic-brewing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/athletic-brewing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/athletic-brewing/eligibility/athletic-brewing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/athletic-brewing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/athletic-brewing/ai-preferences/athletic-brewing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/athletic-brewing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/athletic-brewing/data-license/athletic-brewing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/athletic-brewing-data-license.yml
created: '2026-08-06'
description: 'Athletic Brewing Company is a Milford, Connecticut brewer of craft non-alcoholic beer, founded in 2017 by Bill Shufelt and John Walker, selling direct-to-consumer across the United States alongside national retail distribution. Athletic Brewing is not a software company and publishes no developer program, but its Shopify-hosted storefront at athleticbrewing.com exposes a real, anonymous, machine-readable agent commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live MCP endpoint at /api/ucp/mcp serving thirteen catalog, cart, checkout and order tools with full JSON Schema, an OpenID Connect discovery document for Shopify customer accounts, and a published /llms.txt and /agents.md that document the agent flow and its buyer-approval rules.'
image: https://athleticbrewing.com/cdn/shop/files/Athletic-Brewing-Company-Non-Alcoholic-Beer.png?v=1667574176
layout: provider
mcp_servers:
- description: 'Athletic Brewing''s Shopify storefront serves a live, anonymous Model Context Protocol endpoint implementing the Universal Commerce Protocol (UCP) dev.ucp.shopping service. Discovered from the store''s '
  name: Athletic Brewing UCP Commerce MCP Server
  slug: athletic-brewing-ucp-commerce-mcp-server
modified: '2026-08-06'
name: Athletic Brewing
nav: Providers
network: true
overview: 'Athletic Brewing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Alcoholic Beer, Beverages, Consumer Packaged Goods, and Direct to Consumer.


  Athletic Brewing''s developer surface includes documentation, support, engineering blog, authentication, and 23 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 0
  name: Athletic Brewing Rate Limits
  slug: athletic-brewing-rate-limits
scopes:
- name: Athletic Brewing Scopes
  scope_count: 4
  slug: athletic-brewing-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 26.1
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
screenshot: https://apis.io/screenshots/athletic-brewing/athletic-brewing-2026-08-07T161840.png
security:
- kind: authentication
  name: Athletic Brewing Authentication
  slug: athletic-brewing-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Athletic Brewing Domain Security
  slug: athletic-brewing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: athletic-brewing-catalog-discovery
  slug: athletic-brewing-catalog-discovery
  url: https://artifacts.apis.io/athletic-brewing/skills/athletic-brewing-catalog-discovery.md
- name: athletic-brewing-guided-checkout
  slug: athletic-brewing-guided-checkout
  url: https://artifacts.apis.io/athletic-brewing/skills/athletic-brewing-guided-checkout.md
slug: athletic-brewing
tags:
- Company
- Non-Alcoholic Beer
- Beverages
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://athleticbrewing.com/
---
