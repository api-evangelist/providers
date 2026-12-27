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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search and analyze classic car auction results and classifieds.
  name: Old Cars Data API
  slug: old-cars-data-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/oldcarsdata-com/rules/oldcarsdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oldcarsdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oldcarsdata-com/vocabulary/oldcarsdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oldcarsdata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oldcarsdata-com/conventions/oldcarsdata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oldcarsdata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/oldcarsdata-com/conformance/oldcarsdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oldcarsdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oldcarsdata-com/llms/oldcarsdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oldcarsdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oldcarsdata-com/a2a/oldcarsdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oldcarsdata-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/oldcarsdata-com/well-known/oldcarsdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oldcarsdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oldcarsdata-com/hosts/oldcarsdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oldcarsdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oldcarsdata-com/vendors/oldcarsdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oldcarsdata-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://oldcarsdata.com/support
- group: start
  title: ''
  type: Login
  url: https://oldcarsdata.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: operate
  title: ''
  type: ChangeLog
  url: https://oldcarsdata.com/changelog
- group: auth
  href: https://artifacts.apis.io/oldcarsdata-com/security/oldcarsdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oldcarsdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oldcarsdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://oldcarsdata.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://oldcarsdata.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api.oldcarsdata.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://oldcarsdata.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oldcarsdata.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oldcarsdata.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oldcarsdata.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.oldcarsdata.com/openapi.json
  - status: null
    url: https://docs.oldcarsdata.com/mcp
  - status: 401
    url: https://api.oldcarsdata.com/mcp
  - status: 200
    url: https://oldcarsdata.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Old Cars Data provides a Classic Car Auctions and Classifieds API that aggregates auction results, live bidding data, and classified inventory from over 20 auction houses. The service offers REST endpoints for querying sold auctions, live auctions, bid trails, market statistics, and vehicle makes and models. It includes a free tier with an API key, webhooks for real‑time auction events, and documentation for developers. The platform aims to simplify integration of classic car market data for apps, analysts, and enthusiasts.
layout: provider
modified: '2026-11-19'
name: Old Cars Data
nav: Providers
network: true
overview: 'Old Cars Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Classic Cars, Auctions, Data API, Automotive, and Marketplace.


  The Old Cars Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Old Cars Data''s developer surface includes support, changelog, documentation, getting-started guide, API reference, pricing, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Old Cars Data API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: oldcarsdata-com-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Old Cars Data Domain Security
  slug: oldcarsdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oldcarsdata-com
tags:
- Classic Cars
- Auctions
- Data API
- Automotive
- Marketplace
website: https://oldcarsdata.com/
---
