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
  href: https://artifacts.apis.io/wellframe/security/wellframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellframe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wellframe.com/
- group: operate
  title: ''
  type: Support
  url: https://support.wellframe.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wellframe.com/site-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wellframe.com/eula/
- group: commercial
  href: https://artifacts.apis.io/wellframe/terms/wellframe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellframe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellframe/privacy/wellframe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wellframe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wellframe/eligibility/wellframe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellframe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wellframe/data-license/wellframe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellframe-data-license.yml
created: '2026-07-17'
description: Wellframe is a digital health management and member engagement company, now part of HealthEdge, serving health plans and payers. Its platform combines care management, member engagement, and advocacy tooling to help health plans build trusted relationships with members through a mobile app and a clinician-facing dashboard. Wellframe does not publish a public developer API, developer portal, or SDKs; its integrations are delivered as part of enterprise health-plan implementations rather than a self-serve API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wellframe.png
layout: provider
modified: '2026-07-21'
name: Wellframe
nav: Providers
network: true
overview: 'Wellframe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Care Management, and Member Engagement.


  Wellframe''s developer surface includes support and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wellframe/wellframe-2026-09-02T170618.png
security:
- kind: domain-security
  name: Wellframe Domain Security
  slug: wellframe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wellframe
tags:
- Company
- Healthcare
- Digital Health
- Care Management
- Member Engagement
- Health Plans
- Payers
website: https://www.wellframe.com/
---
