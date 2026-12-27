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
  band: human-only
  dimensions:
    agent_card: conformant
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/agentapihub-ai/llms/agentapihub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentapihub-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/agentapihub-ai/a2a/agentapihub-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentapihub-ai-a2a.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentapigate.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://agentapigate.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agentapigate.ai
- group: start
  title: ''
  type: Sandbox
  url: https://agentapigate.ai/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentapigate.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://agentapigate.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://agentapigate.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://agentapigate.ai/guides/openclaw-mcp-skills-setup
- group: docs
  title: ''
  type: APIReference
  url: https://agentapigate.ai/docs
- group: agent
  href: https://artifacts.apis.io/agentapihub-ai/well-known/agentapihub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentapihub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentapihub-ai/hosts/agentapihub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentapihub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentapihub-ai/vendors/agentapihub-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentapihub-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentapihub-ai/security/agentapihub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentapihub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentapihub.ai/
- group: other
  title: AgentAPIGate (agentapigate-ai)
  type: Successor
  url: https://agentapigate.ai/
coverage:
  checked: '2026-12-24'
  detail: 'agentapihub.ai 301-redirects to agentapigate.ai and the ai.agentapihub MCP Registry server is deprecated as "Discontinued Service (410 Gone)": the AgentAPIHub brand was retired into AgentAPIGate, which is profiled separately as agentapigate-ai.'
  evidence:
  - status: 301
    url: https://agentapihub.ai/
  - status: 200
    url: https://agentapigate.ai/
  - status: 200
    url: https://api.agentapihub.ai/
  - status: 200
    url: https://mcp.agentapihub.ai/mcp
  reason: defunct
  state: none
created: '2026-12-24'
description: AgentAPIHub was the earlier brand of AgentAPIGate, a real-time web data API gateway and remote MCP server for apps and AI agents (Google SERP, social platforms, SEC filings, B2B KYB and similar data, paid per call by API key or x402). The agentapihub.ai domain now 301-redirects to agentapigate.ai, the legacy api. and mcp. hosts answer as the AgentAPIGate gateway, and the MCP Registry entry under the ai.agentapihub namespace is deprecated with the title "Discontinued Service (410 Gone)". The live provider is profiled under agentapigate-ai; this record is kept as the retired brand.
layout: provider
modified: '2026-12-24'
name: AgentAPIHub
nav: Providers
network: true
overview: 'AgentAPIHub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Rebrand, MCP, and Web Data.


  AgentAPIHub''s developer surface includes support, sandbox, pricing, getting-started guide, API reference, and 12 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AgentAPIHub Domain Security
  slug: agentapihub-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentapihub-ai
tags:
- Company
- Defunct
- Rebrand
- MCP
- Web Data
- AI Agents
website: https://agentapihub.ai/
---
