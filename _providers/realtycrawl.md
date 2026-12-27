---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified real estate API providing source‑linked listings and observations.
  name: RealtyCrawl API
  slug: realtycrawl-api
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realtycrawl.dev/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realtycrawl.dev/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/realtycrawl/plans/realtycrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realtycrawl-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/realtycrawl/cli/realtycrawl-cli.yml
  title: ''
  type: CLI
  url: cli/realtycrawl-cli.yml
- group: design
  href: https://artifacts.apis.io/realtycrawl/conventions/realtycrawl-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/realtycrawl-conventions.yml
- group: design
  href: https://artifacts.apis.io/realtycrawl/conventions/realtycrawl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/realtycrawl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/realtycrawl/authentication/realtycrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realtycrawl-authentication.yml
- group: design
  href: https://artifacts.apis.io/realtycrawl/conformance/realtycrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realtycrawl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realtycrawl/llms/realtycrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realtycrawl-llms.txt
- group: other
  href: https://artifacts.apis.io/realtycrawl/a2a/realtycrawl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/realtycrawl-a2a.yml
- group: agent
  href: https://artifacts.apis.io/realtycrawl/mcp/realtycrawl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/realtycrawl-mcp.yml
- group: other
  href: https://artifacts.apis.io/realtycrawl/hosts/realtycrawl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realtycrawl-hosts.yml
- group: other
  href: https://artifacts.apis.io/realtycrawl/vendors/realtycrawl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realtycrawl-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://realtycrawl.dev/status
- group: company
  title: ''
  type: Newsroom
  url: https://realtycrawl.dev/platforms/vrbo/stays/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realtycrawl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://realtycrawl.dev/solutions/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://realtycrawl.dev/changelog
- group: auth
  href: https://artifacts.apis.io/realtycrawl/security/realtycrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtycrawl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realtycrawl.dev
- group: docs
  title: ''
  type: Documentation
  url: https://realtycrawl.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://realtycrawl.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://realtycrawl.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://realtycrawl.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://realtycrawl.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://realtycrawl.dev/auth/register
created: '2026-11-08'
description: RealtyCrawl offers a unified real‑estate data API that aggregates listings, property observations, source provenance, pricing, and unit details from over 200 sources such as Zillow, Redfin, Realtor.com, Rightmove, and idealista. The platform provides clear coverage metrics, pagination, error handling, and AI‑ready integrations, enabling developers to build search, valuation, and monitoring applications with transparent source evidence and explicit data‑call budgeting.
image: https://realtycrawl.dev/images/realtycrawl-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at realtycrawl.dev.
  name: RealtyCrawl MCP Server
  slug: realtycrawl-mcp-yml
modified: '2026-11-08'
name: RealtyCrawl
nav: Providers
network: true
overview: 'RealtyCrawl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data, Listings, Aggregation, and Company.


  RealtyCrawl''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: RealtyCrawl Plans Pricing
  plan_count: 4
  slug: realtycrawl-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 27.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 40.7
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RealtyCrawl Authentication
  slug: realtycrawl-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RealtyCrawl Domain Security
  slug: realtycrawl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: realtycrawl
tags:
- Real Estate
- Data
- Listings
- Aggregation
- Company
website: https://realtycrawl.dev
---
