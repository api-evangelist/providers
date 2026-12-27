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
  href: https://artifacts.apis.io/ponder/security/ponder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ponder-domain-security.yml
- group: build
  href: https://artifacts.apis.io/ponder/packages/ponder-packages.yml
  title: ''
  type: Packages
  url: packages/ponder-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ponder-org
- group: company
  title: ''
  type: Website
  url: https://ponder.io
created: '2026-07-17'
description: Ponder was a data-science software company founded by UC Berkeley RISELab researchers (Doris Lee, Devin Petersohn, and Prof. Aditya Parameswaran) to commercialize the popular open-source Python libraries Modin (a drop-in pandas replacement that scales dataframe workflows with a single line of code) and Lux (automated visualization and intelligent data discovery inside notebooks). Backed by Lightspeed Venture Partners, 8VC, Intel Capital, and The House Fund via a $7M seed in March 2022, Ponder was acquired by Snowflake in October 2023. The ponder.io domain is now parked and no longer serves a live product, developer portal, or API; the open-source libraries remain the durable public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ponder.png
layout: provider
modified: '2026-07-20'
name: Ponder
nav: Providers
network: true
overview: Ponder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Science, Data Frames, Analytics, and Python.
random_paper: 8
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.57
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 4.8
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ponder Domain Security
  slug: ponder-domain-security
  summary_line: DMARC
slug: ponder
tags:
- Company
- Data Science
- Data Frames
- Analytics
- Python
- Machine Learning
- Open Source
website: https://ponder.io
---
