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
  href: https://artifacts.apis.io/fortuna-health/security/fortuna-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortuna-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fortuna-health/security/fortuna-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortuna-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortunahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fortunahealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortunahealth.com/
- group: auth
  title: ''
  type: Security
  url: https://www.fortunahealth.com/security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.fortunahealth.com/security-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.fortunahealth.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.fortunahealth.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.fortunahealth.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.fortunahealth.com/login
- group: commercial
  href: https://artifacts.apis.io/fortuna-health/terms/fortuna-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fortuna-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fortuna-health/privacy/fortuna-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fortuna-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fortuna-health/eligibility/fortuna-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fortuna-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fortuna-health/ai-preferences/fortuna-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fortuna-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fortuna-health/data-license/fortuna-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fortuna-health-data-license.yml
created: '2026-07-17'
description: Fortuna Health is a consumer-first Medicaid navigation platform that helps patients and members move through the Medicaid enrollment, recertification, appeals, and coverage-management processes end to end. Founded in 2023 and based in New York City, Fortuna consolidates the fragmented rules of the 50+ state and territory Medicaid programs — each with its own eligibility rules, documentation standards, and renewal timelines — into a single digital interface. The platform lets consumers connect accounts that auto-populate their filings, provides a virtual mailbox for state and health-plan communications, and sends text notifications for urgent, time-sensitive actions. Fortuna partners with health systems and managed care plans as middleware for the roughly $800B Medicaid ecosystem, and is backed by Andreessen Horowitz (a16z) and Y Combinator.
image: https://cdn.prod.website-files.com/644edae40aef43dacc33caad/67a1cb2ac163f5a310ef637d_logo.png
layout: provider
modified: '2026-07-19'
name: Fortuna Health
nav: Providers
network: true
overview: 'Fortuna Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicaid, Health Insurance, and Benefits Enrollment.


  Fortuna Health''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 16.6
      score: 24.8
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortuna-health/fortuna-health-2026-07-25T215014.png
security:
- kind: domain-security
  name: Fortuna Health Domain Security
  slug: fortuna-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fortuna Health Vulnerability Disclosure
  slug: fortuna-health-vulnerability-disclosure
  summary_line: contact published
slug: fortuna-health
tags:
- Company
- Healthcare
- Medicaid
- Health Insurance
- Benefits Enrollment
- Government Benefits
- Digital Health
- Health Tech
website: https://www.fortunahealth.com/
---
