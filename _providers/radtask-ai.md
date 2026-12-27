---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for RadTask platform (no public machine‑readable contract found).
  name: RadTask API
  slug: radtask-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/radtask-ai/llms/radtask-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radtask-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/radtask-ai/mcp/radtask-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/radtask-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/radtask-ai/hosts/radtask-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radtask-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/radtask-ai/vendors/radtask-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radtask-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/radtask-ai/security/radtask-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radtask-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radtask.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radtask.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radtask.ai/privacy
coverage:
  checked: '2026-11-22'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite API reference page.
  evidence:
  - status: 404
    url: https://radtask.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RadTask provides an AI‑driven task delegation platform where users can submit to‑do items and let autonomous agents handle them. The service emphasizes safety, requiring explicit confirmation before any irreversible action. It offers a waitlist for early access and positions itself as a cockpit for AI agents to manage tasks responsibly.
image: https://radtask.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at radtask.ai.
  name: RadTask MCP Server
  slug: radtask-ai-mcp-yml
modified: '2026-11-22'
name: RadTask
nav: Providers
network: true
overview: RadTask is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Task Automation, Platform, Safety, and Waitlist.
random_paper: 33
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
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
  name: RadTask Domain Security
  slug: radtask-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radtask-ai
tags:
- Artificial Intelligence
- Task Automation
- Platform
- Safety
- Waitlist
- Company
website: https://radtask.ai/
---
