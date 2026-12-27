---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The ecforce platform REST API. Version 2 splits into v2/admin (administrator-scoped, mirroring the ecforce management screens) and v2/customer (shopper-scoped, mirroring My Page). Responses are JSON:A
  name: ecforce API v2
  slug: ecforce-api-v2
- description: The internal HTTP API behind ecforce AI, called from the first-party @super_studio/ecforce-ai-agent-server npm SDK. It issues chat session tokens, resolves users, records terms acceptance, returns per
  name: ecforce AI Agent API
  slug: ecforce-ai-agent-api
- description: 'A remote, OAuth-protected Model Context Protocol server launched 2026-08-04 that lets external AI tools (Claude Code, Cursor, the ChatGPT app/Codex) read ecforce order and product data, query ecforce '
  name: ecforce AI MCP
  slug: ecforce-ai-mcp
artifact_total: 12
asyncapis:
- description: ''
  name: Super Studio Ecforce Webhooks
  slug: super-studio-ecforce-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.super-studio.jp/
- group: company
  title: ''
  type: ProductWebsite
  url: https://ec-force.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ec-force.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.ec-force.com/apidoc/v2/admin/index.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.ec-force.com/hc/ja
- group: operate
  title: ''
  type: Support
  url: https://ec-force.com/support
- group: company
  title: ''
  type: Blog
  url: https://ec-force.com/blog/
- group: company
  title: ''
  type: TechnicalBlog
  url: https://zenn.dev/p/superstudio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/super-studio
- group: commercial
  title: ''
  type: Pricing
  url: https://ec-force.com/product_plan
- group: start
  title: ''
  type: SignUp
  url: https://ec-force.com/contact/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ec-force.com/info/customer_term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.super-studio.jp/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://ec-force.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://ec-force.com/startguide
- group: build
  href: https://artifacts.apis.io/super-studio/packages/super-studio-packages.yml
  title: ''
  type: Packages
  url: packages/super-studio-packages.yml
- group: build
  href: https://artifacts.apis.io/super-studio/packages/super-studio-packages.yml
  title: ''
  type: SDKs
  url: packages/super-studio-packages.yml
- group: agent
  href: https://artifacts.apis.io/super-studio/well-known/super-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/super-studio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/super-studio/mcp/super-studio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/super-studio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/super-studio/llms/super-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-studio-llms.txt
- group: design
  href: https://artifacts.apis.io/super-studio/conformance/super-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super-studio-conformance.yml
- group: design
  href: https://artifacts.apis.io/super-studio/errors/super-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/super-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/super-studio/lifecycle/super-studio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/super-studio-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/super-studio/scopes/super-studio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/super-studio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/super-studio/authentication/super-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super-studio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/super-studio/security/super-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-studio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/super-studio/security/super-studio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/super-studio-trust-center.yml
- group: design
  href: https://artifacts.apis.io/super-studio/conventions/super-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super-studio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/super-studio/changelog/super-studio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/super-studio-changelog.yml
- group: design
  href: https://artifacts.apis.io/super-studio/components/super-studio-components.yml
  title: ''
  type: Components
  url: components/super-studio-components.yml
- group: design
  href: https://artifacts.apis.io/super-studio/asyncapi/super-studio-ecforce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/super-studio-ecforce-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/super-studio/plans/super-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/super-studio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/super-studio/rate-limits/super-studio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/super-studio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/super-studio/terms/super-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/super-studio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/super-studio/privacy/super-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/super-studio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/super-studio/compliance/super-studio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/super-studio-compliance.yml
- group: other
  href: https://artifacts.apis.io/super-studio/eligibility/super-studio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/super-studio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/super-studio/ai-preferences/super-studio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/super-studio-ai-preferences.yml
created: '2026-08-29'
description: 'SUPER STUDIO (株式会社SUPER STUDIO) is a Tokyo-based commerce software company founded in 2014 that builds "ecforce", an AI commerce platform used by Japanese D2C and subscription brands for storefronts, order management, subscriptions, CRM, marketing automation and BI. The platform is multi-tenant and API-integrable: ecforce exposes a versioned REST admin/customer API (v2, JSON:API shaped, token authenticated) on each merchant''s own shop host, a webhook surface signalled with an x-ecf-event header, and — since August 2026 — an OAuth-protected remote MCP server under agent.ec-force.com that lets external AI tools such as Claude Code, Cursor and the ChatGPT app read ecforce order and product data and drive ecforce bi, ma and AIdp. SUPER STUDIO also publishes first-party npm packages for the ecforce AI Agent (server SDK and React chat UI) and the "albers" design system. The API reference itself sits behind HTTP Basic auth at apidoc.ec-force.com and API integration is a paid contract
  option.'
finops:
- has_sources: true
  method: derived
  name: SUPER STUDIO Finops
  primary_unit: subscription
  service_category: ''
  slug: super-studio-finops
  template: false
image: https://www.super-studio.jp/superstudio_ogp.png?version=2
layout: provider
mcp_servers:
- description: ''
  name: ecforce AI MCP
  slug: ecforce-ai-mcp
modified: '2026-08-29'
name: SUPER STUDIO
nav: Providers
network: true
overview: 'SUPER STUDIO is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Commerce, Subscription Commerce, and Order Management.


  The SUPER STUDIO catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SUPER STUDIO''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, getting-started guide, and 31 more developer resources.'
plans:
- name: SUPER STUDIO Plans Pricing
  plan_count: 4
  slug: super-studio-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: SUPER STUDIO Rate Limits
  slug: super-studio-rate-limits
scopes:
- name: SUPER STUDIO Scopes
  scope_count: 1
  slug: super-studio-scopes
  summary_line: 1 scope · authorization_code
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 50.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.08
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 50.0
    discoverability: 76.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 53.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/super-studio/super-studio-2026-09-02T161208.png
security:
- kind: authentication
  name: SUPER STUDIO Authentication
  slug: super-studio-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SUPER STUDIO Domain Security
  slug: super-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SUPER STUDIO Trust Center
  slug: super-studio-trust-center
  summary_line: ISO/IEC 27001 (ISMS), PrivacyMark (JIS Q 15001), PCI DSS, SOC 1 Type 1, SOC 2 Type 1
slug: super-studio
tags:
- Company
- E-Commerce
- Commerce
- Subscription Commerce
- Order Management
- Marketing Automation
- Business Intelligence
- Software-as-a-Service
- Artificial Intelligence
- Agents
- MCP
- Japan
website: https://www.super-studio.jp/
---
