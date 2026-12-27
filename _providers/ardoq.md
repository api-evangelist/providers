---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Explore the comprehensive documentation for Ardoq developers. Learn how to use the Ardoq API and integrate with your systems.
  name: Ardoq API
  slug: ardoq-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/ardoq/well-known/ardoq-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ardoq-status-security.txt
- group: design
  href: https://artifacts.apis.io/ardoq/lifecycle/ardoq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ardoq-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ardoq/llms/ardoq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ardoq-llms.txt
- group: agent
  href: https://artifacts.apis.io/ardoq/mcp/ardoq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ardoq-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ardoq/well-known/ardoq-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ardoq-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ardoq/well-known/ardoq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ardoq-well-known.yml
- group: other
  href: https://artifacts.apis.io/ardoq/hosts/ardoq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ardoq-hosts.yml
- group: other
  href: https://artifacts.apis.io/ardoq/vendors/ardoq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ardoq-vendors.yml
- group: build
  href: https://artifacts.apis.io/ardoq/packages/ardoq-packages.yml
  title: ''
  type: SDKs
  url: packages/ardoq-packages.yml
- group: build
  href: https://artifacts.apis.io/ardoq/packages/ardoq-packages.yml
  title: ''
  type: Packages
  url: packages/ardoq-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ardoq.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.ardoq.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ardoq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ardoq.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ardoq.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.ardoq.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.ardoq.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ardoq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ardoq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ardoq
- group: auth
  href: https://artifacts.apis.io/ardoq/security/ardoq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ardoq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ardoq.com
- group: other
  href: https://artifacts.apis.io/ardoq/privacy/ardoq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ardoq-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Developer documentation is publicly accessible but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developer.ardoq.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Ardoq provides an intelligent enterprise architecture platform that streamlines IT portfolios, reduces technical debt, and manages risk through real-time insights and AI-enhanced modeling. The platform enables dynamic, data-driven architecture, integrates with numerous tools via APIs, and supports collaboration across people, processes, and technology.
image: https://www.ardoq.com/hubfs/00_Visuals%20(covers%2c%20logos%2c%20illustrations%2c%20etc)/Logos/Ardoq/RGB_Ardoq_Logo_Primary_Purple.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.ardoq.com.
  name: Ardoq MCP Server
  slug: ardoq-mcp-yml
modified: '2026-11-01'
name: Ardoq
nav: Providers
network: true
overview: 'Ardoq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise Architecture, Software-as-a-Service, Platform, and Integration.


  Ardoq''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Ardoq Plans Pricing
  plan_count: 0
  slug: ardoq-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Ardoq Rate Limits
  slug: ardoq-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 70.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ardoq/ardoq-2026-12-08T192808.png
security:
- kind: authentication
  name: Ardoq Authentication
  slug: ardoq-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ardoq Domain Security
  slug: ardoq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ardoq
tags:
- Enterprise Architecture
- Software-as-a-Service
- Platform
- Integration
website: https://www.ardoq.com
---
