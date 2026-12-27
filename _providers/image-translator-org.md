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
  band: agent-aware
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
    error_semantics: false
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf and other MCP clients translate photos the user has uploaded to Image Translator, lis
  name: Image Translator MCP Server
  slug: image-translator-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/image-translator-org/rate-limits/image-translator-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/image-translator-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/image-translator-org/plans/image-translator-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/image-translator-org-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/image-translator-org/authentication/image-translator-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/image-translator-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/image-translator-org/scopes/image-translator-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/image-translator-org-scopes.yml
- group: agent
  href: https://artifacts.apis.io/image-translator-org/llms/image-translator-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/image-translator-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/image-translator-org/mcp/image-translator-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/image-translator-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/image-translator-org/well-known/image-translator-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/image-translator-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/image-translator-org/hosts/image-translator-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/image-translator-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/image-translator-org/integrations/image-translator-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/image-translator-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/image-translator-org/vendors/image-translator-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/image-translator-org-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://image-translator.org
- group: docs
  title: ''
  type: Documentation
  url: https://image-translator.org/guides
- group: company
  title: ''
  type: Blog
  url: https://image-translator.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://image-translator.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://image-translator.org/support
- group: start
  title: ''
  type: SignUp
  url: https://image-translator.org/sign-up?callbackUrl=%2F%23translator
- group: start
  title: ''
  type: Login
  url: https://image-translator.org/sign-in?callbackUrl=%2F%23translator
- group: commercial
  title: ''
  type: TermsOfService
  url: https://image-translator.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://image-translator.org/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://image-translator.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://image-translator.org/terms-of-service
- group: other
  title: ''
  type: AITransparency
  url: https://image-translator.org/terms-of-service
- group: auth
  href: https://artifacts.apis.io/image-translator-org/security/image-translator-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/image-translator-org-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://image-translator.org/mcp
  - status: 200
    url: https://image-translator.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Image Translator (image-translator.org) is a browser-based photo translator for travellers: a user photographs or uploads a menu, sign or product label, picks Menu, Sign or Label mode and a target language, and Google''s Gemini 3 Flash vision model reads every line, returning the original text, pronunciation, translation and a note, with allergen flags on menus and labels. Usage is metered in credits through subscriptions and credit packs. Beyond the website it runs a remote MCP server (Streamable HTTP, OAuth 2.1 or API-key bearer) that lets AI assistants translate a user''s uploaded photos, ask about a line and read their trip notebook, and API keys also reach a documented batch endpoint.'
image: https://image-translator.org/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at image-translator.org over streamable HTTP requiring OAuth; 8 tools listed.
  name: Image Translator MCP server
  slug: org-image-translator-mcp
modified: '2026-12-24'
name: Image Translator
nav: Providers
network: true
overview: 'Image Translator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Translation, Image Translation, OCR, and Travel.


  Image Translator''s developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, and 17 more developer resources.'
plans:
- name: Image Translator Plans Pricing
  plan_count: 7
  slug: image-translator-org-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Image Translator Rate Limits
  slug: image-translator-org-rate-limits
scopes:
- name: Image Translator Scopes
  scope_count: 4
  slug: image-translator-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 27.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Image Translator Authentication
  slug: image-translator-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Image Translator Domain Security
  slug: image-translator-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: image-translator-org
tags:
- Company
- Translation
- Image Translation
- OCR
- Travel
- Artificial Intelligence
- MCP
website: https://image-translator.org
---
