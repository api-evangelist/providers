---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 8.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Reeling Agentic Access
  operation_count: 1
  slug: reeling-app-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: API for publishing and managing content across social platforms.
  name: Reeling Developer API
  slug: reeling-developer-api
artifact_total: 8
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://reeling.app/developers/mcp
- group: agent
  href: https://artifacts.apis.io/reeling-app/agentic-access/reeling-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reeling-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reeling-app/rate-limits/reeling-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reeling-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reeling-app/plans/reeling-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reeling-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reeling-app/rules/reeling-app-rules.yml
  title: ''
  type: Spectral
  url: rules/reeling-app-rules.yml
- group: auth
  href: https://artifacts.apis.io/reeling-app/authentication/reeling-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reeling-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/reeling-app/errors/reeling-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reeling-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reeling-app/conformance/reeling-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reeling-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reeling-app/llms/reeling-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reeling-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/reeling-app/mcp/reeling-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reeling-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reeling-app/well-known/reeling-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reeling-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/reeling-app/hosts/reeling-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reeling-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/reeling-app/vendors/reeling-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reeling-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reeling-app/security/reeling-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reeling-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reeling.app
- group: docs
  title: ''
  type: Documentation
  url: https://reeling.app/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reeling.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.reeling.app/api/v1/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://reeling.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://reeling.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reeling.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reeling.app/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/reeling/workspace
created: '2026-11-16'
description: Reeling is an AI‑powered social publishing workspace that lets teams schedule posts and create video ads across 15 social networks from a single interface. It offers a REST API and official MCP with Creator and Agency plans, enabling bulk calendar management, channel‑specific permissions, and automated content preparation. The platform integrates with popular AI tools like Claude, Cursor, and OpenClaw, and provides plugins for various services, aiming to streamline multi‑channel publishing workflows for developers and marketers alike.
image: https://reeling.app/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.reeling.app.
  name: Reeling MCP Server
  slug: reeling-app-mcp-yml
modified: '2026-11-16'
name: Reeling
nav: Providers
network: true
overview: 'Reeling is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Scheduling, AI Content Generation, Multi-Channel Publishing, Developer Tools, and Creator Tools.


  The Reeling catalog on APIs.io includes 1 Spectral governance ruleset.


  Reeling''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Reeling Plans Pricing
  plan_count: 3
  slug: reeling-app-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Reeling Rate Limits
  slug: reeling-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Reeling API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: reeling-app-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reeling Authentication
  slug: reeling-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Reeling Domain Security
  slug: reeling-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reeling-app
tags:
- Video Scheduling
- AI Content Generation
- Multi-Channel Publishing
- Developer Tools
- Creator Tools
website: https://reeling.app
---
