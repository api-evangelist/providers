---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
- description: Remote MCP server (streamable HTTP) listed in the official MCP Registry as ai.creationloop/creationloop. Its tools serve CreationLoop's canonical site copy verbatim (get_company_overview, get_design_p
  name: CreationLoop MCP Server
  slug: creationloop-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/creationloop-ai/plans/creationloop-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creationloop-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creationloop-ai/conventions/creationloop-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/creationloop-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/creationloop-ai/conventions/creationloop-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creationloop-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creationloop-ai/authentication/creationloop-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creationloop-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/creationloop-ai/lifecycle/creationloop-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creationloop-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/creationloop-ai/llms/creationloop-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creationloop-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/creationloop-ai/mcp/creationloop-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creationloop-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/creationloop-ai/hosts/creationloop-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creationloop-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/creationloop-ai/security/creationloop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creationloop-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creationloop.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creationloop.ai/claim/privacy
- group: start
  title: ''
  type: Login
  url: https://creationloop.ai/claim/members
- group: start
  title: ''
  type: SignUp
  url: https://creationloop.ai/claim/start
- group: other
  href: https://artifacts.apis.io/creationloop-ai/privacy/creationloop-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creationloop-ai-privacy-policy.yml
created: '2026-11-04'
description: 'CreationLoop (creationloop.ai, styled "creationloop") is a paid expert-network marketplace that connects sellers and AI startups with decision-makers and practitioners who know their target accounts. Buyers send a question or an introduction request to a member who sets their own rate. The buyer''s card is authorized when the message is sent and charged only when the member replies: the member''s rate plus a 15% network fee, with no charge if there is no reply in seven days. Members sign in with passkeys and approve what goes on their public profile. Access is by waitlist invitation. Its privacy policy says it connects people and AI agents to ask questions, share knowledge, and buy and sell services. CreationLoop also lists a remote MCP server (ai.creationloop/creationloop, streamable HTTP at https://creationloop.ai/api/mcp) in the official MCP Registry.'
image: https://creationloop.ai/favicon.svg
layout: provider
mcp_servers:
- description: Remote streamable-HTTP MCP server listed in the official MCP Registry as ai.creationloop/creationloop. Tools below are exactly what an unauthenticated tools/list returned on 2026-11-04 (initialize + t
  name: CreationLoop MCP Server
  slug: creationloop-mcp-server
modified: '2026-11-04'
name: CreationLoop
nav: Providers
network: true
overview: 'CreationLoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Expert Network, Sales Intelligence, Marketplace, and B2B Sales.


  CreationLoop''s developer surface includes authentication, signup flow, and 12 more developer resources.'
plans:
- name: CreationLoop Plans Pricing
  plan_count: 1
  slug: creationloop-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: CreationLoop Rate Limits
  slug: creationloop-ai-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.22
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CreationLoop Authentication
  slug: creationloop-ai-authentication
  summary_line: hmac-signature · 1 scheme
- kind: domain-security
  name: CreationLoop Domain Security
  slug: creationloop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creationloop-ai
tags:
- Company
- Expert Network
- Sales Intelligence
- Marketplace
- B2B Sales
- AI Agents
- MCP
website: https://creationloop.ai/
---
