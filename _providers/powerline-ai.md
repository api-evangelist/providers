---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Powerline provides AI-accessible email and DNS utilities via an MCP JSON‑RPC endpoint. Tools include domain health checks, DNS record validation, blacklist lookup, email header analysis, and spam‑word
  name: Powerline MCP API
  slug: powerline-mcp-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/powerline-ai/rate-limits/powerline-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powerline-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/powerline-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/powerline-ai/errors/powerline-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powerline-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/powerline-ai/llms/powerline-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powerline-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/powerline-ai/mcp/powerline-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/powerline-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/powerline-ai/mcp/powerline-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/powerline-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/powerline-ai/hosts/powerline-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powerline-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/powerline-ai/vendors/powerline-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powerline-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/powerline-ai/security/powerline-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerline-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powerline.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://powerline.ai/inbox-preview/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powerline.ai/terms
- group: commercial
  href: https://artifacts.apis.io/powerline-ai/terms/powerline-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/powerline-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/powerline-ai/eligibility/powerline-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/powerline-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/powerline-ai/ai-preferences/powerline-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/powerline-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/powerline-ai/data-license/powerline-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/powerline-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Powerline only provides an MCP JSON‑RPC endpoint without an OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://powerline.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Powerline builds AI-accessible APIs that enable agents to interact with real-world services. Their flagship product, Inbox Preview, renders HTML emails across Gmail, Outlook, and Yahoo Mail, providing screenshots without requiring sign‑up. The company focuses on bridging AI models with operational tools, offering free utilities like domain and email header checks. Powerline aims to simplify AI integration for developers and enterprises.
image: https://powerline.ai/og/powerline.png
layout: provider
mcp_servers:
- description: Remote MCP server at powerline.ai.
  name: powerline-ai MCP Server
  slug: powerline-ai-mcp-yml
modified: '2026-10-30'
name: powerline-ai
nav: Providers
network: true
overview: 'powerline-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Email, and Productivity.


  powerline-ai''s developer surface includes getting-started guide and 15 more developer resources.'
plans:
- name: powerline-ai Plans Pricing
  plan_count: 0
  slug: powerline-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: powerline-ai Rate Limits
  slug: powerline-ai-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 17.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powerline-ai/powerline-ai-2026-11-03T141428.png
security:
- kind: authentication
  name: powerline-ai Authentication
  slug: powerline-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: powerline-ai Domain Security
  slug: powerline-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powerline-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Email
- Productivity
website: https://powerline.ai/
---
