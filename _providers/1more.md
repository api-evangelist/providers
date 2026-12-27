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
    agentic_access: derived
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: 1MORE Agentic Access
  operation_count: 13
  slug: 1more-agentic-access
  summary_line: 13 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The agent-facing commerce interface 1MORE serves from its own US storefront host. A Universal Commerce Protocol merchant profile at /.well-known/ucp declares the supported UCP versions, services and p
  name: 1MORE Storefront Agent Commerce (UCP/MCP)
  slug: 1more-storefront-agent-commerce
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/1more/security/1more-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1more-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usa.1more.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usa.1more.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://usa.1more.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://usa.1more.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://usa.1more.com/account/register
- group: start
  title: ''
  type: Login
  url: https://usa.1more.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usa.1more.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usa.1more.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/1more/mcp/1more-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1more-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1more/llms/1more-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1more-llms.txt
- group: agent
  href: https://artifacts.apis.io/1more/well-known/1more-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1more-well-known.yml
- group: auth
  href: https://artifacts.apis.io/1more/authentication/1more-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1more-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1more/scopes/1more-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1more-scopes.yml
- group: design
  href: https://artifacts.apis.io/1more/conformance/1more-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1more-conformance.yml
- group: design
  href: https://artifacts.apis.io/1more/conventions/1more-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1more-conventions.yml
- group: design
  href: https://artifacts.apis.io/1more/conventions/1more-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1more-conventions.yml
- group: design
  href: https://artifacts.apis.io/1more/errors/1more-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1more-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1more/lifecycle/1more-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1more-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1more/data-model/1more-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1more-data-model.yml
- group: agent
  href: https://artifacts.apis.io/1more/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/1more/agentic-access/1more-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1more-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/1more/rate-limits/1more-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1more-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1more/plans/1more-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1more-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/1more/terms/1more-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1more-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1more/privacy/1more-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1more-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1more/eligibility/1more-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1more-eligibility.yml
created: '2026-09-05'
description: 1MORE (万魔声学 / 1MORE Acoustics Technology Co., Ltd., founded 2013, with operations in China, the United States and the United Kingdom) is a consumer audio brand that designs and sells wired and wireless earbuds, on-ear and over-ear headphones, open-ear sport earbuds and companion mobile apps. 1MORE publishes no developer program or public product API. Its machine-readable surface is its own direct-to-consumer storefront at usa.1more.com, which serves an agent-facing llms.txt/agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an anonymous remote MCP endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools, OAuth 2.0 / OpenID Connect discovery documents for Shopify customer accounts, and read-only JSON product endpoints. That surface is Shopify's UCP implementation running under 1MORE's own domain and merchant identity.
image: https://usa.1more.com/cdn/shop/files/logo_7d70adc1-01a8-4223-aca7-d56748c230de.png?height=628&pad_color=ffffff&v=1698057387&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at usa.1more.com over HTTP; 13 tools listed.
  name: 1MORE MCP Server
  slug: 1more-ucp-shopping
modified: '2026-09-05'
name: 1MORE
nav: Providers
network: true
overview: '1MORE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Audio, Headphones, and Retail.


  1MORE''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
plans:
- name: 1MORE Plans Pricing
  plan_count: 0
  slug: 1more-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: 1MORE Rate Limits
  slug: 1more-rate-limits
scopes:
- name: 1MORE Scopes
  scope_count: 4
  slug: 1more-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 23.6
  provenance:
    agentic_access: derived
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
screenshot: https://apis.io/screenshots/1more/1more-2026-10-11T092021.png
security:
- kind: authentication
  name: 1MORE Authentication
  slug: 1more-authentication
  summary_line: none/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: 1MORE Domain Security
  slug: 1more-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Browse the 1MORE catalog
  slug: 1more-browse-catalog
  url: https://artifacts.apis.io/1more/skills/1more-browse-catalog.md
- name: Build a 1MORE cart and take it to checkout
  slug: 1more-cart-and-checkout
  url: https://artifacts.apis.io/1more/skills/1more-cart-and-checkout.md
slug: 1more
tags:
- Company
- Consumer Electronics
- Audio
- Headphones
- Retail
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://usa.1more.com/
---
