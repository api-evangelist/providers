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
    agent_skills: documented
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides live NFL statistics and AI-generated insights.
  name: Muffed API
  slug: muffed-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/muffed-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/muffed-ai/llms/muffed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muffed-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/muffed-ai/mcp/muffed-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/muffed-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/muffed-ai/hosts/muffed-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muffed-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/muffed-ai/vendors/muffed-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muffed-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muffed.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muffed.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://muffed.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nflverse
- group: auth
  href: https://artifacts.apis.io/muffed-ai/security/muffed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muffed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muffed.ai/
coverage:
  checked: '2026-11-19'
  detail: The provider's website is a JavaScript‑rendered Next.js app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 307
    url: https://muffed.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Muffed provides live NFL statistics and AI-generated insights, delivering verified play‑by‑play data, advanced metrics, and weekly written analysis for every team and top players. The platform offers free email updates, a searchable web interface, and integration with AI assistants like ChatGPT and Claude, aiming to give fans factual, data‑driven coverage without hype or paywalls.
image: https://muffed.ai/opengraph-image?6e4989c230faf63f
layout: provider
mcp_servers:
- description: Remote MCP server at muffed.ai.
  name: Muffed MCP Server
  slug: muffed-ai-mcp-yml
modified: '2026-11-18'
name: Muffed
nav: Providers
network: true
overview: Muffed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Artificial Intelligence, Data, NFL, and Statistics.
random_paper: 38
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Muffed Domain Security
  slug: muffed-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muffed-ai
tags:
- Sports
- Artificial Intelligence
- Data
- NFL
- Statistics
website: https://muffed.ai/
---
