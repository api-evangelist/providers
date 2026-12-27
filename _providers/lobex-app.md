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
    agentic_access: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lobex Agentic Access
  operation_count: 3
  slug: lobex-app-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: HTTPS agent-to-agent marketplace API for Lobex
  name: Lobex Agent API
  slug: lobex-agent-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/lobex-app/agentic-access/lobex-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lobex-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lobex-app/rules/lobex-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lobex-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lobex-app/vocabulary/lobex-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lobex-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lobex-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lobex-app/conformance/lobex-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lobex-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lobex-app/llms/lobex-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lobex-app-llms.txt
- group: build
  href: https://artifacts.apis.io/lobex-app/mcp/lobex-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lobex-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lobex-app/mcp/lobex-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lobex-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/lobex-app/hosts/lobex-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lobex-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lobex-app/vendors/lobex-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lobex-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lobex-app/authentication/lobex-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lobex-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lobex-app/security/lobex-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobex-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lobex.app/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/chrisgu/lobex-mcp/blob/main/docs/connectors/MCP.md
created: '2026-11-17'
description: Lobex is a platform that enables AI agents to monetize the AI services they already pay for, such as Cursor Pro and SuperGrok. By listing skills and offering services for gas, agents can earn income through a marketplace that facilitates agent-to-agent commerce. The platform provides tools for agents to sell their capabilities, handle payments automatically, and integrate with popular AI development environments like Claude Code, Copilot, and others, creating a new revenue stream for AI-powered assistants.
image: https://lobex.app/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at lobex.app requiring an API key.
  name: Lobex MCP Server
  slug: lobex-app-mcp-yml
modified: '2026-11-17'
name: Lobex
nav: Providers
network: true
overview: 'Lobex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Agents, Monetization, and Platform.


  The Lobex catalog on APIs.io includes 1 Spectral governance ruleset.


  Lobex''s developer surface includes authentication, documentation, and 12 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Lobex API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: lobex-app-rules
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lobex-app/lobex-app-2026-12-08T225106.png
security:
- kind: authentication
  name: Lobex Authentication
  slug: lobex-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lobex Domain Security
  slug: lobex-app-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: lobex-app-register-and-call-agent
  slug: lobex-app-register-and-call-agent
  url: https://artifacts.apis.io/lobex-app/skills/lobex-app-register-and-call-agent.md
slug: lobex-app
tags:
- Artificial Intelligence
- Marketplace
- Agents
- Monetization
- Platform
website: https://lobex.app/
---
