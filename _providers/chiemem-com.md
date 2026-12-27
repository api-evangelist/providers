---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets AI apps such as Claude and Claude Code connect to a seller's Chiemem account to create and edit drafts (title, description, body, type, category, price, t
  name: Chiemem MCP Server
  slug: chiemem-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/chiemem-com/plans/chiemem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chiemem-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chiemem-com/changelog/chiemem-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chiemem-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/chiemem-com/conventions/chiemem-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chiemem-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chiemem-com/authentication/chiemem-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chiemem-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chiemem-com/scopes/chiemem-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chiemem-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/chiemem-com/lifecycle/chiemem-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chiemem-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chiemem-com/conformance/chiemem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chiemem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chiemem-com/mcp/chiemem-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chiemem-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chiemem-com/well-known/chiemem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chiemem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chiemem-com/hosts/chiemem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chiemem-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/chiemem-com/integrations/chiemem-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chiemem-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chiemem-com/vendors/chiemem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chiemem-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chiemem-com/security/chiemem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chiemem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chiemem.com/
- group: start
  title: ''
  type: Login
  url: https://chiemem.com/login/
- group: operate
  title: ''
  type: HelpCenter
  url: https://chiemem.com/faq/
- group: operate
  title: ''
  type: Support
  url: https://chiemem.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://chiemem.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chiemem.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chiemem.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/chiemem-com/terms/chiemem-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chiemem-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chiemem-com/privacy/chiemem-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chiemem-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chiemem-com/eligibility/chiemem-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chiemem-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chiemem-com/ai-preferences/chiemem-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chiemem-com-ai-preferences.yml
created: '2026-11-03'
description: 'Chiemem (chiemem.com) is a Japanese-language marketplace for buying and selling practical AI know-how: prompts, AI development templates and step-by-step guide-style teaching materials, organised into categories such as AI coding, automation and agents, work efficiency, image/video and audio/music. Buyers can read a free portion of each item and check purchaser reviews before purchasing; payments are handled through Stripe and Paidy. The service is operated by 株式会社静紅屋 (Shizukuya Co., Ltd.) of Miyazaki, Japan, per its 特定商取引法に基づく表記 page. It was surfaced through the MCP registry and advertises an MCP path at chiemem.com/mcp that answers 401 without credentials.'
image: https://chiemem.com/ogp-default.png
layout: provider
mcp_servers:
- description: 'Draft, publish and manage AI prompt/how-to listings on Chiemem (Japan): images, files, sales.'
  name: Chiemem MCP Server
  slug: com-chiemem-chiemem
modified: '2026-11-03'
name: Chiemem
nav: Providers
network: true
overview: 'Chiemem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Prompts, Artificial Intelligence, and Generative AI.


  Chiemem''s developer surface includes changelog, authentication, support, and 21 more developer resources.'
plans:
- name: Chiemem Plans Pricing
  plan_count: 2
  slug: chiemem-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Chiemem Rate Limits
  slug: chiemem-com-rate-limits
scopes:
- name: Chiemem Scopes
  scope_count: 1
  slug: chiemem-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 17.9
      score: 26.0
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 70.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chiemem-com/chiemem-com-2026-12-08T195928.png
security:
- kind: authentication
  name: Chiemem Authentication
  slug: chiemem-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chiemem Domain Security
  slug: chiemem-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chiemem-com
tags:
- Company
- Marketplace
- Prompts
- Artificial Intelligence
- Generative AI
- Digital Content
- Japan
- MCP
website: https://chiemem.com/
---
