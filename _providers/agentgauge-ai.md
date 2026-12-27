---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AgentGauge provides an AI‑readiness scanner that grades websites on AI agent discoverability, trustworthiness, and usability.
  name: AgentGauge API
  slug: agentgauge-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/agentgauge-ai/plans/agentgauge-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentgauge-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentgauge-ai/conformance/agentgauge-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentgauge-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentgauge-ai/llms/agentgauge-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentgauge-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentgauge-ai/mcp/agentgauge-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentgauge-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentgauge-ai/well-known/agentgauge-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentgauge-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentgauge-ai/hosts/agentgauge-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentgauge-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentgauge-ai/vendors/agentgauge-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentgauge-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.agentgauge.ai/directory/news
- group: auth
  href: https://artifacts.apis.io/agentgauge-ai/security/agentgauge-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentgauge-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentgauge.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentgauge.ai/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentgauge.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentgauge.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/agentgauge-ai/terms/agentgauge-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentgauge-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentgauge-ai/privacy/agentgauge-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentgauge-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentgauge-ai/eligibility/agentgauge-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentgauge-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentgauge-ai/ai-preferences/agentgauge-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentgauge-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentgauge-ai/data-license/agentgauge-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentgauge-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec endpoints.
  evidence:
  - status: 404
    url: https://www.agentgauge.ai/openapi.json
  - status: 404
    url: https://www.agentgauge.ai/openapi.yaml
  - status: 404
    url: https://www.agentgauge.ai/swagger.json
  - status: 404
    url: https://www.agentgauge.ai/api-docs
  - status: 404
    url: https://www.agentgauge.ai/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AgentGauge provides an AI-readiness scanner that grades websites on how discoverable, trustworthy, and usable they are for AI agents and answer engines. It offers llms.txt listings, schema extraction, agent tools signals, and a watch service that re‑scans sites weekly, delivering actionable fixes. Users can paste any URL to see if AI can find and act on the site.
image: https://www.agentgauge.ai/agentgauge-wordmark.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.agentgauge.ai.
  name: AgentGauge MCP Server
  slug: agentgauge-ai-mcp-yml
modified: '2026-10-31'
name: AgentGauge
nav: Providers
network: true
overview: 'AgentGauge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agent Readiness, Web Scanning, SEO, and llms.txt.


  AgentGauge''s developer surface includes documentation and 17 more developer resources.'
plans:
- name: AgentGauge Plans Pricing
  plan_count: 1
  slug: agentgauge-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: AgentGauge Rate Limits
  slug: agentgauge-ai-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentgauge-ai/agentgauge-ai-2026-12-08T091640.png
security:
- kind: authentication
  name: AgentGauge Authentication
  slug: agentgauge-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgentGauge Domain Security
  slug: agentgauge-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentgauge-ai
tags:
- Artificial Intelligence
- Agent Readiness
- Web Scanning
- SEO
- llms.txt
website: https://www.agentgauge.ai/
---
