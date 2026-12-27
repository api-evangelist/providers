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
api_count: 4
apis:
- description: The Rental business line of the EHI API Marketplace, covering Enterprise Rent-A-Car's network of neighborhood and airport branches. The public overview page describes the capabilities as vehicle renta
  name: EHI Rental APIs
  slug: ehi-rental-apis
- description: The Replacement Rental business line of the EHI API Marketplace, exposing the ARMS (Automated Rental Management System) and Entegral platforms to insurance providers, collision repair shops, dealershi
  name: EHI Replacement Rental APIs
  slug: ehi-replacement-rental-apis
- description: The Commute business line of the EHI API Marketplace, covering Commute with Enterprise vanpooling and rideshare-to-work programs sold to employers. The public overview page describes the capability as
  name: EHI Commute APIs
  slug: ehi-commute-apis
- description: The backend-for-frontend that powers the EHI API Marketplace itself, and the only Enterprise Mobility API surface with endpoints published anonymously. Three POST operations are declared verbatim in t
  name: EHI API Marketplace Experience API
  slug: ehi-marketplace-experience-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/enterprise-mobility/security/enterprise-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enterprise-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enterprisemobility.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.ehi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ehi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ehi.com/apis-overview.html
- group: auth
  href: https://artifacts.apis.io/enterprise-mobility/authentication/enterprise-mobility-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enterprise-mobility-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enterprise-mobility/scopes/enterprise-mobility-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enterprise-mobility-scopes.yml
- group: agent
  href: https://artifacts.apis.io/enterprise-mobility/well-known/enterprise-mobility-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enterprise-mobility-well-known.yml
- group: other
  href: https://artifacts.apis.io/enterprise-mobility/well-known/enterprise-mobility-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/enterprise-mobility-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/enterprise-mobility/conventions/enterprise-mobility-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enterprise-mobility-conventions.yml
- group: design
  href: https://artifacts.apis.io/enterprise-mobility/errors/enterprise-mobility-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enterprise-mobility-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enterprise-mobility/conformance/enterprise-mobility-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enterprise-mobility-conformance.yml
- group: design
  href: https://artifacts.apis.io/enterprise-mobility/lifecycle/enterprise-mobility-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enterprise-mobility-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/enterprise-mobility/security/enterprise-mobility-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enterprise-mobility-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/enterprise-mobility/llms/enterprise-mobility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enterprise-mobility-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ehi.com/general/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.ehi.com/general/privacy-policy.html
- group: operate
  title: ''
  type: Contact
  url: https://developer.ehi.com/general/contact-us.html
- group: operate
  title: ''
  type: Support
  url: https://developer.ehi.com/general/contact-us.html
- group: company
  title: ''
  type: Blog
  url: https://www.enterprisemobility.com/en/news-stories.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enterprise-mobility
- group: commercial
  href: https://artifacts.apis.io/enterprise-mobility/terms/enterprise-mobility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enterprise-mobility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enterprise-mobility/privacy/enterprise-mobility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enterprise-mobility-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enterprise-mobility/eligibility/enterprise-mobility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enterprise-mobility-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/enterprise-mobility/data-license/enterprise-mobility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enterprise-mobility-data-license.yml
created: '2026-07-28'
description: 'Enterprise Mobility is the Clayton, Missouri parent of Enterprise Rent-A-Car, National Car Rental and Alamo Rent a Car, and the largest car rental provider in the world — 90,000+ team members, 9,500+ rental branches across more than 90 countries and territories, a global fleet of over 2.4 million vehicles and $39 billion in 2025 fiscal-year revenue. Beyond leisure and corporate car rental it operates fleet management, flexible vehicle hire, carsharing, vanpooling, truck rental, car sales, vehicle subscription and the ARMS / Entegral replacement-rental technology used by insurers, collision repairers and dealerships. In the United States travel distribution chain it is a ground-transportation supplier whose inventory reaches buyers through GDS and OTA intermediaries, corporate travel programs and its own direct brand sites, rather than through any published public booking API. Its API posture is partner-gated and honestly so: EHI runs a real API Marketplace at developer.ehi.com
  with public marketing overviews for three business lines — Rental, Replacement Rental and Commute — but the API catalog, API specs, guides and release notes all sit behind Azure AD B2C sign-in and the portal states access is for "an Enterprise employee or trusted Partner" who should "contact your account manager ... to request access". No OpenAPI is published for those business lines; probes of /openapi.json, /swagger.json, /api-docs and /.well-known/ return AEM soft-404 HTML or 404. What is public is the plumbing around the gate: the production API gateway at api.ehi.com is a live Kong Gateway behind Imperva, the marketplace''s own experience API publishes three POST endpoints in the portal''s anonymous page source, the Azure AD B2C tenant serves two readable OpenID Connect discovery documents, and the sign-in link enumerates fourteen OAuth scopes covering catalog search, client-application registration and authorization requests. The published API License Agreement grants only a "limited,
  revocable, non-transferable, non-sublicensable, non-exclusive" right, restricts use to the licensee''s internal purpose, states the licensee has no ownership rights in Renter Information, and on termination requires the licensee to "delete or return any copies of the APIs and Enterprise Content" — public docs shell, gated specs, no exit path.'
image: https://www.enterprisemobility.com/content/dam/enterpriseholdings/functional/logos/png/em-og-image-default.png
layout: provider
modified: '2026-07-28'
name: Enterprise Mobility
nav: Providers
network: true
overview: 'Enterprise Mobility is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United States, Car Rental, Ground Transportation, and Mobility.


  Enterprise Mobility''s developer surface includes developer portal, documentation, authentication, support, engineering blog, and 20 more developer resources.'
random_paper: 7
scopes:
- name: Enterprise Mobility Scopes
  scope_count: 14
  slug: enterprise-mobility-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 16.6
      score: 36.2
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enterprise-mobility/enterprise-mobility-2026-08-07T164933.png
security:
- kind: authentication
  name: Enterprise Mobility Authentication
  slug: enterprise-mobility-authentication
  summary_line: openIdConnect/oauth2/http · 3 schemes
- kind: domain-security
  name: Enterprise Mobility Domain Security
  slug: enterprise-mobility-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Enterprise Mobility Vulnerability Disclosure
  slug: enterprise-mobility-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: enterprise-mobility
tags:
- Travel
- United States
- Car Rental
- Ground Transportation
- Mobility
- Corporate Travel
- Distribution
- Fleet Management
- Insurance Replacement Rental
- Booking
website: https://www.enterprisemobility.com/
---
