---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API suite for the PageUp talent management platform, secured with OAuth 2.0 client-credentials. Covers Core HR, Recruitment, Partner, Performance, and Platform (Exports) endpoint groups. Per-tena
  name: PageUp Talent Management API
  slug: pageup-talent-management-api
artifact_total: 5
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pageuppeople.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pageuppeople.com/Content/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pageuppeople.com/Api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pageuppeople.com/Content/getting-started
- group: company
  title: ''
  type: Blog
  url: https://medium.com/pageup-tech
- group: company
  title: ''
  type: Website
  url: https://www.pageuppeople.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pageuppeople.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.pageuppeople.com/request-a-demo/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pageuppeople.com/request-a-demo/
- group: other
  title: ''
  type: Marketplace
  url: https://www.pageuppeople.com/marketplace/
- group: auth
  href: https://artifacts.apis.io/pageup-people/authentication/pageup-people-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pageup-people-authentication.yml
- group: design
  href: https://artifacts.apis.io/pageup-people/errors/pageup-people-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pageup-people-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pageup-people/conventions/pageup-people-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pageup-people-conventions.yml
- group: start
  href: https://artifacts.apis.io/pageup-people/sandbox/pageup-people-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pageup-people-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pageup-people/security/pageup-people-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pageup-people-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pageuppeople.com/responsible-disclosure/
- group: design
  href: https://artifacts.apis.io/pageup-people/conformance/pageup-people-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pageup-people-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pageuppeople.com/how-we-do-it/security/
- group: auth
  href: https://artifacts.apis.io/pageup-people/security/pageup-people-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pageup-people-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pageup-people/security/pageup-people-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pageup-people-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pageup-people/llms/pageup-people-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pageup-people-llms.txt
- group: other
  href: https://artifacts.apis.io/pageup-people/privacy/pageup-people-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pageup-people-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pageup-people/compliance/pageup-people-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pageup-people-compliance.yml
created: '2026-07-17'
description: PageUp is an enterprise talent management and talent acquisition software provider headquartered in Melbourne, Australia, serving large organizations across government, healthcare, higher education, retail, and other sectors. The PageUp platform spans recruitment marketing, applicant tracking (ATS), onboarding, performance and development, learning, succession, and workforce analytics. PageUp exposes a REST API suite for clients and integration partners covering Core HR (employees, positions, business units, cost centres, agreements, pay scales, roles, sites, teams), Recruitment (applicants, applications, documents, hire), Partner endpoints (learning activities, SCORM content, assessment, background checking, work compliance), Performance (review reports), and Platform functions (data exports). The API is secured with OAuth 2.0 client-credentials, is documented at developers.pageuppeople.com with a Postman workspace and API release logs, and provisions a UAT sandbox environment;
  per-tenant API domains are provisioned by PageUp for each client.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pageup-people.png
layout: provider
modified: '2026-07-20'
name: PageUp People
nav: Providers
network: true
overview: 'PageUp People is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Talent Management, Talent Acquisition, Human Resources, and Recruiting.


  PageUp People''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, authentication, and 16 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 18.8
      score: 24.6
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.97
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 25.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pageup-people/pageup-people-2026-08-07T191300.png
security:
- kind: authentication
  name: PageUp People Authentication
  slug: pageup-people-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PageUp People Domain Security
  slug: pageup-people-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PageUp People Vulnerability Disclosure
  slug: pageup-people-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: PageUp People Trust Center
  slug: pageup-people-trust-center
  summary_line: ISO/IEC 27001:2022, Texas RAMP
slug: pageup-people
tags:
- Company
- Talent Management
- Talent Acquisition
- Human Resources
- Recruiting
- Applicant Tracking
- Onboarding
- Learning
- HR Technology
- Software-as-a-Service
website: https://www.pageuppeople.com/
---
