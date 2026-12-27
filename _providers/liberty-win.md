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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Liberty.win, listed at https://liberty.win/api
  name: Liberty.win API
  slug: libertywin-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/liberty-win/hosts/liberty-win-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liberty-win-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liberty.win/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liberty.win/privacy
- group: start
  title: ''
  type: Login
  url: https://liberty.win/login
- group: auth
  href: https://artifacts.apis.io/liberty-win/security/liberty-win-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liberty-win-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liberty.win/
coverage:
  checked: '2026-11-15'
  detail: API documentation page exists but no machine-readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://liberty.win/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: 'liberty-win is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://liberty.win/static/og-default.png
layout: provider
modified: '2026-11-15'
name: Liberty.win
nav: Providers
network: true
overview: Liberty.win is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 22
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/liberty-win/liberty-win-2026-12-08T224550.png
security:
- kind: domain-security
  name: Liberty.win Domain Security
  slug: liberty-win-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liberty-win
tags:
- Company
website: https://liberty.win/
---
