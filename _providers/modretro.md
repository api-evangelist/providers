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
- description: ModRetro's agent-facing commerce API. A remote Model Context Protocol server implementing the Universal Commerce Protocol shopping service (versions 2026-04-08 and 2026-01-23), exposing 13 tools acros
  name: ModRetro Agent Commerce API (UCP over MCP)
  slug: modretro-agent-commerce-api-ucp-over-mcp
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/modretro/security/modretro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modretro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modretro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://modretro.com/agents.md
- group: agent
  href: https://artifacts.apis.io/modretro/llms/modretro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modretro-llms.txt
- group: agent
  href: https://artifacts.apis.io/modretro/mcp/modretro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modretro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modretro/well-known/modretro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modretro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modretro/authentication/modretro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modretro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modretro/scopes/modretro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/modretro-scopes.yml
- group: design
  href: https://artifacts.apis.io/modretro/conventions/modretro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modretro-conventions.yml
- group: design
  href: https://artifacts.apis.io/modretro/conventions/modretro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modretro-conventions.yml
- group: operate
  href: https://artifacts.apis.io/modretro/rate-limits/modretro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modretro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/modretro/errors/modretro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modretro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modretro/conformance/modretro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modretro-conformance.yml
- group: design
  href: https://artifacts.apis.io/modretro/data-model/modretro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modretro-data-model.yml
- group: design
  href: https://artifacts.apis.io/modretro/lifecycle/modretro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modretro-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/modretro/changelog/modretro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modretro-changelog.yml
- group: build
  href: https://artifacts.apis.io/modretro/packages/modretro-packages.yml
  title: ''
  type: Packages
  url: packages/modretro-packages.yml
- group: commercial
  href: https://artifacts.apis.io/modretro/plans/modretro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modretro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/modretro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ModRetro
- group: operate
  title: ''
  type: Support
  url: https://support.modretro.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.modretro.com/
- group: operate
  title: ''
  type: Community
  url: https://forums.modretro.com/
- group: company
  title: ''
  type: Blog
  url: https://modretro.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://modretro.com/blogs/blog.atom
- group: commercial
  title: ''
  type: Pricing
  url: https://modretro.com/collections/all
- group: start
  title: ''
  type: SignUp
  url: https://modretro.com/customer_authentication/redirect?locale=en&region_country=US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modretro.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modretro.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/modretro/terms/modretro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modretro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modretro/privacy/modretro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modretro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modretro/eligibility/modretro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modretro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modretro/ai-preferences/modretro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modretro-ai-preferences.yml
created: '2026-08-26'
description: 'ModRetro Inc. designs and sells modern recreations of classic game consoles — the Chromatic, an FPGA-based Game Boy-compatible handheld, and the M64, a Nintendo 64-style console — along with physical cartridges, controllers and accessories. It is a consumer hardware company, not a software vendor, and it publishes no developer portal, no OpenAPI and no SDKs. It does, however, run a live agent-facing commerce API: its Shopify storefront at modretro.com serves a Universal Commerce Protocol (UCP 2026-04-08) merchant profile at /.well-known/ucp and a remote Model Context Protocol server at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools, advertised from its own robots.txt, /agents.md and /llms.txt, with idempotency required on checkout completion and an explicit human-approval rule on payment. Separately, ModRetro publishes the Chromatic''s FPGA and MCU design files on GitHub under GPL-3.0 with a dated firmware changelog.'
image: https://modretro.com/cdn/shop/files/MR_SocialShare_ModRetro.png?v=1780328409&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at modretro.com over HTTP requiring OAuth; 13 tools listed.
  name: ModRetro MCP Server
  slug: universal-commerce
modified: '2026-08-26'
name: ModRetro
nav: Providers
network: true
overview: 'ModRetro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Gaming, Retro Gaming, and Hardware.


  ModRetro''s developer surface includes documentation, authentication, changelog, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: ModRetro Plans Pricing
  plan_count: 0
  slug: modretro-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: ModRetro Rate Limits
  slug: modretro-rate-limits
scopes:
- name: ModRetro Scopes
  scope_count: 4
  slug: modretro-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 32.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modretro/modretro-2026-09-02T150613.png
security:
- kind: authentication
  name: ModRetro Authentication
  slug: modretro-authentication
  summary_line: openIdConnect/oauth2/http · 3 schemes
- kind: domain-security
  name: ModRetro Domain Security
  slug: modretro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Buy a ModRetro console on a buyer's behalf
  slug: modretro-buy-a-console
  url: https://artifacts.apis.io/modretro/skills/modretro-buy-a-console.md
- name: Look up ModRetro products, prices and availability
  slug: modretro-catalog-lookup
  url: https://artifacts.apis.io/modretro/skills/modretro-catalog-lookup.md
- name: Check a ModRetro order and explain what can still be changed
  slug: modretro-order-status
  url: https://artifacts.apis.io/modretro/skills/modretro-order-status.md
slug: modretro
tags:
- Company
- Consumer Electronics
- Gaming
- Retro Gaming
- Hardware
- E-Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Open Source Hardware
website: https://modretro.com/
---
