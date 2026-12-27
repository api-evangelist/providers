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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for UpFork platform providing access to lessons, components, and MCP functionality.
  name: UpFork API
  slug: upfork-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/upfork-dev/security/upfork-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/upfork-dev-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/upfork-dev/llms/upfork-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upfork-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/upfork-dev/mcp/upfork-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upfork-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/upfork-dev/well-known/upfork-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upfork-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/upfork-dev/well-known/upfork-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upfork-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/upfork-dev/hosts/upfork-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upfork-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/upfork-dev/vendors/upfork-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upfork-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upfork.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://upfork.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upfork.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://upfork.dev/docs/plans
- group: company
  title: ''
  type: Newsroom
  url: https://upfork.dev/mobile/media
- group: start
  title: ''
  type: Login
  url: https://upfork.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://upfork.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://upfork.dev/developer
- group: auth
  href: https://artifacts.apis.io/upfork-dev/security/upfork-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upfork-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upfork-dev/security/upfork-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upfork-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upfork.dev/
coverage:
  checked: '2026-11-27'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://upfork.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UpFork provides verified lessons that AI assistants can read before coding, offering free MIT‑licensed React and Tailwind components, landing pages, full‑stack projects, and mobile app templates. The platform aims to improve AI‑driven development by supplying high‑quality, curated examples and reusable UI pieces, all accessible through a public website and API.
image: https://upfork.dev/og/home.jpg?v=c46ed91cfe
layout: provider
mcp_servers:
- description: Remote MCP server at upfork.dev.
  name: UpFork MCP Server
  slug: upfork-dev-mcp-yml
modified: '2026-11-27'
name: UpFork
nav: Providers
network: true
overview: 'UpFork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, React, Components, and Open Source.


  UpFork''s developer surface includes support, pricing, documentation, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UpFork Domain Security
  slug: upfork-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UpFork Vulnerability Disclosure
  slug: upfork-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: upfork-dev
tags:
- Artificial Intelligence
- Development
- React
- Components
- Open Source
- Company
website: https://upfork.dev/
---
