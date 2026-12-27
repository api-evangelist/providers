---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP server (Streamable HTTP) that lets Claude, ChatGPT and other MCP clients read a Namova workspace''s AI visibility results: the brands in the account, how often AI apps mention each'
  name: Namova MCP Server
  slug: namova-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/namova-ai/plans/namova-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namova-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/namova-ai/changelog/namova-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/namova-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/namova-ai/conventions/namova-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/namova-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://namova.ai/security
- group: auth
  href: https://artifacts.apis.io/namova-ai/authentication/namova-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namova-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namova-ai/scopes/namova-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/namova-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/namova-ai/lifecycle/namova-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/namova-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namova-ai/conformance/namova-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namova-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namova-ai/llms/namova-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namova-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/namova-ai/mcp/namova-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/namova-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/namova-ai/well-known/namova-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/namova-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/namova-ai/well-known/namova-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namova-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/namova-ai/hosts/namova-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/namova-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/namova-ai/integrations/namova-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/namova-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/namova-ai/vendors/namova-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/namova-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/namova-ai/security/namova-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/namova-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/namova-ai/security/namova-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namova-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namova.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://namova.ai/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoScaleAI
- group: commercial
  title: ''
  type: Pricing
  url: https://namova.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.namova.ai/signin?mode=signup
- group: start
  title: ''
  type: Login
  url: https://app.namova.ai/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namova.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namova.ai/terms
- group: company
  title: ''
  type: Partners
  url: https://namova.ai/partners/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://namova.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://namova.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://namova.ai/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://namova.ai/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://namova.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://namova.ai/mcp
  - status: 200
    url: https://namova.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Namova is an AI search visibility platform from Scale It Up Media Ltd (England and Wales) that asks AI assistants such as ChatGPT, Claude, Gemini, Perplexity and Grok, through their APIs with web search on, the questions a business's customers might ask, records which brands and sources each answer names, and drafts fixes for local businesses, online shops, B2B firms and agencies, with self-serve and done-for-you plans. It offers no separate REST API; its machine surface is a read-only remote MCP server at https://namova.ai/mcp, secured with OAuth 2.1 and PKCE, that lets Claude, ChatGPT and other MCP clients read an account's mentions, competitors, fixes, analytics and reports.
image: https://namova.ai/assets/og-image.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server (read only) that lets Claude, ChatGPT and other MCP clients read a Namova account''s AI visibility results: brand mentions per AI app, competitors named instead, fixes and th'
  name: Namova MCP connector
  slug: namova-mcp-connector
modified: '2026-12-24'
name: Namova
nav: Providers
network: true
overview: 'Namova is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, Generative Engine Optimization, Marketing, and MCP.


  Namova''s developer surface includes changelog, authentication, documentation, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Namova Plans Pricing
  plan_count: 7
  slug: namova-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Namova Rate Limits
  slug: namova-ai-rate-limits
scopes:
- name: Namova Scopes
  scope_count: 1
  slug: namova-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.54
      facet: regulatory
      mean: 15.1
      score: 58.7
      weight: 0.15
    base: 30.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Namova Authentication
  slug: namova-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Namova Domain Security
  slug: namova-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Namova Vulnerability Disclosure
  slug: namova-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: namova-ai
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- Marketing
- MCP
- Local Business
- SEO
website: https://namova.ai/
---
