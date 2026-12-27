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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sidecar-health/security/sidecar-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidecar-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sidecarhealth.com
- group: company
  title: ''
  type: Blog
  url: https://sidecarhealth.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sidecarhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sidecarhealth.com/legal/privacy-statements
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sidecarhealth.com/legal/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.sidecarhealth.com/login
- group: agent
  href: https://artifacts.apis.io/sidecar-health/well-known/sidecar-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sidecar-health-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/sidecar-health/terms/sidecar-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sidecar-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sidecar-health/privacy/sidecar-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sidecar-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sidecar-health/compliance/sidecar-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sidecar-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/sidecar-health/eligibility/sidecar-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sidecar-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sidecar-health/ai-preferences/sidecar-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sidecar-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sidecar-health/data-license/sidecar-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sidecar-health-data-license.yml
created: '2026-07-17'
description: Sidecar Health is a health insurance company founded in 2018 by Patrick Quigley and Veronica Osetinsky and headquartered in Columbus, Ohio. It was built to bring transparency to healthcare pricing, letting members see upfront cash prices for care and share in the savings. After launching with supplemental coverage for individuals, Sidecar established its own insurance carrier in 2021 and today serves large employers with ACA-compliant major medical plans, offered both fully insured and as administrative-services-only (ASO) for self-funded employers. It covers members in 46 states across partners in 50 industries. Sidecar Health operates member, provider, broker, and employer web portals plus a mobile app, but publishes no public developer API, OpenAPI, or partner-integration documentation; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sidecar-health.png
layout: provider
modified: '2026-08-08'
name: Sidecar Health
nav: Providers
network: true
overview: 'Sidecar Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Healthcare, Insurance, and Employer Benefits.


  Sidecar Health''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sidecar-health/sidecar-health-2026-09-02T155348.png
security:
- kind: domain-security
  name: Sidecar Health Domain Security
  slug: sidecar-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Sidecar Health Trust Center
  slug: sidecar-health-trust-center
  summary_line: trust center published
slug: sidecar-health
tags:
- Company
- Health Insurance
- Healthcare
- Insurance
- Employer Benefits
- ACA
- Health Plans
- Price Transparency
website: https://sidecarhealth.com
---
