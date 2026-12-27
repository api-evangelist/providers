---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official hosted, OAuth-protected Model Context Protocol server that exposes the SuperMe professional network to AI clients (Claude, ChatGPT, Cursor) over SSE / Streamable HTTP.
  name: SuperMe MCP Server
  slug: superme-mcp-server
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.superme.ai/blog
- group: agent
  href: https://artifacts.apis.io/superme/mcp/superme-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superme-mcp.yml
- group: auth
  href: https://artifacts.apis.io/superme/authentication/superme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superme-authentication.yml
- group: agent
  href: https://artifacts.apis.io/superme/well-known/superme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superme-well-known.yml
- group: agent
  href: https://artifacts.apis.io/superme/llms/superme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superme-llms.txt
- group: auth
  href: https://artifacts.apis.io/superme/security/superme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superme.ai
- group: start
  title: ''
  type: SignUp
  url: https://superme.ai/register
- group: start
  title: ''
  type: Login
  url: https://superme.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superme.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superme.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:contact@superme.ai
- group: commercial
  href: https://artifacts.apis.io/superme/terms/superme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superme/privacy/superme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superme/eligibility/superme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superme/ai-preferences/superme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superme/data-license/superme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superme-data-license.yml
created: '2026-07-17'
description: SuperMe is a professional network for the AI age that connects people with expert knowledge from real professionals instead of generic answers. It offers Work Groups (curated panels of founders and executives with AI profiles trained on their actual work), My Agent (a personal AI assistant that finds relevant experts and synthesizes their perspectives), and Group Chat (real-time discussions across multiple AI profiles on a topic). SuperMe publishes an official, OAuth-protected hosted MCP server so its network can be used directly from Claude, ChatGPT, and Cursor, with incognito mode and per-item sharing controls (public, private, team-only, or auto-indexed). Backed by Forerunner Ventures and Greylock.
image: https://superme.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.superme.ai over SSE.
  name: SuperMe MCP Server
  slug: superme
modified: '2026-10-06'
name: SuperMe
nav: Providers
network: true
overview: 'SuperMe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Professional Network, and Expert Knowledge.


  SuperMe''s developer surface includes engineering blog, authentication, signup flow, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superme/superme-2026-09-02T161246.png
security:
- kind: authentication
  name: SuperMe Authentication
  slug: superme-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SuperMe Domain Security
  slug: superme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superme
tags:
- Company
- Artificial Intelligence
- AI Agents
- Professional Network
- Expert Knowledge
- MCP
website: https://superme.ai
---
