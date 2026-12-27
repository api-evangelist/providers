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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SpecMCP provides AI tool integration and compliance checking APIs as documented in their help center.
  name: SpecMCP API
  slug: specmcp-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/specmcp-com/authentication/specmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/specmcp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/specmcp-com/llms/specmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/specmcp-com/well-known/specmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/specmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/specmcp-com/hosts/specmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/specmcp-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://specmcp.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.specmcp.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.specmcp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.specmcp.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.specmcp.com/docs/get-started/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.specmcp.com/
- group: auth
  href: https://artifacts.apis.io/specmcp-com/security/specmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://specmcp.com/
created: '2026-11-25'
description: 'specmcp-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-25'
name: specmcp-com
nav: Providers
network: true
overview: 'specmcp-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include gematik.


  specmcp-com''s developer surface includes authentication, sandbox, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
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
  name: specmcp-com Authentication
  slug: specmcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: specmcp-com Domain Security
  slug: specmcp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: specmcp-com
tags:
- gematik
website: https://specmcp.com/
---
