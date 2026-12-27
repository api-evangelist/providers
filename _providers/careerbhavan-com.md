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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/careerbhavan-com/security/careerbhavan-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/careerbhavan-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/careerbhavan-com/llms/careerbhavan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/careerbhavan-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/careerbhavan-com/well-known/careerbhavan-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/careerbhavan-com-security.txt
- group: auth
  href: https://artifacts.apis.io/careerbhavan-com/well-known/careerbhavan-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/careerbhavan-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/careerbhavan-com/well-known/careerbhavan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/careerbhavan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/careerbhavan-com/hosts/careerbhavan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careerbhavan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/careerbhavan-com/vendors/careerbhavan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careerbhavan-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careerbhavan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careerbhavan.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://careerbhavan.com/nirf-ranking/management
- group: company
  title: ''
  type: Blog
  url: https://careerbhavan.com/blog
- group: auth
  href: https://artifacts.apis.io/careerbhavan-com/security/careerbhavan-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/careerbhavan-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/careerbhavan-com/security/careerbhavan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careerbhavan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careerbhavan.com/
- group: commercial
  href: https://artifacts.apis.io/careerbhavan-com/terms/careerbhavan-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careerbhavan-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careerbhavan-com/privacy/careerbhavan-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careerbhavan-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careerbhavan-com/eligibility/careerbhavan-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careerbhavan-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/careerbhavan-com/ai-preferences/careerbhavan-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/careerbhavan-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/careerbhavan-com/data-license/careerbhavan-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/careerbhavan-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://careerbhavan.com/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: Looking for admission consultants near you? Career Bhavan provides university admission consulting services, application support, and higher education guidance. We assist students with university admissions, application support, and higher education counseling across India, offering expert guidance to secure admissions to top institutions.
image: https://careerbhavan.com/assets/og-image.webp
layout: provider
modified: '2026-11-03'
name: Career Bhavan
nav: Providers
network: true
overview: 'Career Bhavan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Admissions, Consulting, India, and Careers.


  Career Bhavan''s developer surface includes engineering blog and 18 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Career Bhavan Domain Security
  slug: careerbhavan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Career Bhavan Vulnerability Disclosure
  slug: careerbhavan-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: careerbhavan-com
tags:
- Education
- Admissions
- Consulting
- India
- Careers
website: https://careerbhavan.com/
---
