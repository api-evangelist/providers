---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: NHS Digital Agentic Access
  operation_count: 52
  slug: nhs-digital-agentic-access
  summary_line: 52 operations · 25 acting
api_count: 3
apis:
- description: Access the national NHS patient demographic database. Supports search, retrieval, and update of patient records including names, addresses, dates of birth, registered GPs, nominated pharmacies, and NH
  name: Personal Demographics Service - FHIR API
  slug: personal-demographics-service-fhir-api
- description: Transmit electronic prescriptions between prescribers and community dispensers. Prescribers can create, encode, and cancel prescriptions; dispensers can download prescriptions, manage dispense notific
  name: Electronic Prescription Service - FHIR API
  slug: electronic-prescription-service-fhir-api
- description: Access a patient's Summary Care Record (SCR), a national electronic record of key clinical information derived from GP records. Also provides access to the Access Control Service (ACS) for managing pa
  name: Summary Care Record - FHIR API
  slug: summary-care-record-fhir-api
- description: Locate and access patient information shared by other NHS healthcare organisations to support direct patient care. Supports both producer and consumer roles, enabling providers to publish record point
  name: National Record Locator - FHIR API
  slug: national-record-locator-fhir-api
- description: Send booking and referral information between NHS service providers following the NHS Booking and Referral Standard (BaRS). Enables interoperable bookings and referrals across urgent and emergency car
  name: Booking and Referral - FHIR API
  slug: booking-and-referral-fhir-api
- description: Manage appointments across GP practices. Enables third-party systems to search for available slots, book appointments, amend or cancel bookings, and retrieve appointment details via a FHIR STU3 API ho
  name: GP Connect Appointment Management - FHIR API
  slug: gp-connect-appointment-management-fhir-api
- description: Interact with the NHS e-Referral Service (e-RS), the national paperless referral system for primary and secondary care. Supports creating and managing referrals, retrieving available service slots, an
  name: e-Referral Service - FHIR API
  slug: e-referral-service-fhir-api
- description: Retrieve a patient's immunisation history recorded in NHS national systems. Supports clinical decision-making, care continuity, and patient-facing applications by providing structured vaccination reco
  name: Immunisation History - FHIR API
  slug: immunisation-history-fhir-api
- description: Engage with users of the NHS App, enabling healthcare organisations and suppliers to send in-app messages, manage notifications, and trigger communications to patients who have the NHS App installed o
  name: NHS App API
  slug: nhs-app-api
- description: Search for NHS healthcare services across England including GPs, dentists, opticians, hospitals, pharmacies, and other care settings. Returns structured service information, location data, opening hou
  name: Directory of Healthcare Services (Service Search) API
  slug: directory-of-healthcare-services-service-search-api
- description: Authenticate patients and members of the public using NHS login, the national identity service for patient-facing digital health services in England. Implements OpenID Connect and OAuth 2.0 supporting
  name: NHS Login API
  slug: nhs-login-api
- description: Query the Spine Directory Service (SDS) to look up endpoint information, organisation codes, and service metadata for NHS organisations and systems registered on the NHS Spine. Supports routing decisi
  name: Spine Directory Service - FHIR API
  slug: spine-directory-service-fhir-api
- description: Retrieve metadata about NHS health datasets suitable for publication in health research catalogues. Enables researchers and data controllers to discover available NHS datasets, their coverage, data cu
  name: Health Research Data Catalogue API
  slug: health-research-data-catalogue-api
- description: Pull content from the NHS.UK website about health conditions, medications, live well guidance, mental health, care and support, and the NHS system. Returns structured JSON content suitable for integra
  name: NHS Website Content API
  slug: nhs-website-content-api
- description: Exchange messages and data files between NHS organisations using MESH, the national messaging infrastructure. Supports sending and receiving structured clinical messages, bulk data transfers, and real
  name: Message Exchange for Social Care and Health (MESH) API
  slug: message-exchange-for-social-care-and-health-mesh-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Booking API from NHS Digital — 2 operation(s) for booking.
  name: NHS Digital Booking API
  slug: nhs-digital-booking-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The communication API from NHS Digital — 4 operation(s) for communication.
  name: NHS Digital Communication API
  slug: nhs-digital-communication-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Message API from NHS Digital — 1 operation(s) for message.
  name: NHS Digital Message API
  slug: nhs-digital-message-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadata API from NHS Digital — 2 operation(s) for metadata.
  name: NHS Digital Metadata API
  slug: nhs-digital-metadata-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The R4 API from NHS Digital — 6 operation(s) for r4.
  name: NHS Digital R4 API
  slug: nhs-digital-r4-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Referral API from NHS Digital — 2 operation(s) for referral.
  name: NHS Digital Referral API
  slug: nhs-digital-referral-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Slots API from NHS Digital — 1 operation(s) for slots.
  name: NHS Digital Slots API
  slug: nhs-digital-slots-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The STU3 API from NHS Digital — 32 operation(s) for stu3.
  name: NHS Digital STU3 API
  slug: nhs-digital-stu3-api
artifact_total: 40
collections:
- collection_type: open
  name: and Referral Booking API
  slug: open-nhs-digital-booking-api
- collection_type: open
  name: and Referral Booking communication API
  slug: open-nhs-digital-communication-api
- collection_type: open
  name: and Referral Booking Message API
  slug: open-nhs-digital-message-api
- collection_type: open
  name: and Referral Booking Metadata API
  slug: open-nhs-digital-metadata-api
- collection_type: open
  name: and Referral Booking R4 API
  slug: open-nhs-digital-r4-api
- collection_type: open
  name: and Booking Referral API
  slug: open-nhs-digital-referral-api
- collection_type: open
  name: and Referral Booking Slots API
  slug: open-nhs-digital-slots-api
- collection_type: open
  name: and Referral Booking STU3 API
  slug: open-nhs-digital-stu3-api
common:
- group: operate
  title: ''
  type: Support
  url: https://www.nhs.uk/nhs-app/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nhs.uk/nhs-services/vaccine-record/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/nhs-digital/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.nhs.uk/
- group: other
  href: https://artifacts.apis.io/nhs-digital/capabilities/nhs-digital-capability-edges.yml
  title: NHS Digital Business Capability Map
  type: CapabilityMap
  url: capabilities/nhs-digital-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nhs-digital/agentic-access/nhs-digital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhs-digital-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhs-digital/security/nhs-digital-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nhs-digital-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nhs-digital/security/nhs-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhs-digital-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nhs-digital/authentication/nhs-digital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nhs-digital-authentication.yml
- group: commercial
  title: ''
  type: Plans
  url: https://digital.nhs.uk/developer/api-catalogue
- group: operate
  title: ''
  type: RateLimits
  url: https://digital.nhs.uk/developer/guides-and-documentation
- group: auth
  title: ''
  type: Authentication
  url: https://digital.nhs.uk/developer/guides-and-documentation/security-and-authorisation
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.nhs.uk/developer/guides-and-documentation/onboarding-process
- group: start
  title: ''
  type: digital-onboarding
  url: https://digital.nhs.uk/developer/guides-and-documentation/digital-onboarding
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.api.service.nhs.uk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://digital.nhs.uk/developer
- group: other
  title: ''
  type: api-catalogue
  url: https://digital.nhs.uk/developer/api-catalogue
- group: operate
  title: ''
  type: help
  url: https://digital.nhs.uk/developer/help-and-support
- group: operate
  title: ''
  type: developer-community
  url: https://developer.community.nhs.uk
- group: build
  title: ''
  type: github
  url: https://github.com/NHSDigital
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onboarding.prod.api.platform.nhs.uk/PolicyPages/TermsOfUsePolicy
- group: other
  title: ''
  type: api-platform
  url: https://digital.nhs.uk/services/api-platform
- group: commercial
  href: https://artifacts.apis.io/nhs-digital/terms/nhs-digital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nhs-digital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nhs-digital/eligibility/nhs-digital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nhs-digital-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nhs-digital/data-license/nhs-digital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nhs-digital-data-license.yml
description: NHS England Digital is the national provider of digital health technology for the NHS in England. It delivers a comprehensive suite of REST and FHIR APIs covering patient demographic services, personal demographics, electronic prescriptions, summary care records, referrals and bookings, GP Connect, vaccination records, and national clinical data services. APIs are hosted on the NHS API platform at api.service.nhs.uk with sandbox and production environments, supporting OAuth 2.0 / private-key JWT, NHS CIS2 Care Identity, NHS login, and API-key authentication patterns.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://digital.nhs.uk/binaries/content/gallery/website/about-nhs-digital/nhs-digital-og.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: NHS Digital
nav: Providers
network: true
overview: 'NHS Digital publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Booking API, Communication API, Message API, and 20 more. Tagged areas include NHS, Health, FHIR, United Kingdom, and Patient Demographics.


  The NHS Digital catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NHS Digital''s developer surface includes support, authentication, getting-started guide, sandbox, GitHub presence, and 20 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 28
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: NHS Digital API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: nhs-digital-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nhs-digital/nhs-digital-2026-08-07T185239.png
security:
- kind: authentication
  name: NHS Digital Authentication
  slug: nhs-digital-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NHS Digital Domain Security
  slug: nhs-digital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NHS Digital Vulnerability Disclosure
  slug: nhs-digital-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: nhs-digital
tags:
- NHS
- Health
- FHIR
- United Kingdom
- Patient Demographics
- Prescriptions
- Referrals
- Clinical Data
- Digital Health
- Government
website: https://www.nhs.uk/
---
