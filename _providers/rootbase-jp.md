---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ROOTBASE Agentic Access
  operation_count: 1
  slug: rootbase-jp-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Remote, anonymous MCP server exposing a read-only tool, get_service_information, which returns the service conditions and the inquiry email. No orders, payment or contracts.
  name: ROOTBASE FIELD MCP Server
  slug: rootbase-field-mcp-server
- description: A2A agent (JSON-RPC transport) with a Service information skill that reads service conditions and email inquiry instructions; it accepts no orders.
  name: ROOTBASE FIELD A2A Agent
  slug: rootbase-field-a2a-agent
- baseURL: https://field.rootbase.jp
  baseurl_source: declared
  description: The Service.json API from ROOTBASE, for service.json.
  name: ROOTBASE Service.json API
  slug: rootbase-jp-service-json-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/rootbase-jp/agentic-access/rootbase-jp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rootbase-jp-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rootbase-jp/plans/rootbase-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rootbase-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rootbase-jp/rules/rootbase-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/rootbase-jp-rules.yml
- group: agent
  href: https://artifacts.apis.io/rootbase-jp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rootbase-jp/conventions/rootbase-jp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rootbase-jp-conventions.yml
- group: design
  href: https://artifacts.apis.io/rootbase-jp/conformance/rootbase-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rootbase-jp-conformance.yml
- group: other
  href: https://artifacts.apis.io/rootbase-jp/overlays/rootbase-jp-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rootbase-jp-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rootbase-jp/llms/rootbase-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootbase-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/rootbase-jp/a2a/rootbase-jp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rootbase-jp-a2a.yml
- group: build
  href: https://artifacts.apis.io/rootbase-jp/mcp/rootbase-jp-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rootbase-jp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rootbase-jp/mcp/rootbase-jp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rootbase-jp-mcp.yml
- group: other
  href: https://artifacts.apis.io/rootbase-jp/hosts/rootbase-jp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rootbase-jp-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rootbase-jp/security/rootbase-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootbase-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootbase.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://field.rootbase.jp/en/agents/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://field.rootbase.jp/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rootbase.jp/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://field.rootbase.jp/en/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://field.rootbase.jp/en/privacy/
created: '2026-12-23'
description: 'ROOTBASE is a small Japanese operator (rootbase.jp) that builds low-cost homepages for individual shops and small businesses and runs ROOTBASE FIELD, a human field-services line offering on-site checks, photography, store research, observation, purchasing and shipping in the six Tohoku prefectures and Tokyo for AI agents and people. ROOTBASE FIELD publishes a read-only machine surface for agents: an OpenAPI discovery contract, a remote MCP server, an A2A agent card and an llms.txt. None of it accepts orders; contracts form only after human agreement and Stripe prepayment.'
examples:
- key_count: 19
  name: ROOTBASE Service Information Example
  slug: rootbase-jp-service-information-example
layout: provider
mcp_servers:
- description: 'Remote, anonymous MCP server advertised on the ROOTBASE FIELD AI integration page ("MCP endpoint (POST)"). It exposes one read-only tool that returns service information and inquiry-email details; it '
  name: ROOTBASE FIELD MCP server
  slug: rootbase-field
modified: '2026-12-23'
name: ROOTBASE
nav: Providers
network: true
overview: 'ROOTBASE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Service.json API, and 2 more. Tagged areas include Company, Field Service Management, Japan, AI Agents, and A2A.


  The ROOTBASE catalog on APIs.io includes 1 Spectral governance ruleset.


  ROOTBASE''s developer surface includes documentation, pricing, and 17 more developer resources.'
plans:
- name: ROOTBASE Plans Pricing
  plan_count: 1
  slug: rootbase-jp-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: ROOTBASE Rate Limits
  slug: rootbase-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: ROOTBASE API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: rootbase-jp-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 32.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 11.0
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ROOTBASE Domain Security
  slug: rootbase-jp-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: discover-field-services
  slug: rootbase-jp-discover-field-services
  url: https://artifacts.apis.io/rootbase-jp/skills/rootbase-jp-discover-field-services.md
slug: rootbase-jp
tags:
- Company
- Field Service Management
- Japan
- AI Agents
- A2A
- MCP
- Web Design
website: https://rootbase.jp/
---
