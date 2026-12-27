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
    agent_card: conformant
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Turnstone''s MCP server lets another AI such as Grok Bot, ChatGPT or Claude create Turnstone Agents and send them work. Users copy their MCP link from Settings, then MCP and webhooks, in the Turnstone '
  name: Turnstone MCP Server
  slug: turnstone-mcp-server
- description: An unauthenticated MCP server on the Turnstone documentation host that searches and retrieves the Turnstone user guide, served by its Mintlify docs platform and described by a server card.
  name: Turnstone Docs MCP
  slug: turnstone-docs-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/turnstone/authentication/turnstone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turnstone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/turnstone/scopes/turnstone-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/turnstone-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/turnstone/plans/turnstone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turnstone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turnstone/changelog/turnstone-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/turnstone-changelog.yml
- group: agent
  href: https://artifacts.apis.io/turnstone/llms/turnstone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turnstone-llms.txt
- group: agent
  href: https://artifacts.apis.io/turnstone/llms/turnstone-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turnstone-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/turnstone/a2a/turnstone-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/turnstone-a2a.yml
- group: agent
  href: https://artifacts.apis.io/turnstone/well-known/turnstone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turnstone-well-known.yml
- group: other
  href: https://artifacts.apis.io/turnstone/hosts/turnstone-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turnstone-hosts.yml
- group: build
  href: https://artifacts.apis.io/turnstone/integrations/turnstone-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/turnstone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/turnstone/vendors/turnstone-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/turnstone-vendors.yml
- group: auth
  href: https://artifacts.apis.io/turnstone/security/turnstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turnstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turnstone.bot/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.myturnstone.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.myturnstone.ai/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://turnstone.bot/pricing
- group: operate
  title: ''
  type: Support
  url: https://turnstone.bot/support
- group: company
  title: ''
  type: Blog
  url: https://turnstone.bot/resources
- group: operate
  title: ''
  type: ChangeLog
  url: https://turnstone.bot/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turnstone.bot/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turnstone.bot/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/turnstone-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/turnstone_ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://turnstone.bot/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.myturnstone.ai/mcp
  - status: 401
    url: https://api.myturnstone.ai/mcp
  - status: 401
    url: https://api.myturnstone.ai/graphql
  - status: 200
    url: https://myturnstone.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Turnstone, operated by Crow, Inc. (Y Combinator W26, San Francisco), is an AI workspace where persistent, named Agents with shared memory work across a user's files, knowledge and connected apps such as Gmail, Calendar, Drive, Slack, Notion, Linear and QuickBooks Online. It runs on the AI subscription or API key the user already has (ChatGPT, Claude, Gemini, Grok, Cursor, Ollama) through desktop apps for Mac, Windows and Linux plus mobile apps, with an optional Turnstone Cloud for always-on Agents. It publishes no public REST API; other AIs can reach it through a per-account MCP link issued in the app.
image: https://turnstone.bot/turnstone-share-v2.png
layout: provider
mcp_servers:
- description: Turnstone documents an MCP server that another AI (Grok Bot, ChatGPT, Claude) can connect to in order to create Turnstone Agents and send them work. Users copy their "MCP link" from Settings, then MCP
  name: Turnstone MCP server
  slug: turnstone-mcp-server
modified: '2026-12-24'
name: Turnstone
nav: Providers
network: true
overview: 'Turnstone is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Productivity, and MCP.


  Turnstone''s developer surface includes authentication, changelog, documentation, getting-started guide, pricing, support, engineering blog, and 17 more developer resources.'
plans:
- name: Turnstone Plans Pricing
  plan_count: 4
  slug: turnstone-plans-pricing
random_paper: 10
scopes:
- name: Turnstone Scopes
  scope_count: 1
  slug: turnstone-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 27.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Turnstone Authentication
  slug: turnstone-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Turnstone Domain Security
  slug: turnstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turnstone
tags:
- Company
- Artificial Intelligence
- AI Agents
- Productivity
- MCP
- Automation
- Desktop Applications
website: https://turnstone.bot/
---
