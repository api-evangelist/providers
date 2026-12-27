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
    mcp_server: false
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) provides AI agents access to Rankd ASO data.
  name: Rankd MCP
  slug: rankd-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rankd-dev/llms/rankd-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankd-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankd-dev/well-known/rankd-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankd-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankd-dev/hosts/rankd-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankd-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankd-dev/vendors/rankd-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankd-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankd.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankd.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://rankd.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://rankd.dev/docs/mcp
- group: auth
  href: https://artifacts.apis.io/rankd-dev/security/rankd-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankd-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankd.dev/
coverage:
  checked: '2026-11-22'
  detail: MCP endpoint requires authentication and returns 401, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.rankd.dev/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Rankd provides an App Store Optimization (ASO) platform that helps mobile app developers improve visibility, discover winning keywords, track rankings across 40+ countries, and analyze metadata. The service offers daily rank updates, competitor insights, and health scores to optimize app listings and drive more downloads.
layout: provider
modified: '2026-11-22'
name: Rankd
nav: Providers
network: true
overview: 'Rankd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ASO, Mobile App, Marketing, SEO, and Developer Tools.


  Rankd''s developer surface includes documentation and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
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
  name: Rankd Domain Security
  slug: rankd-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rankd-dev
tags:
- ASO
- Mobile App
- Marketing
- SEO
- Developer Tools
website: https://rankd.dev/
---
