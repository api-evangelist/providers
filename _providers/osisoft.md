---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.osisoft.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.aveva.com/en/products/aveva-pi-system/ — a different registrable domain (osisoft.com -> aveva.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: AVEVA
  type: ParentCompany
  url: https://apis.io/providers/aveva/
- group: auth
  href: https://artifacts.apis.io/osisoft/security/osisoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osisoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.osisoft.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aveva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aveva.com/
- group: operate
  title: ''
  type: Support
  url: https://community.aveva.com/
created: '2026-07-17'
description: OSIsoft was the enterprise software company behind the PI System, the operational data infrastructure used across manufacturing, energy, utilities, oil and gas, and other industrial sectors to collect, historize, contextualize, and visualize high-volume real-time sensor and control-system time-series data. Its developer surface centered on the PI Web API (a RESTful interface to the PI Data Archive and Asset Framework), AF SDK, and the PI Square developer community. OSIsoft was acquired by AVEVA in 2021; all osisoft.com and docs.osisoft.com properties now redirect to AVEVA, where the product ships as the AVEVA PI System. This profile is maintained as a historical/acquired-company record in the API Evangelist network, with developer resources pointing at the live AVEVA successor pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osisoft.png
layout: provider
modified: '2026-07-20'
name: OSIsoft
nav: Providers
network: true
overview: 'OSIsoft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Industrial, Operational Data, and Time Series.


  OSIsoft''s developer surface includes documentation, support, and 4 more developer resources.'
random_paper: 15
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
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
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
screenshot: https://apis.io/screenshots/osisoft/osisoft-2026-08-07T191017.png
security:
- kind: domain-security
  name: OSIsoft Domain Security
  slug: osisoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: osisoft
tags:
- Company
- Enterprise
- Industrial
- Operational Data
- Time Series
- Industrial IoT
- PI System
- Manufacturing
website: https://www.osisoft.com
---
