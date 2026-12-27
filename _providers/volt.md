---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: documented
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
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated remote MCP server that lets AI models and agents access a user's Volt (WhatsApp) data — contacts, chats, messages, groups, and lists.
  name: Volt MCP Server
  slug: volt-mcp-server
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://voltchat.com
- group: docs
  title: ''
  type: Documentation
  url: https://voltchat.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://voltchat.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://voltchat.com/blog
- group: operate
  href: https://artifacts.apis.io/volt/changelog/volt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/volt-changelog.yml
- group: agent
  href: https://artifacts.apis.io/volt/mcp/volt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/volt-mcp.yml
- group: auth
  href: https://artifacts.apis.io/volt/authentication/volt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volt-authentication.yml
- group: agent
  href: https://artifacts.apis.io/volt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/volt/security/volt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/volt/llms/volt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volt-llms.txt
created: '2026-07-17'
description: Volt is a desktop application (Mac, Windows, and Chrome) that supercharges WhatsApp for professionals and sales teams — turning long voice notes into readable transcripts and summaries, scheduling messages, adding keyboard-first navigation, organizing chats into focused workspaces, and sending personalized broadcasts. Message content stays under WhatsApp's end-to-end encryption and never passes through Volt's own servers. For agents and AI models, Volt runs an authenticated remote Model Context Protocol (MCP) server that exposes WhatsApp contacts, chats, messages, groups, and lists as tools. Volt is backed by 500 Global, EQT Ventures, and IVP.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volt.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.voltchat.com over HTTP; 15 tools listed.
  name: Volt MCP Server
  slug: volt
modified: '2026-07-21'
name: Volt
nav: Providers
network: true
overview: 'Volt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, WhatsApp, Messaging, Productivity, and MCP.


  Volt''s developer surface includes documentation, pricing, engineering blog, changelog, authentication, and 5 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 14.6
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/volt/volt-2026-09-02T170217.png
security:
- kind: authentication
  name: Volt Authentication
  slug: volt-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Volt Domain Security
  slug: volt-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Create and manage a WhatsApp group via Volt
  slug: volt-manage-whatsapp-group
  url: https://artifacts.apis.io/volt/skills/volt-manage-whatsapp-group.md
- name: Send a WhatsApp message via Volt
  slug: volt-send-whatsapp-message
  url: https://artifacts.apis.io/volt/skills/volt-send-whatsapp-message.md
slug: volt
tags:
- Company
- WhatsApp
- Messaging
- Productivity
- MCP
- AI Agents
- Sales
- Communications
website: https://voltchat.com
---
