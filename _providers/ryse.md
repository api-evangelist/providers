---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
api_count: 3
apis:
- description: RYSE's Universal Commerce Protocol (UCP) shopping service, exposed over MCP at https://www.helloryse.com/api/ucp/mcp. Anonymous tools/list returns 13 tools with full JSON Schema input contracts coveri
  name: RYSE UCP Commerce MCP
  slug: ryse-ucp-commerce-mcp
- description: 'Shopify Storefront MCP served at https://www.helloryse.com/api/mcp. Anonymous tools/list returns 5 tools — search_catalog, get_cart, update_cart, get_product_details and search_shop_policies_and_faqs '
  name: RYSE Storefront MCP
  slug: ryse-storefront-mcp
- description: Customer-account MCP served at https://account.helloryse.com/customer/api/mcp. Anonymous tools/list returns 4 tools — get_most_recent_order_status, get_order_status, get_store_credit_balances and requ
  name: RYSE Customer Account MCP
  slug: ryse-customer-account-mcp
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.helloryse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.helloryse.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://support.helloryse.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.helloryse.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helloryse.com/collections/all
- group: start
  title: ''
  type: SignUp
  url: https://www.helloryse.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloryse.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloryse.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ryse/llms/ryse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ryse-llms.txt
- group: agent
  href: https://artifacts.apis.io/ryse/well-known/ryse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ryse-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ryse/mcp/ryse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ryse-mcp.yml
- group: build
  href: https://artifacts.apis.io/ryse/mcp/ryse-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ryse-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/ryse/authentication/ryse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ryse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ryse/scopes/ryse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ryse-scopes.yml
- group: design
  href: https://artifacts.apis.io/ryse/conventions/ryse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ryse-conventions.yml
- group: design
  href: https://artifacts.apis.io/ryse/conventions/ryse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ryse-conventions.yml
- group: design
  href: https://artifacts.apis.io/ryse/conformance/ryse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ryse-conformance.yml
- group: design
  href: https://artifacts.apis.io/ryse/errors/ryse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ryse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ryse/lifecycle/ryse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ryse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ryse/lifecycle/ryse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ryse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ryse/rate-limits/ryse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ryse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ryse/plans/ryse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ryse-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ryse/security/ryse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryse-domain-security.yml
- group: build
  href: https://artifacts.apis.io/ryse/packages/ryse-packages.yml
  title: ''
  type: Packages
  url: packages/ryse-packages.yml
- group: design
  href: https://artifacts.apis.io/ryse/data-model/ryse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ryse-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ryse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ryse/terms/ryse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ryse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ryse/privacy/ryse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ryse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ryse/eligibility/ryse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ryse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ryse/ai-preferences/ryse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ryse-ai-preferences.yml
created: '2026-08-26'
description: 'RYSE (legal name RYSE USA Inc.) is a consumer IoT and smart-home hardware company that retrofits existing window coverings with motorization. Its product line — SmartShade, SmartShade + BatteryPack, SmartCurtain, SmartBridge and SmartButton — motorizes shades, blinds and curtains a household already owns, and pairs them to Amazon Alexa, Google Home and Apple HomeKit through the SmartBridge add-on, plus a first-party Homey Pro app. RYSE publishes no traditional developer program: there is no developer portal, no OpenAPI, no GitHub organization and no device or cloud API for the shade hardware itself. What RYSE does publish, on its own helloryse.com hosts, is a substantial agent-commerce surface: an llms.txt and agents.md, a Universal Commerce Protocol (UCP) discovery document at /.well-known/ucp, and three live, anonymously-introspectable MCP servers covering catalog search, cart, checkout and customer order status.'
image: https://cdn.shopify.com/s/files/1/0514/7980/6112/t/6/assets/RYSE_Logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.helloryse.com.
  name: RYSE MCP Server
  slug: ryse-mcp-yml
modified: '2026-08-26'
name: RYSE
nav: Providers
network: true
overview: 'RYSE is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Home, IoT, Consumer Electronics, Home Automation, and Window Coverings.


  RYSE''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: RYSE Plans Pricing
  plan_count: 0
  slug: ryse-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: RYSE Rate Limits
  slug: ryse-rate-limits
scopes:
- name: RYSE Scopes
  scope_count: 4
  slug: ryse-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 26.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 7.1
  previous_composite: 28.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/ryse/ryse-2026-09-02T154237.png
security:
- kind: authentication
  name: RYSE Authentication
  slug: ryse-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: RYSE Domain Security
  slug: ryse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ryse-buy-a-smartshade
  slug: ryse-buy-a-smartshade
  url: https://artifacts.apis.io/ryse/skills/ryse-buy-a-smartshade.md
- name: ryse-discover-the-agent-surface
  slug: ryse-discover-the-agent-surface
  url: https://artifacts.apis.io/ryse/skills/ryse-discover-the-agent-surface.md
- name: ryse-track-and-return-an-order
  slug: ryse-track-and-return-an-order
  url: https://artifacts.apis.io/ryse/skills/ryse-track-and-return-an-order.md
slug: ryse
tags:
- Smart Home
- IoT
- Consumer Electronics
- Home Automation
- Window Coverings
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- E-Commerce
- Shopify
website: https://www.helloryse.com/
---
