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
- description: The Halo Connect Partner API is the read-only REST integration surface of the Halo Connect tire-management portal. Partners and fleet platforms authenticate with HTTP Basic credentials and pull vehicl
  name: Halo Connect Partner API
  slug: halo-connect-partner-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aperiatechnologies/security/aperiatechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aperiatechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aperiatech.com
- group: docs
  title: ''
  type: Documentation
  url: https://aperiatech.com/company/
- group: operate
  title: ''
  type: Support
  url: https://support.aperiatech.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://aperiatech.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aperiatech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aperiatech.com/master_terms
- group: company
  title: ''
  type: Careers
  url: https://aperiatech.com/careers
- group: docs
  title: ''
  type: Documentation
  url: https://support.aperiatech.com/help-center.md
- group: docs
  title: ''
  type: APIReference
  url: https://aperiatech.com/wp-content/uploads/2024/03/Halo-Connect-API-Documentation-v0.6.pdf
- group: commercial
  href: https://artifacts.apis.io/aperiatechnologies/terms/aperiatechnologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aperiatechnologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aperiatechnologies/privacy/aperiatechnologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aperiatechnologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aperiatechnologies/eligibility/aperiatechnologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aperiatechnologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aperiatechnologies/data-license/aperiatechnologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aperiatechnologies-data-license.yml
created: '2026-09-25'
description: Aperiatechnologies (operating as Aperia) provides automatic tire inflation solutions for commercial truck fleets. Their Halo platform monitors and maintains optimal tire pressure, reducing roadside breakdowns, safety violations, and fuel costs. The company combines IoT sensors, cloud analytics, and real‑time alerts to improve fleet safety and efficiency across North America.
layout: provider
modified: '2026-09-25'
name: Aperiatechnologies
nav: Providers
network: true
overview: 'Aperiatechnologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Fleet Management, Tire Inflation, Transportation, and Safety.


  Aperiatechnologies'' developer surface includes documentation, support, engineering blog, API reference, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aperiatechnologies/aperiatechnologies-2026-10-11T095923.png
security:
- kind: domain-security
  name: Aperiatechnologies Domain Security
  slug: aperiatechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aperiatechnologies
tags:
- IoT
- Fleet Management
- Tire Inflation
- Transportation
- Safety
- Company
- Tire Management
- Telematics
- Trucking
- Automatic Tire Inflation
- Predictive Maintenance
- Connected Vehicles
website: https://aperiatech.com
---
