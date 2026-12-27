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
- group: other
  href: https://artifacts.apis.io/dakelaser/hosts/dakelaser-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dakelaser-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dekalaser.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dekalaser.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/dakelaser/security/dakelaser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dakelaser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dekalaser.com
- group: commercial
  href: https://artifacts.apis.io/dakelaser/terms/dakelaser-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dakelaser-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dakelaser/privacy/dakelaser-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dakelaser-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dakelaser/eligibility/dakelaser-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dakelaser-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dakelaser/data-license/dakelaser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dakelaser-data-license.yml
created: '2026-10-22'
description: Dakelaser is an Italian medical laser technology company specializing in aesthetic and dermatological laser systems. Founded in 1981, it develops, manufactures, and sells a broad portfolio of laser devices for skin treatments, surgical procedures, and research. The company operates globally, offering products such as Exolight, HELIX, and SmartXide, and provides training and support through its DEKA Academy and DEKA Club.
layout: provider
modified: '2026-10-22'
name: Dakelaser
nav: Providers
network: true
overview: Dakelaser is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aesthetic Medicine, Medical Devices, Surgical Technology, and Women Health.
random_paper: 20
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dakelaser/dakelaser-2026-11-03T130028.png
security:
- kind: domain-security
  name: Dakelaser Domain Security
  slug: dakelaser-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: dakelaser
tags:
- Aesthetic Medicine
- Medical Devices
- Surgical Technology
- Women Health
website: https://dekalaser.com
---
