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
- group: other
  href: https://artifacts.apis.io/curefit/hosts/curefit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curefit-hosts.yml
- group: other
  href: https://artifacts.apis.io/curefit/vendors/curefit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curefit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.cult.fit/terms__cult.html
- group: operate
  title: ''
  type: Support
  url: https://support.cult.fit/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.cult.fit/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.cult.fit/privacy__cult.html
- group: company
  title: ''
  type: Blog
  url: https://blog.cult.fit/
- group: auth
  href: https://artifacts.apis.io/curefit/security/curefit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/curefit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curefit/security/curefit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curefit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cult.fit
- group: commercial
  href: https://artifacts.apis.io/curefit/terms/curefit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curefit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curefit/privacy/curefit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curefit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curefit/eligibility/curefit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curefit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curefit/ai-preferences/curefit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curefit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curefit/data-license/curefit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curefit-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.cult.fit or related hosts.
  evidence:
  - status: 0
    url: https://api.cult.fit/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Curefit, operating under the brand cult.fit, is an Indian health and wellness platform offering fitness classes, gym memberships, mental health services, nutrition, and a marketplace for health products. It provides a digital ecosystem connecting users with trainers, nutritionists, and wellness experts through its mobile app and website, aiming to promote holistic well-being across India.
image: https://static.cure.fit/assets/images/social/social-share.jpg
layout: provider
modified: '2026-10-12'
name: Curefit
nav: Providers
network: true
overview: 'Curefit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fitness, Wellness, India, and Company.


  Curefit''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curefit/curefit-2026-11-03T125902.png
security:
- kind: domain-security
  name: Curefit Domain Security
  slug: curefit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Curefit Vulnerability Disclosure
  slug: curefit-vulnerability-disclosure
  summary_line: Hackerone
slug: curefit
tags:
- Health
- Fitness
- Wellness
- India
- Company
website: https://www.cult.fit
---
