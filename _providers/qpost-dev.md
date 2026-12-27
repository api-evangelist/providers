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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qpost-dev/llms/qpost-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qpost-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/qpost-dev/mcp/qpost-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qpost-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/qpost-dev/hosts/qpost-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qpost-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/qpost-dev/vendors/qpost-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qpost-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qpost-dev/security/qpost-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qpost-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qpost.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://qpost.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://qpost.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qpost.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qpost.dev/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://qpost.dev/login?mode=signup
- group: start
  title: ''
  type: Login
  url: https://qpost.dev/login
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are JavaScript‑rendered and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://qpost.dev/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: QPost provides a REST and MCP API that lets developers publish finished videos to TikTok, Instagram, and YouTube from workflows, bots, or custom code. It offers a free beta service with account linking, video upload, and tracking of each platform. The platform emphasizes compliance with TikTok’s app review and supports integration via n8n and other automation tools.
layout: provider
mcp_servers:
- description: Remote MCP server at qpost.dev requiring an API key.
  name: QPost MCP Server
  slug: qpost-dev-mcp-yml
modified: '2026-11-22'
name: QPost
nav: Providers
network: true
overview: 'QPost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Social Media, Automation, and MCP.


  QPost''s developer surface includes documentation, pricing, signup flow, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QPost Domain Security
  slug: qpost-dev-domain-security
  summary_line: TLSv1.3
slug: qpost-dev
tags:
- Video
- Social Media
- Automation
- MCP
website: https://qpost.dev/
---
