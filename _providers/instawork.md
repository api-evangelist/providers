---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server that lets business partners find hourly workers and book shifts on Instawork using natural language via an AI assistant. Secured with OAuth 2.1 (PKCE + dynamic cli
  name: Instawork Partner MCP Server
  slug: instawork-partner-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/instawork/mcp/instawork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instawork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instawork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/instawork/authentication/instawork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instawork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instawork/scopes/instawork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instawork-scopes.yml
- group: agent
  href: https://artifacts.apis.io/instawork/well-known/instawork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instawork-well-known.yml
- group: design
  href: https://artifacts.apis.io/instawork/conformance/instawork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instawork-conformance.yml
- group: auth
  href: https://artifacts.apis.io/instawork/security/instawork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instawork-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/instawork/skills
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instawork
- group: operate
  title: ''
  type: Support
  url: https://help.instawork.com
- group: company
  title: ''
  type: Blog
  url: https://engineering.instawork.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instawork.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.instawork.com/business
- group: start
  title: ''
  type: Login
  url: https://www.instawork.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.instawork.com/legal/instawork-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.instawork.com/legal/instawork-privacy-policy
- group: company
  title: ''
  type: Website
  url: https://instawork.com
- group: commercial
  href: https://artifacts.apis.io/instawork/terms/instawork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instawork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instawork/privacy/instawork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instawork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instawork/eligibility/instawork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instawork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instawork/ai-preferences/instawork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instawork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instawork/data-license/instawork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instawork-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instawork/llm-proxy
created: '2026-07-17'
description: 'Instawork is a flexible-staffing marketplace that connects businesses in hospitality, warehouse, events, retail, and food service with vetted hourly workers ("Pros") for short-term shifts across the USA and Canada. Businesses post or rebook shifts and Instawork''s ML-driven "Smart assign" matching fills them, often within hours. Instawork''s developer surface is agent-native: rather than a public REST API it ships a hosted Partner MCP server (finch.instawork.com/mcp/partner) secured with OAuth 2.1, plus a published Agent Skill (github.com/instawork/skills) that lets AI assistants such as Claude and Cursor search locations and positions, price shifts, and create bookings on a business partner''s behalf. Backed by Craft Ventures, Greylock, GV, and Y Combinator.'
image: https://cdn.prod.website-files.com/63fd26f2fd0da53e0276079c/649a16c8f69460000a219a25_Instawork-OG-Image-blue.png
layout: provider
mcp_servers:
- description: Instawork Partner MCP server. Lets business partners find hourly workers and book shifts on the Instawork flexible-staffing marketplace using natural language. Only the USA and Canada are supported; l
  name: Instawork MCP Server
  slug: instawork-partner
modified: '2026-07-19'
name: Instawork
nav: Providers
network: true
overview: 'Instawork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Staffing, Gig Economy, and Hospitality.


  Instawork''s developer surface includes authentication, documentation, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
random_paper: 34
scopes:
- name: Instawork Scopes
  scope_count: 2
  slug: instawork-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 26.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instawork/instawork-2026-07-25T222614.png
security:
- kind: authentication
  name: Instawork Authentication
  slug: instawork-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Instawork Domain Security
  slug: instawork-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: find-workers
  slug: instawork-find-workers
  url: https://artifacts.apis.io/instawork/skills/instawork-find-workers.md
slug: instawork
tags:
- Company
- Marketplace
- Staffing
- Gig Economy
- Hospitality
- Workforce
- Labor
- MCP
- Agents
website: https://instawork.com
---
