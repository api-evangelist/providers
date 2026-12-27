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
- group: company
  title: ''
  type: Website
  url: https://onsitedental.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onsitedental.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onsitedental.com/privacy
- group: auth
  href: https://artifacts.apis.io/onsitedental/security/onsitedental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsitedental-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onsitedental/terms/onsitedental-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onsitedental-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onsitedental/privacy/onsitedental-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onsitedental-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onsitedental/eligibility/onsitedental-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onsitedental-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onsitedental/data-license/onsitedental-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onsitedental-data-license.yml
created: '2026-07-17'
description: 'Onsite Dental is a mobile and on-site dental care provider that brings full-scope oral healthcare directly to employers and their employees at the workplace. It operates three delivery models: fixed-site practices built inside client buildings, mobile dental clinics deployed to larger corporate campuses, and pop-up practices set up temporarily in conference rooms or amenity centers. Services span cleanings, preventive and diagnostic care, and full treatment delivered by dentists, hygienists, and specialists, positioned as an employee benefit for large employers and their benefits consultants. Onsite Dental is a portfolio company of Norwest Venture Partners. As of this enrichment pass the company publishes no developer API, developer portal, documentation, or machine-readable API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onsitedental.png
layout: provider
modified: '2026-07-20'
name: Onsitedental
nav: Providers
network: true
overview: Onsitedental is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Employee Benefits, and Corporate Wellness.
random_paper: 10
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/onsitedental/onsitedental-2026-08-07T190412.png
security:
- kind: domain-security
  name: Onsitedental Domain Security
  slug: onsitedental-domain-security
  summary_line: TLSv1.3 · DMARC
slug: onsitedental
tags:
- Company
- Dental
- Healthcare
- Employee Benefits
- Corporate Wellness
- Oral Health
- Mobile Health
- Workplace Health
website: https://onsitedental.com
---
