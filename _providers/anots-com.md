---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ANOTS provides an AI agent platform accessible via Google A2A Protocol and MCP.
  name: ANOTS MCP
  slug: anots-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/anots-com/cli/anots-com-cli.yml
  title: ''
  type: CLI
  url: cli/anots-com-cli.yml
- group: design
  href: https://artifacts.apis.io/anots-com/errors/anots-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anots-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/anots-com/llms/anots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anots-com-llms.txt
- group: other
  href: https://artifacts.apis.io/anots-com/a2a/anots-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anots-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/anots-com/mcp/anots-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anots-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/anots-com/hosts/anots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anots-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anots.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anots.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/anots-com/security/anots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anots.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anots.com/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://anots.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://api.anots.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://anots.com/#how
- group: operate
  title: ''
  type: Support
  url: https://anots.com/notes
- group: operate
  title: ''
  type: Roadmap
  url: https://anots.com/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anots
- group: commercial
  title: ''
  type: Pricing
  url: https://anots.com/#pricing
- group: commercial
  href: https://artifacts.apis.io/anots-com/terms/anots-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anots-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anots-com/privacy/anots-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anots-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anots-com/eligibility/anots-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anots-com-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: OpenAPI discovery URLs on api.anots.com returned HTML pages, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://api.anots.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Your customers' AI doesn't read your website — it asks. ANOTS gives your business an agent that answers on Claude, ChatGPT, Gemini, and Perplexity over Google A2A Protocol and MCP. 90-second setup, no SDK.
image: https://anots.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.anots.com.
  name: ANOTS MCP Server
  slug: anots-com-mcp-yml
modified: '2026-11-01'
name: ANOTS
nav: Providers
network: true
overview: 'ANOTS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, MCP, A2A, and Platform.


  ANOTS''s developer surface includes CLI, documentation, API reference, getting-started guide, support, pricing, and 15 more developer resources.'
plans:
- name: ANOTS Plans Pricing
  plan_count: 0
  slug: anots-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: ANOTS Rate Limits
  slug: anots-com-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.4
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anots-com/anots-com-2026-12-08T192310.png
security:
- kind: authentication
  name: ANOTS Authentication
  slug: anots-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ANOTS Domain Security
  slug: anots-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anots-com
tags:
- Artificial Intelligence
- Agents
- MCP
- A2A
- Platform
website: https://anots.com/
---
