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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) for Lyrical Labs Studio. After an OAuth sign-in to a Lyrical Labs account (scope music:studio), an AI client can write lyrics, design arrangement
  name: Lyrical Labs Studio MCP Server
  slug: lyrical-labs-studio-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/lyricallabs-io/mcp/lyricallabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lyricallabs-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/lyricallabs-io/plans/lyricallabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyricallabs-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lyricallabs-io/authentication/lyricallabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lyricallabs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lyricallabs-io/scopes/lyricallabs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lyricallabs-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lyricallabs-io/llms/lyricallabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyricallabs-io-llms.txt
- group: other
  href: https://artifacts.apis.io/lyricallabs-io/hosts/lyricallabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyricallabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lyricallabs-io/integrations/lyricallabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lyricallabs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lyricallabs-io/vendors/lyricallabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyricallabs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyricallabs-io/security/lyricallabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyricallabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyricallabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lyricallabs.io/connect/music
- group: commercial
  title: ''
  type: Pricing
  url: https://lyricallabs.io/prices
- group: start
  title: ''
  type: Login
  url: https://lyricallabs.io/signin
- group: start
  title: ''
  type: SignUp
  url: https://lyricallabs.io/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyricallabs.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyricallabs.io/terms
- group: operate
  title: ''
  type: Support
  url: https://lyricallabs.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lyricallabs.io/privacy
created: '2026-12-25'
description: 'Lyrical Labs (lyricallabs.io) is a browser-based AI songwriting app that turns lyrics into full songs with AI vocals and music: users paste or write lyrics, pick a style, hear a free 30-second sung preview, generate full 2-3 minute songs, and edit them in a Studio that splits songs into stems, regenerates sections in place and records vocals. It publishes a remote, OAuth-protected MCP server, Lyrical Labs Studio, listed in the official MCP Registry as io.lyricallabs/studio, so Claude, ChatGPT, Claude Code and Codex can write lyrics, design arrangements, generate songs and edit audio from a conversation, billed against Lyrical Labs credits.'
image: https://lyricallabs.io/screenshot.png
layout: provider
mcp_servers:
- description: Design music, generate songs and lyrics, edit audio and arrange Studio projects.
  name: Lyrical Labs Studio MCP server
  slug: lyrical-labs-studio
modified: '2026-12-25'
name: Lyrical Labs
nav: Providers
network: true
overview: 'Lyrical Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Songwriting, and Audio.


  Lyrical Labs'' developer surface includes authentication, documentation, pricing, signup flow, support, and 13 more developer resources.'
plans:
- name: Lyrical Labs Plans Pricing
  plan_count: 5
  slug: lyricallabs-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Lyrical Labs Rate Limits
  slug: lyricallabs-io-rate-limits
scopes:
- name: Lyrical Labs Scopes
  scope_count: 1
  slug: lyricallabs-io-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 17.9
      score: 25.2
      weight: 0.15
    base: 24.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lyrical Labs Authentication
  slug: lyricallabs-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lyrical Labs Domain Security
  slug: lyricallabs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lyricallabs-io
tags:
- Company
- Artificial Intelligence
- Music
- Songwriting
- Audio
- Generative AI
- MCP
- Lyrics
website: https://lyricallabs.io/
---
