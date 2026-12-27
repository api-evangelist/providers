---
access_model:
  confidence: medium
  gated: none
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Numi Tea's Universal Commerce Protocol shopping service, exposed over MCP at numitea.com/api/ucp/mcp. Thirteen tools cover catalog search and lookup, product detail, cart create/update/cancel, checkou
  name: Numi Tea UCP Shopping MCP
  slug: numi-tea-ucp-shopping-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://numitea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://numitea.com/agents.md
- group: agent
  href: https://artifacts.apis.io/numi-tea/llms/numi-tea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numi-tea-llms.txt
- group: agent
  href: https://artifacts.apis.io/numi-tea/mcp/numi-tea-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/numi-tea-mcp.yml
- group: agent
  href: https://artifacts.apis.io/numi-tea/well-known/numi-tea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numi-tea-well-known.yml
- group: auth
  href: https://artifacts.apis.io/numi-tea/authentication/numi-tea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numi-tea-authentication.yml
- group: auth
  href: https://artifacts.apis.io/numi-tea/scopes/numi-tea-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/numi-tea-scopes.yml
- group: design
  href: https://artifacts.apis.io/numi-tea/conformance/numi-tea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numi-tea-conformance.yml
- group: design
  href: https://artifacts.apis.io/numi-tea/errors/numi-tea-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numi-tea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numi-tea/conventions/numi-tea-conventions.yml
  title: ''
  type: Conventions
  url: conventions/numi-tea-conventions.yml
- group: design
  href: https://artifacts.apis.io/numi-tea/lifecycle/numi-tea-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/numi-tea-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/numi-tea/rate-limits/numi-tea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/numi-tea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/numi-tea/plans/numi-tea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numi-tea-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/numi-tea/security/numi-tea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numi-tea-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://numitea.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://numitea.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://numitea.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numitea.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numitea.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://numitea.com/account/login
- group: agent
  href: https://artifacts.apis.io/numi-tea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/numi-tea/skills/numi-tea-shop-and-checkout.md
  title: ''
  type: AgentSkill
  url: skills/numi-tea-shop-and-checkout.md
- group: agent
  href: https://artifacts.apis.io/numi-tea/skills/numi-tea-catalog-research.md
  title: ''
  type: AgentSkill
  url: skills/numi-tea-catalog-research.md
- group: commercial
  href: https://artifacts.apis.io/numi-tea/terms/numi-tea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/numi-tea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/numi-tea/privacy/numi-tea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numi-tea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numi-tea/eligibility/numi-tea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/numi-tea-eligibility.yml
created: '2026-08-26'
description: 'Numi Tea (Numi Organic Tea) is an Oakland, California social enterprise founded in 1999 by siblings Ahmed Rahim and Reem Hassani, selling premium organic and Fair Trade certified teas and herbal teasans built from real fruits, flowers, herbs and spices. It is a consumer packaged-goods company with no developer program, no API keys and no developer portal -- but its Shopify storefront at numitea.com serves a genuine, live agent-commerce surface: a Universal Commerce Protocol (UCP) MCP server at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools with full JSON Schema, a UCP discovery document pinned to protocol version 2026-04-08, RFC 8414/9728 OAuth metadata, OpenID Connect discovery on its own account host, and a substantive hand-written llms.txt and agents.md instructing AI shopping agents. Payment completion is explicitly fenced behind contemporaneous human approval.'
image: https://numitea.com/cdn/shop/files/group1200x628.jpg?v=1714413933
layout: provider
mcp_servers:
- description: Remote MCP server at numitea.com requiring OAuth; 13 tools listed.
  name: Numi Tea MCP Server
  slug: numi-tea-mcp-yml
modified: '2026-08-26'
name: Numi Tea
nav: Providers
network: true
overview: 'Numi Tea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tea, Beverages, Consumer Packaged Goods, Retail, and E-Commerce.


  Numi Tea''s developer surface includes documentation, authentication, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Numi Tea Plans Pricing
  plan_count: 0
  slug: numi-tea-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Numi Tea Rate Limits
  slug: numi-tea-rate-limits
scopes:
- name: Numi Tea Scopes
  scope_count: 4
  slug: numi-tea-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.5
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
screenshot: https://apis.io/screenshots/numi-tea/numi-tea-2026-09-02T150814.png
security:
- kind: authentication
  name: Numi Tea Authentication
  slug: numi-tea-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Numi Tea Domain Security
  slug: numi-tea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: numi-tea-catalog-research
  slug: numi-tea-catalog-research
  url: https://artifacts.apis.io/numi-tea/skills/numi-tea-catalog-research.md
- name: numi-tea-shop-and-checkout
  slug: numi-tea-shop-and-checkout
  url: https://artifacts.apis.io/numi-tea/skills/numi-tea-shop-and-checkout.md
slug: numi-tea
tags:
- Tea
- Beverages
- Consumer Packaged Goods
- Retail
- E-Commerce
- Organic
- Fair Trade
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://numitea.com/
---
