---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Proxy302 open API v3 reference covering authentication, purchases, assets, traffic, renewal, IP whitelists and session reset.
  name: Proxy302 API
  slug: proxy302-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/proxy302/plans/proxy302-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxy302-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proxy302/changelog/proxy302-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proxy302-changelog.yml
- group: auth
  href: https://artifacts.apis.io/proxy302/authentication/proxy302-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxy302-authentication.yml
- group: agent
  href: https://artifacts.apis.io/proxy302/llms/proxy302-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxy302-llms.txt
- group: agent
  href: https://artifacts.apis.io/proxy302/mcp/proxy302-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxy302-mcp.yml
- group: other
  href: https://artifacts.apis.io/proxy302/hosts/proxy302-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxy302-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxy302/vendors/proxy302-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxy302-vendors.yml
- group: build
  href: https://artifacts.apis.io/proxy302/packages/proxy302-packages.yml
  title: ''
  type: SDKs
  url: packages/proxy302-packages.yml
- group: build
  href: https://artifacts.apis.io/proxy302/packages/proxy302-packages.yml
  title: ''
  type: Packages
  url: packages/proxy302-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://proxy302.com/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://proxy302.com/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proxy302
- group: auth
  href: https://artifacts.apis.io/proxy302/security/proxy302-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxy302-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxy302.com/
- group: docs
  title: ''
  type: Documentation
  url: https://proxy302.com/developer-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://proxy302.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxy302.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxy302.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://proxy302.com/register/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://proxy302.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Proxy302 provides residential, static residential ISP and datacenter proxy routes via a public REST API. Users can obtain rotating or dedicated IPs, select HTTP or SOCKS5 protocols, and integrate the service into browser extensions, desktop tools, mobile apps, or API workflows. The platform offers transparent pricing per GB or per IP lease, supports multiple languages, and operates globally across 195+ countries.
image: https://proxy302.com/brand/og/proxy302-route-map.jpg?v=4475fb5f
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.proxy302.com requiring an API key.
  name: Proxy302 MCP Server
  slug: proxy302-mcp-yml
modified: '2026-12-05'
name: Proxy302
nav: Providers
network: true
overview: 'Proxy302 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Proxy, Residential, ISP, and Data Center.


  Proxy302''s developer surface includes changelog, authentication, support, getting-started guide, documentation, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Proxy302 Plans Pricing
  plan_count: 7
  slug: proxy302-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    mcp: unknown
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
  name: Proxy302 Authentication
  slug: proxy302-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Proxy302 Domain Security
  slug: proxy302-domain-security
  summary_line: TLSv1.3 · DMARC
slug: proxy302
tags:
- Proxy
- Residential
- ISP
- Data Center
website: https://proxy302.com/
---
