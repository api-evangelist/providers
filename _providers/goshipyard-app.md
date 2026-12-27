---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shipyard API (no public machine‑readable contract found)
  name: Shipyard API
  slug: shipyard-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/goshipyard-app/plans/goshipyard-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goshipyard-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/goshipyard-app/llms/goshipyard-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goshipyard-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/goshipyard-app/mcp/goshipyard-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goshipyard-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/goshipyard-app/hosts/goshipyard-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goshipyard-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/goshipyard-app/vendors/goshipyard-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goshipyard-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://goshipyard.app/blog/tag/security
- group: commercial
  title: ''
  type: Pricing
  url: https://goshipyard.app/pricing
- group: start
  title: ''
  type: Login
  url: https://goshipyard.app/login
- group: auth
  href: https://artifacts.apis.io/goshipyard-app/security/goshipyard-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goshipyard-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goshipyard.app/
- group: company
  title: ''
  type: Blog
  url: https://goshipyard.app/blog
- group: operate
  title: ''
  type: Support
  url: https://goshipyard.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goshipyard.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goshipyard.app/privacy
coverage:
  checked: '2026-11-10'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available despite a documented API reference page.
  evidence:
  - status: 404
    url: https://goshipyard.app/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Shipyard is a growth desk for AI‑built applications, offering a searchable directory where creators can showcase their AI‑powered apps and users can discover and react to them. The platform aggregates apps across categories like AI, creative, data, design, and productivity, providing metrics such as reactions and launch dates. It aims to foster a community around AI‑generated software, enabling easy browsing, sharing, and engagement with emerging tools.
image: https://goshipyard.app/og/site.png
layout: provider
mcp_servers:
- description: Remote MCP server at goshipyard.app.
  name: Shipyard MCP Server
  slug: goshipyard-app-mcp-yml
modified: '2026-11-10'
name: Shipyard
nav: Providers
network: true
overview: 'Shipyard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Marketplace, Community, and Growth.


  Shipyard''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: Shipyard Plans Pricing
  plan_count: 2
  slug: goshipyard-app-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goshipyard-app/goshipyard-app-2026-12-08T212943.png
security:
- kind: domain-security
  name: Shipyard Domain Security
  slug: goshipyard-app-domain-security
  summary_line: TLSv1.3
slug: goshipyard-app
tags:
- Artificial Intelligence
- Directory
- Marketplace
- Community
- Growth
website: https://goshipyard.app/
---
