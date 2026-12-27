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
  href: https://artifacts.apis.io/appmagics/hosts/appmagics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appmagics-hosts.yml
- group: other
  href: https://artifacts.apis.io/appmagics/vendors/appmagics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appmagics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appmagics/security/appmagics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appmagics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/appmagics
coverage:
  checked: 2026-09-25
  detail: The provider's website (https://appmagic.rocks) serves only a JavaScript-rendered page with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://appmagic.rocks
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Appmagics is a data‑driven technology company that provides a platform for aggregating, analyzing, and visualizing business intelligence across multiple data sources. Founded to help enterprises unlock insights from disparate datasets, Appmagics offers tools for data integration, real‑time analytics, and customizable dashboards. The company targets sectors such as finance, retail, and healthcare, aiming to streamline decision‑making processes through a unified analytics environment. While currently listed in the API Evangelist harvest backlog, Appmagics is positioned to expand its API offerings to enable developers to embed its analytics capabilities into third‑party applications.
layout: provider
modified: '2026-09-25'
name: Appmagics
nav: Providers
network: true
overview: Appmagics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Analytics, Business Intelligence, Platform, and Enterprise.
random_paper: 29
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appmagics/appmagics-2026-10-11T100012.png
security:
- kind: domain-security
  name: Appmagics Domain Security
  slug: appmagics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: appmagics
tags:
- Data
- Analytics
- Business Intelligence
- Platform
- Enterprise
website: https://equityzen.com/company/appmagics
---
