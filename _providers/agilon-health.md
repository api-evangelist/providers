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
  href: https://artifacts.apis.io/agilon-health/security/agilon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilon-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agilonhealth.com
- group: other
  title: ''
  type: Customers
  url: https://www.agilonhealth.com/our-physicians
- group: other
  title: ''
  type: Resources
  url: https://www.agilonhealth.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agilonhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agilonhealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agilon-health
- group: company
  title: ''
  type: Blog
  url: https://www.agilonhealth.com/news/feed/
- group: other
  href: https://artifacts.apis.io/agilon-health/privacy/agilon-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agilon-health-privacy-policy.yml
created: '2026-05-04'
description: Agilon Health is a healthcare services company that partners with primary care physicians to transform care for seniors through a value-based, total care model. The company supports physician groups with a platform that combines clinical, operational, and financial capabilities to manage Medicare populations. Agilon Health does not publish a public developer API portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agilon-health.png
layout: provider
modified: '2026-05-04'
name: Agilon Health
nav: Providers
network: true
overview: 'Agilon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Primary Care, Medicare, Value-Based Care, and Fortune 500.


  Agilon Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agilon-health/agilon-health-2026-06-20T170304.png
security:
- kind: domain-security
  name: Agilon Health Domain Security
  slug: agilon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agilon-health
tags:
- Healthcare
- Primary Care
- Medicare
- Value-Based Care
- Fortune 500
website: https://www.agilonhealth.com
---
