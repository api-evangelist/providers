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
  href: https://artifacts.apis.io/dataai/security/dataai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.data.ai
- group: company
  title: ''
  type: Website
  url: https://www.data.ai/account/login/
created: '2026-07-17'
description: Data.ai (founded as App Annie in 2010, rebranded to data.ai in 2022) was a mobile app market-data and analytics provider, offering estimates of app downloads, revenue, usage, and competitive market intelligence across the iOS App Store and Google Play for publishers, brands, and investors. The company historically exposed a market-data API (api.data.ai) for programmatic access to app performance and store intelligence. Data.ai was acquired by Sensor Tower in 2024 and now operates as a Sensor Tower company; its standalone site is a gated login and the former public API host serves a default page, so its independent API surface has been consolidated into Sensor Tower and effectively retired. Surfaced in the API Evangelist network as an ivp portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dataai.png
layout: provider
modified: '2026-07-18'
name: Data.ai
nav: Providers
network: true
overview: Data.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Mobile, App Store, and Market Data.
random_paper: 12
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.21
  coverage:
    artifact_dirs: 2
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
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Data.ai Domain Security
  slug: dataai-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: dataai
tags:
- Company
- Analytics
- Mobile
- App Store
- Market Data
- Business Intelligence
- App Analytics
- Market Intelligence
- Data
website: https://www.data.ai
---
