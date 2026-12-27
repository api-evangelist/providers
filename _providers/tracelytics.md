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
- group: other
  href: https://artifacts.apis.io/tracelytics/hosts/tracelytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tracelytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/tracelytics/vendors/tracelytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tracelytics-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appneta.com/
- group: other
  title: AppNeta
  type: ParentCompany
  url: https://apis.io/providers/appneta/
- group: company
  title: ''
  type: Website
  url: https://appneta.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tracelytics
- group: build
  href: https://artifacts.apis.io/tracelytics/packages/tracelytics-packages.yml
  title: ''
  type: Packages
  url: packages/tracelytics-packages.yml
- group: build
  href: https://artifacts.apis.io/tracelytics/packages/tracelytics-packages.yml
  title: ''
  type: SDKs
  url: packages/tracelytics-packages.yml
- group: auth
  href: https://artifacts.apis.io/tracelytics/security/tracelytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracelytics-domain-security.yml
coverage:
  checked: '2026-11-25'
  detail: tracelytics.com and its TraceView Data API host api.tracelytics.com no longer resolve in DNS; the product was absorbed by AppNeta (now Broadcom) and only the github.com/tracelytics org remains.
  evidence:
  - status: 0
    url: https://tracelytics.com
  - status: 0
    url: https://api.tracelytics.com
  - status: 200
    url: https://github.com/tracelytics
  reason: defunct
  state: none
created: '2026-07-17'
description: Tracelytics was a Boston/Providence application-tracing (APM) startup, backed by investors including Google Ventures, that built full-stack distributed tracing for web applications. AppNeta acquired Tracelytics in 2012 and the product became AppNeta TraceView; SolarWinds acquired TraceView in 2016, and AppNeta itself was acquired by Broadcom in 2021. The company no longer operates independently — the tracelytics.com domain no longer resolves and its TraceView Data API (api.tracelytics.com) is defunct — but its verified GitHub organization and first-party TraceView instrumentation packages remain published on RubyGems and npm.
image: https://avatars.githubusercontent.com/u/371101?v=4
layout: provider
modified: '2026-11-25'
name: Tracelytics
nav: Providers
network: true
overview: 'Tracelytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Application Performance Monitoring, Tracing, and Observability.


  Tracelytics'' developer surface includes documentation and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tracelytics/tracelytics-2026-09-02T164028.png
security:
- kind: domain-security
  name: Tracelytics Domain Security
  slug: tracelytics-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tracelytics
tags:
- Company
- Developer Tools
- Application Performance Monitoring
- Tracing
- Observability
- Acquired
website: https://appneta.com
---
