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
- description: Hosted AI business intelligence SaaS. No public REST/HTTP API is published; the only machine-consumable artifact is an llms.txt content index.
  name: Fennix
  slug: fennix
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fennix-ai-business-intelligence-amp-analytics-platform/security/fennix-ai-business-intelligence-amp-analytics-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fennix-ai-business-intelligence-amp-analytics-platform-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fennix.ai/blog
created: '2026-09-17'
description: Fennix is an AI business intelligence and decision-intelligence platform that unifies databases, documents, and social/marketing data into one AI layer, letting teams ask questions in plain language (English, French, or Arabic) and receive governed, traceable answers with live charts, dashboards, sentiment analysis, anomaly detection, and forecasting instead of building dashboards or writing SQL.
layout: provider
modified: '2026-10-06'
name: Fennix - AI Business Intelligence & Analytics Platform
nav: Providers
network: true
overview: 'Fennix - AI Business Intelligence & Analytics Platform is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Decision Intelligence, Analytics, Natural Language Query, and Data Governance.


  Fennix - AI Business Intelligence & Analytics Platform''s developer surface includes engineering blog and 1 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 6.8
  provenance: null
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
screenshot: https://apis.io/screenshots/fennix-ai-business-intelligence-amp-analytics-platform/fennix-ai-business-intelligence-amp-analytics-platform-2026-10-11T184800.png
security:
- kind: domain-security
  name: Fennix - AI Business Intelligence & Analytics Platform Domain Security
  slug: fennix-ai-business-intelligence-amp-analytics-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fennix-ai-business-intelligence-amp-analytics-platform
tags:
- Business Intelligence
- Decision Intelligence
- Analytics
- Natural Language Query
- Data Governance
- Sentiment Analysis
- Forecasting
- Anomaly Detection
- MENA
---
