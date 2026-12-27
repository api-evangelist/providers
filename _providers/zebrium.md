---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.zebrium.com/'', ''status'': 301, ''note'': ''declared website redirects to https://sciencelogic.com/platform/skylar-advisor — a different registrable domain (zebrium.com -> sciencelogic.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: ScienceLogic
  type: ParentCompany
  url: https://apis.io/providers/sciencelogic/
- group: company
  title: ''
  type: Website
  url: https://www.zebrium.com/
- group: other
  title: ''
  type: Acquirer
  url: https://sciencelogic.com/automated-root-cause-analysis
- group: auth
  href: https://artifacts.apis.io/zebrium/security/zebrium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zebrium-domain-security.yml
created: '2026-07-17'
description: 'Zebrium was an AIOps startup that used unsupervised machine learning to automatically detect anomalies and surface root cause from log data, correlating logs and metrics into plain-language incident summaries without manual rules or training. Backed by Accel, the company was acquired by ScienceLogic in 2022 and its technology folded into the ScienceLogic AIOps / SL1 platform (now surfaced as Skylar). The independent zebrium.com developer/API surface has been retired: the domain 301-redirects to sciencelogic.com and no standalone Zebrium API, documentation, or specification remains publicly discoverable. This profile is retained as a network lead recording the acquisition and the residual domain footprint.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zebrium.png
layout: provider
modified: '2026-07-21'
name: Zebrium
nav: Providers
network: true
overview: Zebrium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AIOps, Machine Learning, and Log Management.
random_paper: 6
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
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
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zebrium/zebrium-2026-09-02T171517.png
security:
- kind: domain-security
  name: Zebrium Domain Security
  slug: zebrium-domain-security
  summary_line: TLSv1.2 · DMARC
slug: zebrium
tags:
- Company
- Artificial Intelligence
- AIOps
- Machine Learning
- Log Management
- Observability
- Anomaly Detection
- Root Cause Analysis
- Acquired
website: https://www.zebrium.com/
---
