---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Getlabs Agentic Access
  operation_count: 38
  slug: getlabs-agentic-access
  summary_line: 38 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: An appointment is a single patient visit at a booked time and address. Book one with a patient ID and a booking key from [Availability](#tag/Availability). Once booked, the appointment can be updated,
  name: Getlabs Appointment API
  slug: getlabs-appointment-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: An appointment group books multiple patients into a single timeslot at the same address, so they can all be serviced during one visit (for example, family members at the same home). Each patient still
  name: Getlabs Appointment Group API
  slug: getlabs-appointment-group-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: An appointment request is a partially completed appointment that the patient finishes booking themselves. The patient is notified by SMS to schedule once the request is created. If you already have al
  name: Getlabs Appointment Requests API
  slug: getlabs-appointment-requests-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Find the appointment timeslots open at a location. Each available slot comes with a booking key, which is required to book an [Appointment](#tag/Appointment) or [Appointment Group](#tag/Appointment-Gr
  name: Getlabs Availability API
  slug: getlabs-availability-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: The reasons an appointment can be cancelled with. A cancellation reason ID is used when cancelling an [Appointment](#tag/Appointment) or [Appointment Group](#tag/Appointment-Group).
  name: Getlabs Cancellation Reasons API
  slug: getlabs-cancellation-reasons-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Upload files, such as lab orders, as Base64. Use the returned file ID when creating an appointment. Accepted file types are PNG, JPEG, HEIC, HEIF, TIFF, and PDF.
  name: Getlabs File API
  slug: getlabs-file-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Investigations notify Getlabs of inquiries about lab results after an appointment is completed, so they can be tracked and responded to.
  name: Getlabs Investigation API
  slug: getlabs-investigation-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Lab order details describe the lab orders to be collected during an appointment. They can only be added, updated, or removed while the appointment is pending.
  name: Getlabs Lab Order Details API
  slug: getlabs-lab-order-details-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Exchange a signed JWT for the access token used to authenticate every other request, and refresh it once it expires. See [Authentication](#section/Authentication) for how to sign the JWT.
  name: Getlabs OAuth API
  slug: getlabs-oauth-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Patients are the people appointments are booked for. Create a patient before booking, and keep their contact details and address current so Getlabs can reach them on the day of the appointment.
  name: Getlabs Patient API
  slug: getlabs-patient-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Collect a patient's card details through Stripe. Only used by partners whose patients pay for their own appointments.
  name: Getlabs Payment API
  slug: getlabs-payment-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Products are the partner-configured services that can be added to an appointment when it is created.
  name: Getlabs Product API
  slug: getlabs-product-api
- baseURL: https://api.getlabs.com
  baseurl_source: declared
  description: Service areas are the regions where Getlabs can book appointments. Look up a single zip code to check whether it is serviced before booking, or list every serviced zip code to keep your own copy and c
  name: Getlabs Service Area API
  slug: getlabs-service-area-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/getlabs/agentic-access/getlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getlabs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getlabs/rules/getlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/getlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/getlabs/json-ld/getlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlabs/vocabulary/getlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlabs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getlabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getlabs/data-model/getlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlabs-data-model.yml
- group: design
  href: https://artifacts.apis.io/getlabs/errors/getlabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getlabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getlabs/conformance/getlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlabs/well-known/getlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getlabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/getlabs/hosts/getlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlabs/vendors/getlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getlabs.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.getlabs.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getlabs.com/
- group: auth
  title: ''
  type: Security
  url: https://getlabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlabs.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getlabs.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://getlabs.com/blog
- group: auth
  href: https://artifacts.apis.io/getlabs/authentication/getlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getlabs/security/getlabs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getlabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getlabs/security/getlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlabs.com
created: '2026-12-02'
description: Getlabs provides at‑home diagnostic sample collection services, partnering with major laboratories such as Labcorp and Quest. By sending mobile phlebotomists to patients' homes, Getlabs enables convenient blood draws and other tests, delivering specimens to labs for analysis. The platform integrates with healthcare providers and insurers, offering scheduling, insurance information handling, and result delivery via patient portals or Apple Health. Their mission is to expand access to essential diagnostics, reducing barriers that cause patients to skip testing, and improving overall health outcomes across the United States.
image: https://static.getlabs.com/og/patients.png
json_schemas:
- name: AppointmentBookDto
  property_count: 9
  slug: getlabs-appointment-book-dto
- name: AppointmentDto
  property_count: 29
  slug: getlabs-appointment-dto
- name: AppointmentRequestDto
  property_count: 15
  slug: getlabs-appointment-request-dto
- name: LabOrderDetailsDto
  property_count: 6
  slug: getlabs-lab-order-details-dto
- name: PatientDto
  property_count: 13
  slug: getlabs-patient-dto
- name: PatientUpdateDto
  property_count: 11
  slug: getlabs-patient-update-dto
jsonld:
- class_count: 65
  name: Getlabs Context
  property_count: 139
  slug: getlabs-context
layout: provider
modified: '2026-12-02'
name: Getlabs
nav: Providers
network: true
overview: 'Getlabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Appointment API, Appointment Group API, Appointment Requests API, and 10 more. Tagged areas include Company, Healthcare, Diagnostics, and At-Home Services.


  The Getlabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Getlabs'' developer surface includes support, getting-started guide, engineering blog, authentication, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Getlabs API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: getlabs-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 12.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.12
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 32.0
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/getlabs/getlabs-2026-12-08T212111.png
security:
- kind: authentication
  name: Getlabs Authentication
  slug: getlabs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Getlabs Domain Security
  slug: getlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Getlabs Vulnerability Disclosure
  slug: getlabs-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: getlabs-appointment-create-and-read
  slug: getlabs-appointment-create-and-read
  url: https://artifacts.apis.io/getlabs/skills/getlabs-appointment-create-and-read.md
- name: getlabs-appointment-request-create-and-read
  slug: getlabs-appointment-request-create-and-read
  url: https://artifacts.apis.io/getlabs/skills/getlabs-appointment-request-create-and-read.md
- name: getlabs-patient-create-and-read
  slug: getlabs-patient-create-and-read
  url: https://artifacts.apis.io/getlabs/skills/getlabs-patient-create-and-read.md
slug: getlabs
tags:
- Company
- Healthcare
- Diagnostics
- At-Home Services
website: https://getlabs.com
---
