---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HotDoc's OpenID Connect / OAuth 2.0 authorization server (Rails/Doorkeeper) for clinic and partner sign-in. Discovery metadata (OIDC + RFC 8414) and a live RS256 JWKS are served publicly; authorizatio
  name: HotDoc OpenID Connect
  slug: hotdoc-openid-connect
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.hotdoc.com.au/
- group: start
  title: ''
  type: Portal
  url: https://practices.hotdoc.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.hotdoc.com.au/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.hotdoc.com.au/hc/en-gb
- group: commercial
  title: ''
  type: Pricing
  url: https://support.hotdoc.com.au/hc/en-gb/articles/9993384697753-How-much-does-HotDoc-cost
- group: start
  title: ''
  type: SignUp
  url: https://www.hotdoc.com.au/medical-centres/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://practices.hotdoc.com.au/terms-of-services-clinics/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://practices.hotdoc.com.au/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hotdoc.com.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/htdc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hotdoc
- group: auth
  href: https://artifacts.apis.io/hotdoc/authentication/hotdoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotdoc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hotdoc/scopes/hotdoc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hotdoc-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hotdoc/well-known/hotdoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotdoc-well-known.yml
- group: design
  href: https://artifacts.apis.io/hotdoc/conformance/hotdoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotdoc-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://practices.hotdoc.com.au/security/
- group: design
  href: https://artifacts.apis.io/hotdoc/lifecycle/hotdoc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hotdoc-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/hotdoc/security/hotdoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotdoc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotdoc/security/hotdoc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hotdoc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://practices.hotdoc.com.au/security/
- group: auth
  href: https://artifacts.apis.io/hotdoc/security/hotdoc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hotdoc-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/hotdoc/llms/hotdoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotdoc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hotdoc/terms/hotdoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hotdoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hotdoc/privacy/hotdoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hotdoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hotdoc/compliance/hotdoc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hotdoc-compliance.yml
- group: other
  href: https://artifacts.apis.io/hotdoc/eligibility/hotdoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hotdoc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hotdoc/data-license/hotdoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hotdoc-data-license.yml
created: '2026-07-24'
description: 'HotDoc is an Australian patient-engagement platform, founded in 2012 and headquartered in Melbourne, that connects patients with general practices, dentists, and specialists. Roughly one in three Australians use HotDoc to find and book healthcare, and the platform serves more than 21,000 practitioners across the country. Its clinic-facing SaaS provides online bookings, telehealth, appointment reminders, SMS recalls for clinical reminders and results, mobile and kiosk check-in, digital new-patient registration forms, online repeat prescription requests, and preventative-health outreach. HotDoc operates as an engagement layer on top of Australian practice-management systems (Best Practice, MedicalDirector, Zedmed, Genie, Cliniko, Nookal and others): a clinic connects HotDoc by entering its practice-management-system API key into the HotDoc dashboard, so HotDoc consumes those PMS APIs rather than publishing its own. HotDoc does operate a real OpenID Connect / OAuth 2.0 authorization
  server (Rails/Doorkeeper) for clinic and partner sign-in, served with live discovery metadata and a JWKS, but exposes no self-serve public developer portal, no documented third-party REST/OpenAPI, and no HL7 FHIR CapabilityStatement; its integration surface is partner/PMS-gated. HotDoc was acquired by Potentia in February 2026.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: HotDoc
nav: Providers
network: true
overview: 'HotDoc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Australia, Patient Engagement, Online Booking, and Appointment Scheduling.


  HotDoc''s developer surface includes developer portal, engineering blog, support, pricing, signup flow, authentication, and 21 more developer resources.'
random_paper: 1
scopes:
- name: HotDoc Scopes
  scope_count: 1
  slug: hotdoc-scopes
  summary_line: 1 scope · authorizationCode/implicit
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 12.1
      score: 37.0
      weight: 0.15
    base: 32.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 35.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotdoc/hotdoc-2026-07-25T221455.png
security:
- kind: authentication
  name: HotDoc Authentication
  slug: hotdoc-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: HotDoc Domain Security
  slug: hotdoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HotDoc Vulnerability Disclosure
  slug: hotdoc-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: HotDoc Trust Center
  slug: hotdoc-trust-center
  summary_line: SOC 2 Type II
slug: hotdoc
tags:
- Healthcare
- Australia
- Patient Engagement
- Online Booking
- Appointment Scheduling
- Telehealth
- Practice Management
- Primary Care
- Digital Health
- e-Prescribing
- Scheduling
website: https://www.hotdoc.com.au/
---
