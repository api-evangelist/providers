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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Taskive provides AI‑enhanced project management features. The API reference is behind a login page, and no public machine‑readable contract was found.
  name: Taskive API
  slug: taskive-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/taskive-ai/security/taskive-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taskive-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/taskive-ai/llms/taskive-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskive-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskive-ai/mcp/taskive-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskive-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/taskive-ai/hosts/taskive-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskive-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskive-ai/vendors/taskive-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskive-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://taskive.ai/signup
- group: auth
  href: https://artifacts.apis.io/taskive-ai/security/taskive-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taskive-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taskive-ai/security/taskive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskive-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskive.ai/
- group: company
  title: ''
  type: Blog
  url: https://taskive.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskive.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskive.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://taskive.ai/pricing
coverage:
  checked: '2026-11-25'
  detail: API reference at https://taskive.ai/docs redirects to a login page, preventing access to any machine‑readable contract.
  evidence:
  - status: 307
    url: https://taskive.ai/docs
  reason: auth-required
  state: gated
created: '2026-11-25'
description: Taskive provides a free AI‑enhanced project management platform that combines kanban boards, task tracking, and intelligent context management. It offers features such as risk scoring, burnout detection, and integrations with popular tools like Jira, Trello, Asana, and Monday.com. Users can sign up without a credit card and benefit from AI‑driven insights to improve team productivity and project outcomes.
image: https://taskive.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.taskive.ai requiring OAuth.
  name: Taskive MCP Server
  slug: taskive-ai-mcp-yml
modified: '2026-11-25'
name: Taskive
nav: Providers
network: true
overview: 'Taskive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Artificial Intelligence, Free Plan, Kanban, and Integration.


  Taskive''s developer surface includes signup flow, engineering blog, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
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
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taskive Domain Security
  slug: taskive-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taskive Vulnerability Disclosure
  slug: taskive-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: taskive-ai
tags:
- Project Management
- Artificial Intelligence
- Free Plan
- Kanban
- Integration
website: https://taskive.ai/
---
