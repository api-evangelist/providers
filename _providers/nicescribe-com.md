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
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (stateless Streamable HTTP, JSON over POST) that gives MCP clients such as Claude, ChatGPT, Claude Code, Codex, Muse and Grok access to a user's NiceScribe transcr
  name: NiceScribe MCP Server
  slug: nicescribe-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/nicescribe-com/rate-limits/nicescribe-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nicescribe-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nicescribe-com/plans/nicescribe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nicescribe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nicescribe-com/conventions/nicescribe-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nicescribe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nicescribe-com/conventions/nicescribe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nicescribe-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nicescribe-com/authentication/nicescribe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nicescribe-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nicescribe-com/scopes/nicescribe-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nicescribe-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/nicescribe-com/errors/nicescribe-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nicescribe-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nicescribe-com/conformance/nicescribe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nicescribe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nicescribe-com/llms/nicescribe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nicescribe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nicescribe-com/mcp/nicescribe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nicescribe-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nicescribe-com/well-known/nicescribe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nicescribe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nicescribe-com/hosts/nicescribe-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nicescribe-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/nicescribe-com/integrations/nicescribe-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nicescribe-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nicescribe-com/vendors/nicescribe-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nicescribe-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nicescribe-com/packages/nicescribe-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nicescribe-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nicescribe-com/packages/nicescribe-com-packages.yml
  title: ''
  type: Packages
  url: packages/nicescribe-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/nicescribe-com/security/nicescribe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicescribe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nicescribe.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nicescribe.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://nicescribe.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://nicescribe.com/docs/agent-setup
- group: operate
  title: ''
  type: Support
  url: https://nicescribe.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://nicescribe.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nicescribe.com/login?next=%2Fapp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nicescribe
- group: build
  title: ''
  type: Integrations
  url: https://nicescribe.com/integrations
- group: company
  title: ''
  type: About
  url: https://nicescribe.com/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nicescribe.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nicescribe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nicescribe.com/privacy
created: '2026-12-24'
description: NiceScribe is a browser-based AI audio and video transcription service supporting 99 spoken languages, with automatic speaker identification, a word-synced playback editor, AI summaries, revocable share links, and exports to DOCX, PDF, TXT, SRT, VTT and CSV. Files can be uploaded, imported from public links or recorded in the browser. For developers and AI agents it publishes a remote OAuth 2.1 MCP server at https://nicescribe.com/api/mcp, agent setup documentation, an llms.txt index, and integrations for ChatGPT, Claude, Obsidian and n8n. A free plan includes two hours of transcription per month.
image: https://nicescribe.com/og/en/home.png
layout: provider
mcp_servers:
- description: 'NiceScribe''s remote MCP server gives MCP clients access to the signed-in user''s audio and video transcript library. Four read-only tools list, search and read transcripts. Verified ChatGPT and Claude '
  name: NiceScribe MCP Server
  slug: nicescribe-mcp-server
modified: '2026-12-24'
name: NiceScribe
nav: Providers
network: true
overview: 'NiceScribe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcription, Speech-to-Text, Audio, and Video.


  NiceScribe''s developer surface includes authentication, documentation, getting-started guide, support, pricing, signup flow, and 24 more developer resources.'
plans:
- name: NiceScribe Plans Pricing
  plan_count: 4
  slug: nicescribe-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: NiceScribe Rate Limits
  slug: nicescribe-com-rate-limits
scopes:
- name: NiceScribe Scopes
  scope_count: 6
  slug: nicescribe-com-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NiceScribe Authentication
  slug: nicescribe-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NiceScribe Domain Security
  slug: nicescribe-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nicescribe-com
tags:
- Company
- Transcription
- Speech-to-Text
- Audio
- Video
- Subtitles
- Artificial Intelligence
- MCP
website: https://nicescribe.com
---
