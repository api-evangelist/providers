---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.tidemark.com'', ''status'': 301, ''note'': ''declared website redirects to https://insightsoftware.com/tidemark/ — a different registrable domain (tidemark.com -> insightsoftware.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/tidemark/security/tidemark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidemark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tidemark.com
created: '2026-07-17'
description: Tidemark is enterprise financial and operational planning software for continuous, extended, and driver-based planning. It provides scenario ("what-if") modeling, workflow and approvals, and real-time data integration across 140+ ERP and EPM systems for budgeting, forecasting, and strategic planning. Founded as a venture-backed cloud analytics and enterprise performance management (EPM) company and counted among the Andreessen Horowitz (a16z) portfolio, Tidemark was later acquired and is now offered as a product within the insightsoftware family. It has no publicly documented API, SDK, or developer portal; integration is delivered through pre-built ERP/EPM connectors rather than a public developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tidemark.png
layout: provider
modified: '2026-07-21'
name: Tidemark
nav: Providers
network: true
overview: Tidemark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Performance Management, Financial Planning, Budgeting and Forecasting, and Analytics.
random_paper: 9
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tidemark/tidemark-2026-10-11T130937.png
security:
- kind: domain-security
  name: Tidemark Domain Security
  slug: tidemark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tidemark
tags:
- Company
- Enterprise Performance Management
- Financial Planning
- Budgeting and Forecasting
- Analytics
- Planning Software
- a16z Portfolio
website: https://www.tidemark.com
---
