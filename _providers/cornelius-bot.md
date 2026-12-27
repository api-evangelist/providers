---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that connects Claude, ChatGPT or Codex to a user's Cornelius memory - a cited knowledge graph of people, projects, organizations and topics. Publ
  name: Cornelius MCP Server
  slug: cornelius-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cornelius-bot/plans/cornelius-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cornelius-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cornelius-bot/conventions/cornelius-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cornelius-bot-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cornelius-bot/security/cornelius-bot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cornelius-bot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cornelius-bot/authentication/cornelius-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cornelius-bot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cornelius-bot/scopes/cornelius-bot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cornelius-bot-scopes.yml
- group: design
  href: https://artifacts.apis.io/cornelius-bot/lifecycle/cornelius-bot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cornelius-bot-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cornelius-bot/mcp/cornelius-bot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cornelius-bot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cornelius-bot/well-known/cornelius-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cornelius-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/cornelius-bot/hosts/cornelius-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cornelius-bot-hosts.yml
- group: build
  href: https://artifacts.apis.io/cornelius-bot/integrations/cornelius-bot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cornelius-bot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cornelius-bot/vendors/cornelius-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cornelius-bot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cornelius-bot/security/cornelius-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cornelius-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cornelius.bot/
- group: start
  title: ''
  type: SignUp
  url: https://app.cornelius.bot/
- group: auth
  title: ''
  type: Security
  url: https://cornelius.bot/data-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cornelius.bot/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cornelius.bot/privacy
- group: commercial
  href: https://artifacts.apis.io/cornelius-bot/terms/cornelius-bot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cornelius-bot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cornelius-bot/privacy/cornelius-bot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cornelius-bot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cornelius-bot/eligibility/cornelius-bot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cornelius-bot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cornelius-bot/ai-preferences/cornelius-bot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cornelius-bot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cornelius-bot/data-license/cornelius-bot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cornelius-bot-data-license.yml
created: '2026-11-04'
description: Cornelius is a proactive personal AI agent that runs inside Claude, ChatGPT or Codex on the subscription the user already pays for, delivered as a single remote MCP connector with no server and no API key. It keeps a cited knowledge graph memory of people, projects, organizations and topics, runs its own morning brief and weekly review, and ships skills such as meeting prep, inbox triage and follow-up tracking. Operated by Cornelius, Rishon LeZion, Israel; currently a free private beta.
image: https://cornelius.bot/assets/img/og.jpg
layout: provider
mcp_servers:
- description: A personal agent with lasting memory and a morning brief, inside the Claude or ChatGPT you use.
  name: Cornelius MCP Server
  slug: bot-cornelius-cornelius
modified: '2026-11-04'
name: Cornelius
nav: Providers
network: true
overview: 'Cornelius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Personal Assistant, and MCP.


  Cornelius'' developer surface includes authentication, signup flow, and 20 more developer resources.'
plans:
- name: Cornelius Plans Pricing
  plan_count: 1
  slug: cornelius-bot-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Cornelius Rate Limits
  slug: cornelius-bot-rate-limits
scopes:
- name: Cornelius Scopes
  scope_count: 4
  slug: cornelius-bot-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 24.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cornelius Authentication
  slug: cornelius-bot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cornelius Domain Security
  slug: cornelius-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cornelius Vulnerability Disclosure
  slug: cornelius-bot-vulnerability-disclosure
  summary_line: contact published
slug: cornelius-bot
tags:
- Company
- Artificial Intelligence
- AI Agents
- Personal Assistant
- MCP
- Knowledge Graph
- Productivity
website: https://cornelius.bot/
---
