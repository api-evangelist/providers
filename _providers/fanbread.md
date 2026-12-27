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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fanbread/security/fanbread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanbread-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fanbread.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FanBread
created: '2026-07-17'
description: Fanbread is a defunct venture-backed company originally surfaced as a portfolio company of 500 Global and added to the API Evangelist network as an enrichment lead. Its primary domain fanbread.com no longer resolves to a live site — the HTTPS handshake fails and HTTP returns 410 Gone from a parking host — and no website, developer portal, documentation, API reference, or machine-readable API surface remains anywhere. The company's GitHub organization survives under the login FanBread but is now titled "Wild Sky Media FnB" and points at wildskymedia.com; its seven public repositories are forks and small front-end utilities with no first-party API artifacts and no activity since April 2020. This profile is retained as a historical record and a dead-domain marker, not as an active API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fanbread.png
layout: provider
modified: '2026-09-15'
name: Fanbread
nav: Providers
network: true
overview: Fanbread is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, 500 Global, and Media.
random_paper: 19
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fanbread Domain Security
  slug: fanbread-domain-security
  summary_line: TLSv1.3
slug: fanbread
tags:
- Company
- Defunct
- 500 Global
- Media
website: https://fanbread.com
---
