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
  href: https://artifacts.apis.io/pulsedata/security/pulsedata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulsedata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulsedata.io/
- group: company
  title: ''
  type: About
  url: https://pulsedata.io/about-us
- group: operate
  title: ''
  type: Support
  url: https://pulsedata.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulsedata.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/pulsedata/privacy/pulsedata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pulsedata-privacy-policy.yml
created: '2026-07-17'
description: PulseData, Inc. is a healthcare artificial-intelligence company that applies machine learning and predictive analytics to chronic disease management, with a focus on chronic kidney disease. Its platform helps payers, providers, ACOs, and value-based care organizations identify at-risk patient populations, predict disease progression, and act by directing patients to targeted interventions and care programs. Named customers include Quest Diagnostics, US Renal Care, Vytalize, and HealthEdge. The company is SOC 2 Type II certified and was surfaced as a portfolio company of Bloomberg Beta. No public API, developer portal, SDKs, or machine-readable documentation were found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pulsedata.png
layout: provider
modified: '2026-07-20'
name: pulseData
nav: Providers
network: true
overview: 'pulseData is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Predictive Analytics.


  pulseData''s developer surface includes support and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pulsedata/pulsedata-2026-09-02T152323.png
security:
- kind: domain-security
  name: pulseData Domain Security
  slug: pulsedata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pulsedata
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Predictive Analytics
- Chronic Disease Management
- Value-Based Care
- Health Data
website: https://pulsedata.io/
---
