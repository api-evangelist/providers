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
- description: API documentation is provided via the Help portal.
  name: XTIUM API
  slug: xtium-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://xtium.com/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/atsg/well-known/atsg-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atsg-status-security.txt
- group: agent
  href: https://artifacts.apis.io/atsg/well-known/atsg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atsg-well-known.yml
- group: other
  href: https://artifacts.apis.io/atsg/hosts/atsg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atsg-hosts.yml
- group: other
  href: https://artifacts.apis.io/atsg/vendors/atsg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atsg-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xtium.com/
- group: company
  title: ''
  type: Newsroom
  url: https://xtium.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.xtium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xtium
- group: auth
  href: https://artifacts.apis.io/atsg/security/atsg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atsg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xtium.com
coverage:
  checked: 2026-09-26
  detail: Help portal renders documentation via JavaScript, no machine‑readable OpenAPI found.
  evidence:
  - status: 200
    url: https://help.xtium.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: XTIUM provides managed IT solutions, AI services, and cloud infrastructure for enterprises. Their offerings include AI readiness assessments, managed detection and response, desktop-as-a-service, and secure networking. The company emphasizes secure, scalable solutions across healthcare, finance, retail, and education sectors, positioning itself as a trusted partner for digital transformation.
image: https://xtium.com/hubfs/XTIUM-featured-logo.jpg
layout: provider
modified: '2026-10-06'
name: XTIUM
nav: Providers
network: true
overview: 'XTIUM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Managed IT, AI Services, Cloud Infrastructure, and Security.


  XTIUM''s developer surface includes documentation and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 11.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 28.6
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atsg/atsg-2026-10-11T100751.png
security:
- kind: domain-security
  name: XTIUM Domain Security
  slug: atsg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atsg
tags:
- Managed IT
- AI Services
- Cloud Infrastructure
- Security
website: https://xtium.com
---
