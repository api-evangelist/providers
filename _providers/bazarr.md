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
- description: Bazarr provides subtitle management integration via its web UI and documented endpoints.
  name: Bazarr API
  slug: bazarr-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bazarr/hosts/bazarr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bazarr-hosts.yml
- group: other
  href: https://artifacts.apis.io/bazarr/vendors/bazarr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bazarr-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/bazarr/bazarr.github.io/releases/latest/download/bazarr.zip
- group: start
  title: ''
  type: GettingStarted
  url: http://wiki.bazarr.media/Getting-Started/First-time-installation-configuration/
- group: auth
  href: https://artifacts.apis.io/bazarr/security/bazarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bazarr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bazarr.media/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.bazarr.media/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/bazarr
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/morpheus65535/bazarr
created: '2026-10-28'
description: Bazarr is an open-source companion application for Sonarr and Radarr that automates subtitle management. It searches for missing subtitles, downloads them in the desired language, and can upgrade existing subtitles automatically. Available for Linux, Windows, and macOS, Bazarr runs from Python sources, Docker containers, or as a service, offering automatic updates and extensive configuration options. The project includes a web-based UI, Discord community, and extensive documentation to help users integrate subtitle handling into their media workflows.
image: http://www.bazarr.media/assets/img/banner.png
layout: provider
modified: '2026-10-28'
name: Bazarr
nav: Providers
network: true
overview: 'Bazarr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Subtitle, Media, Open Source, Automation, and Docker.


  Bazarr''s developer surface includes changelog, getting-started guide, documentation, support, and 5 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bazarr/bazarr-2026-11-03T121600.png
security:
- kind: domain-security
  name: Bazarr Domain Security
  slug: bazarr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bazarr
tags:
- Subtitle
- Media
- Open Source
- Automation
- Docker
- Company
website: https://www.bazarr.media/
---
