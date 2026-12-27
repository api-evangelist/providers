---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sharetribe.com/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/sharetribe/rate-limits/sharetribe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sharetribe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sharetribe/plans/sharetribe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharetribe-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/sharetribe/cli/sharetribe-cli.yml
  title: ''
  type: CLI
  url: cli/sharetribe-cli.yml
- group: agent
  href: https://artifacts.apis.io/sharetribe/llms/sharetribe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharetribe-llms.txt
- group: agent
  href: https://artifacts.apis.io/sharetribe/mcp/sharetribe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sharetribe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sharetribe/well-known/sharetribe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharetribe-well-known.yml
- group: other
  href: https://artifacts.apis.io/sharetribe/hosts/sharetribe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharetribe-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharetribe/vendors/sharetribe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sharetribe-vendors.yml
- group: build
  href: https://artifacts.apis.io/sharetribe/packages/sharetribe-packages.yml
  title: ''
  type: SDKs
  url: packages/sharetribe-packages.yml
- group: build
  href: https://artifacts.apis.io/sharetribe/packages/sharetribe-packages.yml
  title: ''
  type: Packages
  url: packages/sharetribe-packages.yml
- group: start
  title: ''
  type: Login
  url: https://console.sharetribe.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.sharetribe.com/company/team/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sharetribe.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sharetribe.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sharetribe.com/docs/introduction/getting-started-with-web-template/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sharetribe
- group: auth
  href: https://artifacts.apis.io/sharetribe/security/sharetribe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharetribe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharetribe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sharetribe.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.sharetribe.com/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sharetribe.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.sharetribe.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sharetribe.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.sharetribe.com/help-center/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sharetribe.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.sharetribe.com/roadmap/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://community.sharetribe.com/api/mcp
  - status: 200
    url: https://sharetribe.com/
  reason: partner-login
  state: gated
created: '2026-11-16'
description: Sharetribe provides a no‑code marketplace platform that enables founders and businesses to launch, scale, and customize online marketplaces for rentals, services, products, and more. Their solution includes a flexible API‑first architecture, built‑in payment processing, customizable data schemas, and hosted cloud infrastructure, allowing users to create unique marketplace experiences without extensive coding. Sharetribe aims to democratize platform ownership and supports a wide range of marketplace types, from peer‑to‑peer rentals to B2B product exchanges.
image: https://www.sharetribe.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at sharetribe.mcp.kapa.ai.
  name: Sharetribe MCP Server
  slug: sharetribe-mcp-yml
modified: '2026-11-16'
name: Sharetribe
nav: Providers
network: true
overview: 'Sharetribe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, No-Code, API-First, Software-as-a-Service, and E-Commerce.


  Sharetribe''s developer surface includes CLI, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Sharetribe Plans Pricing
  plan_count: 2
  slug: sharetribe-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Sharetribe Rate Limits
  slug: sharetribe-rate-limits
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 36.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 60.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sharetribe Domain Security
  slug: sharetribe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sharetribe
tags:
- Marketplace
- No-Code
- API-First
- Software-as-a-Service
- E-Commerce
website: https://sharetribe.com/
---
