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
  type: Blog
  url: https://www.zenjob.com/de/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zenjob.com/de/feed/
- group: company
  title: ''
  type: Website
  url: https://zenjob.com
- group: start
  title: ''
  type: Portal
  url: https://www.zenjob.com/de/buchungsplattform/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zenjob.com/de/buchungsplattform/integrationen/
- group: start
  title: ''
  type: SignUp
  url: https://www.zenjob.com/de/personal/#signupform
- group: operate
  title: ''
  type: Support
  url: https://zenjob.zendesk.com/hc/de
- group: company
  title: ''
  type: Blog
  url: https://www.zenjob.com/de/arbeitgebermagazin/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenjob
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenjob.com/de/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenjob.com/de/datenschutz/
- group: auth
  href: https://artifacts.apis.io/zenjob/security/zenjob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenjob-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zenjob/terms/zenjob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenjob-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenjob/privacy/zenjob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenjob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenjob/eligibility/zenjob-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenjob-eligibility.yml
created: '2026-07-17'
description: Zenjob is a Berlin-based staffing platform that connects businesses with vetted temporary workers (students and side-jobbers) through a mobile app and a self-service booking platform (Buchungsplattform). Companies create shifts, staff them in real time, track working hours, and handle invoicing in one place. Zenjob offers an integration layer (marketed as "Schnittstellen (API)") for personnel management, shift creation and staffing, time tracking, and billing, plus partner integrations with workforce and vendor-management systems including Quinyx, ATOSS, Ubeya, and compleet. The API is partner/consultation-led (arranged via a scheduled onboarding call) rather than a self-serve public developer program; there is no public developer portal, OpenAPI definition, or SDK. Backed by 500 Global, Zenjob was surfaced as a portfolio company and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenjob.png
layout: provider
modified: '2026-10-06'
name: Zenjob
nav: Providers
network: true
overview: 'Zenjob is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Workforce, Human Resources, and Temporary Work.


  Zenjob''s developer surface includes engineering blog, developer portal, documentation, signup flow, support, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenjob/zenjob-2026-09-02T171607.png
security:
- kind: domain-security
  name: Zenjob Domain Security
  slug: zenjob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zenjob
tags:
- Company
- Staffing
- Workforce
- Human Resources
- Temporary Work
- Scheduling
- Time Tracking
- Integration
website: https://zenjob.com
---
