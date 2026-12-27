---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ZenSched provides field workforce scheduling API via MCP; documentation at the quickstart page.
  name: ZenSched API
  slug: zensched-api
artifact_total: 5
asyncapis:
- description: ''
  name: Zensched Com Webhooks
  slug: zensched-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/zensched-com/asyncapi/zensched-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zensched-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zensched-com/conventions/zensched-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zensched-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zensched-com/conventions/zensched-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zensched-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zensched-com/authentication/zensched-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zensched-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zensched-com/llms/zensched-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zensched-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zensched-com/mcp/zensched-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zensched-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zensched-com/well-known/zensched-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zensched-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zensched-com/hosts/zensched-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zensched-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zensched.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/zensched-com/security/zensched-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zensched-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zensched.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zensched.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zensched.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.zensched.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zensched.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zensched.com/legal/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.zensched.com/signup/
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation pages contain human‑readable guides but no published OpenAPI, GraphQL, AsyncAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.zensched.com/docs/quickstart/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: ZenSched provides field workforce scheduling for AI agents, enabling developers to integrate GPS‑verified check‑ins, timesheets, and form data directly into their applications via the MCP. The platform offers tools for location geocoding, worker invitation, shift creation, and webhook notifications, with transparent metered pricing and a free tier for developers. ZenSched is owned by ZenShows LLC and targets home‑care agencies, field service teams, and any AI‑driven workflow requiring reliable on‑site verification.
image: https://www.zensched.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zensched.com.
  name: ZenSched MCP Server
  slug: zensched-com-mcp-yml
modified: '2026-11-29'
name: ZenSched
nav: Providers
network: true
overview: 'ZenSched is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Artificial Intelligence, Workforce, Field Service Management, and MCP.


  The ZenSched catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ZenSched''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ZenSched Authentication
  slug: zensched-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ZenSched Domain Security
  slug: zensched-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zensched-com
tags:
- Scheduling
- Artificial Intelligence
- Workforce
- Field Service Management
- MCP
website: https://zensched.com/
---
