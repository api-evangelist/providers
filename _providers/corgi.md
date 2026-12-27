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
  href: https://artifacts.apis.io/corgi/security/corgi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corgi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://corgi.insure/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/corgi/security/corgi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corgi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/corgi/well-known/corgi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corgi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/corgi/well-known/corgi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corgi-security.txt
- group: company
  title: ''
  type: Website
  url: https://corgi.insure/
- group: company
  title: ''
  type: Blog
  url: https://corgi.insure/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.corgi.insure/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.corgi.insure
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corgi.insure/docs/Corgi%20Terms%20of%20Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corgi.insure/docs/Corgi%20Privacy%20Policy.pdf
- group: commercial
  href: https://artifacts.apis.io/corgi/terms/corgi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corgi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corgi/privacy/corgi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corgi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corgi/eligibility/corgi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corgi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corgi/ai-preferences/corgi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corgi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corgi/data-license/corgi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corgi-data-license.yml
created: '2026-07-17'
description: Corgi is an AI-native, full-stack business insurance platform for startups, offering modular coverage (Commercial General Liability, Directors & Officers, Tech Errors & Omissions, Cyber, EPLI, and fiduciary) quoted in minutes. Founded in 2024 and based in San Francisco, Corgi is a licensed insurance carrier rather than a broker, underwriting and issuing policies directly with pricing tailored to a startup's stage (pre-seed, Series A, growth). Backed by Kindred Ventures and TCV, the company was reported as an AI insurance unicorn in 2026. This API Evangelist profile was seeded from Kindred Ventures' portfolio; Corgi does not currently publish a public API or developer portal.
image: https://www.corgi.insure/api/og?title=Startup+Insurance%2C+Quoted+in+Minutes&type=page
layout: provider
modified: '2026-07-18'
name: Corgi
nav: Providers
network: true
overview: 'Corgi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Business Insurance, and Startups.


  Corgi''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 16.6
      score: 17.5
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corgi/corgi-2026-07-25T210433.png
security:
- kind: domain-security
  name: Corgi Domain Security
  slug: corgi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corgi Vulnerability Disclosure
  slug: corgi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: corgi
tags:
- Company
- Insurance
- Insurtech
- Business Insurance
- Startups
- Cyber Insurance
- Artificial Intelligence
- Financial Services
website: https://corgi.insure/
---
