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
- description: API for managing music collections, as documented in the Lidarr API Docs.
  name: Lidarr API
  slug: lidarr-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/lidarr/conformance/lidarr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lidarr-conformance.yml
- group: other
  href: https://artifacts.apis.io/lidarr/hosts/lidarr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lidarr-hosts.yml
- group: other
  href: https://artifacts.apis.io/lidarr/vendors/lidarr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lidarr-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lidarr.audio/
- group: auth
  href: https://artifacts.apis.io/lidarr/security/lidarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lidarr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lidarr.audio/
- group: docs
  title: ''
  type: Documentation
  url: https://lidarr.audio/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lidarr.audio/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://lidarr.audio/#download
- group: operate
  title: ''
  type: Support
  url: https://lidarr.audio/#support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lidarr/Lidarr
created: '2026-10-28'
description: Lidarr is an open-source music collection manager that automates the downloading, organization, and tagging of music files. It monitors your favorite artists and releases, integrates with download clients, and ensures metadata is correctly applied, providing a convenient way to keep your music library up to date.
layout: provider
modified: '2026-10-28'
name: Lidarr
nav: Providers
network: true
overview: 'Lidarr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Media, Automation, Open Source, and Download-Manager.


  Lidarr''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 19.0
  previous_composite: 8.4
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lidarr/lidarr-2026-11-03T134852.png
security:
- kind: domain-security
  name: Lidarr Domain Security
  slug: lidarr-domain-security
  summary_line: TLSv1.3
slug: lidarr
tags:
- Music
- Media
- Automation
- Open Source
- Download-Manager
website: https://lidarr.audio/
---
