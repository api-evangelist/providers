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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf and other assistants translate pages uploaded to a TranslateManga.ai account: list models and credit pri'
  name: TranslateManga.ai MCP Server
  slug: translatemanga-ai-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/translatemanga-ai/rate-limits/translatemanga-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/translatemanga-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/translatemanga-ai/plans/translatemanga-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/translatemanga-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/translatemanga-ai/conventions/translatemanga-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/translatemanga-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/translatemanga-ai/authentication/translatemanga-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/translatemanga-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/translatemanga-ai/scopes/translatemanga-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/translatemanga-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/translatemanga-ai/errors/translatemanga-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/translatemanga-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/translatemanga-ai/llms/translatemanga-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/translatemanga-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/translatemanga-ai/well-known/translatemanga-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/translatemanga-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/translatemanga-ai/hosts/translatemanga-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/translatemanga-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/translatemanga-ai/vendors/translatemanga-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/translatemanga-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/translatemanga-ai/security/translatemanga-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/translatemanga-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://translatemanga.ai
- group: docs
  title: ''
  type: Documentation
  url: https://translatemanga.ai/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://translatemanga.ai/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://translatemanga.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://translatemanga.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://translatemanga.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://translatemanga.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://translatemanga.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://translatemanga.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://translatemanga.ai/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://translatemanga.ai/mcp
  - status: 200
    url: https://translatemanga.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'TranslateManga.ai is an AI manga, webtoon and comic translator: users upload pages and get them back re-lettered in 24 languages, with the original and translated script of every speech bubble, plus a text-extraction (manga OCR) mode. It is credit-based, with individual and team subscriptions and one-time credit packs. Programmatic access is a remote MCP server (Streamable HTTP) at https://translatemanga.ai/mcp, signed in with OAuth 2.1 or, on the Omnibus and team plans, an API key bearer token.'
image: https://translatemanga.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at translatemanga.ai over streamable HTTP requiring OAuth; 5 tools listed.
  name: TranslateManga.ai MCP Server
  slug: ai-translatemanga-mcp
modified: '2026-12-24'
name: TranslateManga.ai
nav: Providers
network: true
overview: 'TranslateManga.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manga, Translation, Comics, and OCR.


  TranslateManga.ai''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: TranslateManga.ai Plans Pricing
  plan_count: 9
  slug: translatemanga-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: TranslateManga.ai Rate Limits
  slug: translatemanga-ai-rate-limits
scopes:
- name: TranslateManga.ai Scopes
  scope_count: 4
  slug: translatemanga-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TranslateManga.ai Authentication
  slug: translatemanga-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TranslateManga.ai Domain Security
  slug: translatemanga-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: translatemanga-ai
tags:
- Company
- Manga
- Translation
- Comics
- OCR
- Artificial Intelligence
- MCP
- Localization
website: https://translatemanga.ai
---
