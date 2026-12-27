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
  href: https://artifacts.apis.io/scoredata/security/scoredata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoredata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoredata.com
created: '2026-07-17'
description: ScoreData Corporation is a Palo Alto based predictive-analytics and AI/ML platform company founded in 2014 by Danny Yang, Vas Bhandarkar, Mudit Chandra and Prasanta Behera. Its flagship ScoreFast platform, paired with iMaaS (intelligent Models as a Service), lets cross-functional AI teams develop, deploy, monitor, manage and govern machine-learning models in production across Banking, Insurance and Healthcare. ScoreFast uses patented dynamic machine learning that learns continuously, removing the need to manually regenerate predictive models, and its applications can be deployed across in-store, mobile, web, kiosk, chatbot and cloud contact-center touchpoints. ScoreData is backed by 500 Global and is tracked in the API Evangelist network as a portfolio-lead company awaiting a public developer/API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scoredata.png
layout: provider
modified: '2026-07-21'
name: ScoreData
nav: Providers
network: true
overview: ScoreData is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Predictive Analytics, and Data Science.
random_paper: 30
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 16.6
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.47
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
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scoredata/scoredata-2026-10-11T193829.png
security:
- kind: domain-security
  name: ScoreData Domain Security
  slug: scoredata-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scoredata
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Predictive Analytics
- Data Science
- MLOps
- Financial Services
- Insurance
- Healthcare
website: https://scoredata.com
---
