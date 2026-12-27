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
  href: https://artifacts.apis.io/classera/security/classera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classera-domain-security.yml
- group: design
  href: https://artifacts.apis.io/classera/conformance/classera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/classera-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://classera.com/en/company/security/
- group: docs
  title: ''
  type: Documentation
  url: https://api.classera.com
- group: company
  title: ''
  type: Blog
  url: https://classera.com/en/company/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://classera.com/en/company/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://classera.com/en/company/policy/
- group: start
  title: ''
  type: SignUp
  url: https://classera.com/en/requestdemo/
- group: start
  title: ''
  type: Login
  url: https://learn.classera.com/
- group: company
  title: ''
  type: Website
  url: https://classera.com
- group: commercial
  href: https://artifacts.apis.io/classera/terms/classera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/classera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/classera/privacy/classera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/classera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/classera/compliance/classera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/classera-compliance.yml
created: '2026-07-17'
description: Classera is an AI-powered education technology company that goes beyond a traditional Learning Management System (LMS) to deliver a complete education ecosystem spanning LMS, school ERP, fintech and payment solutions, and an educational marketplace, with more than 25 integrated services. Its platform emphasizes gamification, personalization, AI-driven and social learning, and serves K-12 private schools, higher education, ministries of education, and corporate and government training. Classera reports more than 30 million users across 45+ countries and partners including Microsoft, Amazon Web Services, HP, Zoom, and Intel. Headquartered in San Francisco, it was surfaced as a portfolio company of 500 Global and added to the API Evangelist network.
image: https://classera.com/static/assets/img/logos/hqlogo.svg
layout: provider
modified: '2026-07-18'
name: Classera
nav: Providers
network: true
overview: 'Classera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, LMS, and ERP.


  Classera''s developer surface includes documentation, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classera/classera-2026-07-25T205522.png
security:
- kind: domain-security
  name: Classera Domain Security
  slug: classera-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: classera
tags:
- Company
- Education
- EdTech
- LMS
- ERP
- Fintech
- K-12
- Higher Education
- Corporate Training
website: https://classera.com
---
