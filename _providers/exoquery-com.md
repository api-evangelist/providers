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
- description: API reference for ExoQuery providing data query capabilities.
  name: ExoQuery API
  slug: exoquery-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/exoquery-com/llms/exoquery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exoquery-com-llms.txt
- group: other
  href: https://artifacts.apis.io/exoquery-com/hosts/exoquery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exoquery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exoquery-com/vendors/exoquery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exoquery-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exoquery.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exoquery.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://exoquery.com/docs
- group: company
  title: ''
  type: Blog
  url: https://exoquery.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://exoquery.io/docs/01-getting-started/01-introduction
- group: auth
  href: https://artifacts.apis.io/exoquery-com/security/exoquery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exoquery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exoquery.com/
coverage:
  checked: '2026-11-07'
  detail: Documentation is public but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://exoquery.com/docs/08-reference/02-api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: 'exoquery-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-07'
name: ExoQuery
nav: Providers
network: true
overview: 'ExoQuery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kotlin, SQL library, Query composition, JDBC, and R2DBC.


  ExoQuery''s developer surface includes documentation, engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: ExoQuery Domain Security
  slug: exoquery-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: exoquery-com
tags:
- Kotlin
- SQL library
- Query composition
- JDBC
- R2DBC
- Android
- Native
website: https://exoquery.com/
---
