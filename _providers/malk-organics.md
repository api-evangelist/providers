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
    error_semantics: false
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
  score: 25.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MALK Organics's agent-facing commerce API, implemented via the Shopify Universal Commerce Protocol (UCP) over MCP and served from MALK's own host. Agents can search and look up the MALK product catalo
  name: MALK Organics Storefront Commerce (UCP / MCP)
  slug: malk-organics-storefront-commerce-ucp-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://malkorganics.com/
- group: agent
  href: https://artifacts.apis.io/malk-organics/mcp/malk-organics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/malk-organics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/malk-organics/llms/malk-organics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malk-organics-llms.txt
- group: agent
  href: https://artifacts.apis.io/malk-organics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/malk-organics/well-known/malk-organics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/malk-organics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/malk-organics/authentication/malk-organics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/malk-organics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/malk-organics/scopes/malk-organics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/malk-organics-scopes.yml
- group: design
  href: https://artifacts.apis.io/malk-organics/conformance/malk-organics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/malk-organics-conformance.yml
- group: design
  href: https://artifacts.apis.io/malk-organics/conventions/malk-organics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/malk-organics-conventions.yml
- group: design
  href: https://artifacts.apis.io/malk-organics/conventions/malk-organics-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/malk-organics-conventions.yml
- group: operate
  href: https://artifacts.apis.io/malk-organics/rate-limits/malk-organics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/malk-organics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/malk-organics/plans/malk-organics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/malk-organics-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/malk-organics/security/malk-organics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malk-organics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/malk-organics/lifecycle/malk-organics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/malk-organics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/malk-organics/data-model/malk-organics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/malk-organics-data-model.yml
- group: docs
  title: ''
  type: Documentation
  url: https://malkorganics.com/agents.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://malkorganics.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://malkorganics.com/pages/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://malkorganics.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://malkorganics.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://malkorganics.com/account/login
- group: commercial
  href: https://artifacts.apis.io/malk-organics/terms/malk-organics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/malk-organics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/malk-organics/privacy/malk-organics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/malk-organics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/malk-organics/eligibility/malk-organics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/malk-organics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/malk-organics/ai-preferences/malk-organics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/malk-organics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/malk-organics/data-license/malk-organics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/malk-organics-data-license.yml
created: '2026-08-25'
description: 'MALK Organics is an Austin, Texas plant-based beverage company founded in 2015, making clean-label organic almond, oat, cashew, coconut and soy milks plus non-dairy creamers with six ingredients or less and no gums, oils or fillers, sold nationwide through Whole Foods, Target, Kroger, Publix, Albertsons, Costco, H-E-B, Sprouts, Wegmans, Erewhon and Amazon. MALK publishes no traditional developer program, but its Shopify-powered direct-to-consumer storefront at malkorganics.com exposes a real, live agent-commerce surface: a Universal Commerce Protocol (UCP) MCP server answering an anonymous tools/list with 13 catalog, cart, checkout and order tools; OpenID Connect / OAuth 2.0 Customer Accounts authentication; a /.well-known/ucp merchant profile; a hand-maintained /llms.txt AI content index authored by MALK marketing; and an /agents.md agent-instructions document. This profile captures that agent-native commerce surface.'
image: https://malkorganics.com/cdn/shop/files/malk_logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at malkorganics.com over HTTP; 13 tools listed.
  name: MALK Organics MCP Server
  slug: malk-organics
modified: '2026-08-25'
name: MALK Organics
nav: Providers
network: true
overview: 'MALK Organics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Food and Beverage.


  MALK Organics'' developer surface includes authentication, documentation, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: MALK Organics Plans Pricing
  plan_count: 0
  slug: malk-organics-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: MALK Organics Rate Limits
  slug: malk-organics-rate-limits
scopes:
- name: MALK Organics Scopes
  scope_count: 4
  slug: malk-organics-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 29.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: unknown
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
screenshot: https://apis.io/screenshots/malk-organics/malk-organics-2026-09-02T150422.png
security:
- kind: authentication
  name: MALK Organics Authentication
  slug: malk-organics-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: MALK Organics Domain Security
  slug: malk-organics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: malk-organics-buyer-approved-checkout
  slug: malk-organics-buyer-approved-checkout
  url: https://artifacts.apis.io/malk-organics/skills/malk-organics-buyer-approved-checkout.md
- name: malk-organics-catalog-discovery
  slug: malk-organics-catalog-discovery
  url: https://artifacts.apis.io/malk-organics/skills/malk-organics-catalog-discovery.md
slug: malk-organics
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Food and Beverage
- Consumer Packaged Goods
- Plant-Based
- Organic
- Direct to Consumer
- Agentic Commerce
- MCP
- Shopify
website: https://malkorganics.com/
---
