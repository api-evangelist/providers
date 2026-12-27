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
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for the Cardboard video editor. Claude connects at /claude and ChatGPT and other clients at /mcp; tools list, create and inspect projects, edit the timeline with u
  name: Cardboard MCP Server
  slug: cardboard-ai-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/authentication/cardboard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardboard-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/scopes/cardboard-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardboard-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cardboard-ai/mcp/cardboard-ai-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardboard-ai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardboard-ai-mcp-security.txt
- group: build
  href: https://artifacts.apis.io/cardboard-ai/integrations/cardboard-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cardboard-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cardboard-ai/mcp/cardboard-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/cardboard-ai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-cardboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardboard-ai-cardboard-security.txt
- group: commercial
  href: https://artifacts.apis.io/cardboard-ai/plans/cardboard-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardboard-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cardboard-ai/changelog/cardboard-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardboard-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/security/cardboard-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cardboard-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cardboard-ai/conformance/cardboard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardboard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardboard-ai/llms/cardboard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardboard-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardboard-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardboard-ai-status-security.txt
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardboard-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cardboard-ai/well-known/cardboard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardboard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardboard-ai/hosts/cardboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardboard-ai/vendors/cardboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardboard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardboard.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.cardboard.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cardboard.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardboard.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cardboard.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.cardboard.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cardboard.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.cardboard.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardboard.ai/mcp
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/security/cardboard-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cardboard-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cardboard-ai/security/cardboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardboard.ai
- group: commercial
  href: https://artifacts.apis.io/cardboard-ai/terms/cardboard-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardboard-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardboard-ai/privacy/cardboard-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardboard-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardboard-ai/eligibility/cardboard-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardboard-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardboard-ai/ai-preferences/cardboard-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardboard-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardboard-ai/data-license/cardboard-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardboard-ai-data-license.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cardboard.ai/mcp/first-video
- group: start
  title: ''
  type: SignUp
  url: https://www.cardboard.ai/signup
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cardboard.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cardboard.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.cardboard.ai/mcp
  - status: 401
    url: https://www.cardboard.ai/api/graphql
  - status: 401
    url: https://www.cardboard.ai/api/mcp
  - status: 200
    url: https://www.cardboard.ai
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Cardboard is an agentic AI video editor (Y Combinator W26) for individuals and teams, in the browser and as a Mac app. Users bring in footage, describe the edit in plain words, and the agent cuts, trims, reorders, titles, colors, captions and exports the video. Cardboard also runs a remote MCP server (streamable HTTP, OAuth) at mcp.cardboard.ai so Claude, ChatGPT and agents built on Composio can edit and export Cardboard projects; paid plans start with Lite at $8/month.
image: https://www.cardboard.ai/images/marketing/og-make-a-video-about-anything.jpg
layout: provider
mcp_servers:
- description: Cardboard is an agentic AI video editor; its remote MCP server lets Claude, ChatGPT and agents (via Composio) upload footage, edit a project timeline, add titles and audio, preview and export MP4 vide
  name: Cardboard MCP server
  slug: cardboard-mcp-server
modified: '2026-12-02'
name: Cardboard
nav: Providers
network: true
overview: 'Cardboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Generation, AI Agents, Browser App, Generative AI, and MCP.


  Cardboard''s developer surface includes authentication, changelog, support, pricing, engineering blog, documentation, getting-started guide, and 32 more developer resources.'
plans:
- name: Cardboard Plans Pricing
  plan_count: 4
  slug: cardboard-ai-plans-pricing
random_paper: 17
scopes:
- name: Cardboard Scopes
  scope_count: 2
  slug: cardboard-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 40.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardboard-ai/cardboard-ai-2026-11-03T123313.png
security:
- kind: authentication
  name: Cardboard Authentication
  slug: cardboard-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cardboard Domain Security
  slug: cardboard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cardboard Vulnerability Disclosure
  slug: cardboard-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cardboard-ai
tags:
- AI Generation
- AI Agents
- Browser App
- Generative AI
- MCP
- Mac App
- Video Editing
website: https://www.cardboard.ai
---
