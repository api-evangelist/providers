---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stateful webhook fan‑out API for routing inbound webhooks to multiple destinations.
  name: EarlyFra.me Edge Signal Orchestration API
  slug: earlyfra-me-edge-signal-orchestration-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/earlyfra-me/conformance/earlyfra-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earlyfra-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/earlyfra-me/llms/earlyfra-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earlyfra-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/earlyfra-me/mcp/earlyfra-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/earlyfra-me-mcp.yml
- group: other
  href: https://artifacts.apis.io/earlyfra-me/hosts/earlyfra-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/earlyfra-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/earlyfra-me/vendors/earlyfra-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/earlyfra-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/earlyfra-me/security/earlyfra-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earlyfra-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://earlyfra.me/
- group: docs
  title: ''
  type: Documentation
  url: https://earlyfra.me/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://earlyfra.me/.well-known/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://earlyfra.me/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earlyfra.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earlyfra.me/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://earlyfra.me/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://earlyfra.me/.well-known/skills/index.json
created: '2026-11-06'
description: EarlyFrame provides a stateful edge webhook orchestration platform with a Model Context Protocol (MCP) server. It intercepts raw webhook payloads, transforms them into structured JSON, de‑duplicates, applies conditional routing, and fans out to Discord, Slack, Telegram and custom APIs. The service offers tiered plans, including a free sandbox, and supports AI‑agent integration via JSON‑RPC MCP.
image: https://earlyfra.me/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at relay.earlyfra.me requiring an API key.
  name: EarlyFrame MCP Server
  slug: earlyfra-me-mcp-yml
modified: '2026-11-06'
name: EarlyFrame
nav: Providers
network: true
overview: 'EarlyFrame is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Webhook, Edge Computing, MCP, AI Integration, and Automation.


  EarlyFrame''s developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 10.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EarlyFrame Domain Security
  slug: earlyfra-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: earlyfra-me
tags:
- Webhook
- Edge Computing
- MCP
- AI Integration
- Automation
website: https://earlyfra.me/
---
