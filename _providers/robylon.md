---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: 'Lets external systems interact with Robylon and trigger workflows, including voice and outbound automation. Operations are not enumerated here: no OpenAPI or other machine-readable contract is served,'
  name: Robylon Platform API
  slug: robylon-platform-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.robylon.ai/blog
- group: company
  title: ''
  type: Website
  url: https://www.robylon.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://guides.robylon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://guides.robylon.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://guides.robylon.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://guides.robylon.ai/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://guides.robylon.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://guides.robylon.ai/index.md
created: '2026-08-20'
description: Enterprise AI customer-support platform spanning voice, WhatsApp, chat, email, social media and ticketing. The platform runs AI agents against a customer knowledge base with configurable personas, model selection, human-agent handover and assignment logic, and its APIs let external systems interact with Robylon and trigger workflows including voice and outbound automation. Documentation is public and extensive and the docs host serves both an llms.txt index and an unauthenticated MCP server; what is not published is a machine-readable contract for the product API itself.
layout: provider
mcp_servers:
- description: ''
  name: Robylon AI MCP Server
  slug: mcp
modified: '2026-10-06'
name: Robylon AI
nav: Providers
network: true
overview: 'Robylon AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Service, AI Agents, Conversational AI, Voice, and WhatsApp.


  Robylon AI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 4 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 13.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robylon/robylon-2026-09-02T154026.png
slug: robylon
tags:
- Customer Service
- AI Agents
- Conversational AI
- Voice
- WhatsApp
- Chat
- Email
- Ticketing
- Contact Center
- Workflow Automation
website: https://www.robylon.ai
---
