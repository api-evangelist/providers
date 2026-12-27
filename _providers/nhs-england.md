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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: NHS England Agentic Access
  operation_count: 69
  slug: nhs-england-agentic-access
  summary_line: 69 operations · 30 acting
api_count: 8
apis:
- description: NHS Notify service for sending notifications to patients via email, SMS, or letters.
  name: NHS Notify Supplier API
  slug: nhs-notify-supplier-api
- description: National electronic database of NHS patient demographic details - name, address, date of birth, related people, registered GP, nominated pharmacy and NHS number - exposed as an HL7 FHIR R4 API. Produc
  name: Personal Demographics Service (PDS) - FHIR API
  slug: nhs-personal-demographics-service-fhir
- description: Lets authorised health and social care staff retrieve a patient's GP practice record as structured HL7 FHIR resources (medications, allergies, problems, immunisations, and more) from EMIS and TPP Syst
  name: GP Connect Access Record - Structured - FHIR API
  slug: nhs-gp-connect-access-record-structured-fhir
- description: 'National service for sending electronic prescriptions from prescribers to dispensers (pharmacies), exposed as an HL7 FHIR R4 API. Sandbox FHIR endpoint confirmed live (returns a FHIR OperationOutcome '
  name: Electronic Prescription Service (EPS) - FHIR API
  slug: nhs-electronic-prescription-service-fhir
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Booking API from NHS England — 2 operation(s) for booking.
  name: NHS England Booking API
  slug: nhs-england-booking-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Callbacks API from NHS England — 3 operation(s) for callbacks.
  name: NHS England Callbacks API
  slug: nhs-england-callbacks-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Channels API from NHS England — 1 operation(s) for channels.
  name: NHS England Channels API
  slug: nhs-england-channels-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The CodeSystem API from NHS England — 1 operation(s) for codesystem.
  name: NHS England Code System API
  slug: nhs-england-codesystem-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The communication API from NHS England — 4 operation(s) for communication.
  name: NHS England Communication API
  slug: nhs-england-communication-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Immunization API from NHS England — 1 operation(s) for immunization.
  name: NHS England Immunization API
  slug: nhs-england-immunization-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The List{id} API from NHS England — 1 operation(s) for list{id}.
  name: NHS England List{id} API
  slug: nhs-england-list-id-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Message API from NHS England — 1 operation(s) for message.
  name: NHS England Message API
  slug: nhs-england-message-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Message Batches API from NHS England — 1 operation(s) for message batches.
  name: NHS England Message Batches API
  slug: nhs-england-message-batches-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Messages API from NHS England — 2 operation(s) for messages.
  name: NHS England Messages API
  slug: nhs-england-messages-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Organisation API from NHS England — 1 operation(s) for organisation.
  name: NHS England Organisation API
  slug: nhs-england-organisation-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Organization API from NHS England — 2 operation(s) for organization.
  name: NHS England Organization API
  slug: nhs-england-organization-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The OrganizationAffiliation API from NHS England — 2 operation(s) for organizationaffiliation.
  name: NHS England Organization Affiliation API
  slug: nhs-england-organizationaffiliation-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The R4 API from NHS England — 6 operation(s) for r4.
  name: NHS England R4 API
  slug: nhs-england-r4-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Referral API from NHS England — 2 operation(s) for referral.
  name: NHS England Referral API
  slug: nhs-england-referral-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Slots API from NHS England — 1 operation(s) for slots.
  name: NHS England Slots API
  slug: nhs-england-slots-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The STU3 API from NHS England — 32 operation(s) for stu3.
  name: NHS England STU3 API
  slug: nhs-england-stu3-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The ValueSet API from NHS England — 1 operation(s) for valueset.
  name: NHS England Value Set API
  slug: nhs-england-valueset-api
- description: The NHS e-Referral Service combines electronic booking with a choice of place, date and time for first hospital or clinic appointments. The e-RS FHIR API enables clinical systems to integrate referral
  name: e-Referral Service (e-RS) FHIR API
  slug: e-referral-service
- description: The Summary Care Record holds essential patient information from the GP record. The SCR API enables authorised health and care professionals to retrieve a patient's medication, allergies and adverse r
  name: Summary Care Record (SCR) API
  slug: summary-care-record
- description: NHS login provides a single, secure way for citizens to access NHS digital services. The NHS login API enables relying parties to authenticate users, verify identity to a known level of assurance, and
  name: NHS Login API
  slug: nhs-login
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The data API from NHS England, for data.
  name: NHS England Data API
  slug: nhs-england-data-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The letter API from NHS England, for letter.
  name: NHS England Letter API
  slug: nhs-england-letter-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The mi API from NHS England, for mi.
  name: NHS England Mi API
  slug: nhs-england-mi-api
- baseURL: https://api.service.nhs.uk/personal-demographics/FHIR/R4
  baseurl_source: declared
  description: The Status API from NHS England, for status.
  name: NHS England Status API
  slug: nhs-england-status-api
- baseURL: https://int.api.service.nhs.uk/booking-and-referral/FHIR/R4
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadata API from NHS England, for metadata.
  name: NHS England Metadata API
  slug: nhs-england-metadata-api
artifact_total: 57
asyncapis:
- description: ''
  name: Nhs England Webhooks
  slug: nhs-england-webhooks
common:
- group: design
  href: https://artifacts.apis.io/nhs-england/rules/nhs-england-rules.yml
  title: ''
  type: Spectral
  url: rules/nhs-england-rules.yml
- group: design
  href: https://artifacts.apis.io/nhs-england/json-ld/nhs-england-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nhs-england-context.jsonld
- group: design
  href: https://artifacts.apis.io/nhs-england/vocabulary/nhs-england-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nhs-england-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/nhs-england/hosts/nhs-england-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nhs-england-hosts.yml
- group: build
  href: https://artifacts.apis.io/nhs-england/integrations/nhs-england-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nhs-england-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nhs-england/vendors/nhs-england-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nhs-england-vendors.yml
- group: other
  href: https://artifacts.apis.io/nhs-england/capabilities/nhs-england-capability-edges.yml
  title: NHS England Business Capability Map
  type: CapabilityMap
  url: capabilities/nhs-england-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-e-referral-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-e-referral-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-booking-and-referral-fhir-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-booking-and-referral-fhir-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-immunisation-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-immunisation-history-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-organisation-data-service-fhir-r4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-organisation-data-service-fhir-r4-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-app-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-app-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-communications-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-communications-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nhs-england/overlays/nhs-service-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nhs-service-search-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/NHSDigital/e-referrals-service-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/NHSDigital/e-referrals-service-api/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/NHSDigital/e-referrals-service-api/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/NHSDigital/e-referrals-service-api/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/NHSDigital/e-referrals-service-api/blob/develop/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/nhs-england/agentic-access/nhs-england-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhs-england-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhs-england/security/nhs-england-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nhs-england-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nhs-england/security/nhs-england-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhs-england-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nhs-england/authentication/nhs-england-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nhs-england-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://digital.nhs.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://digital.nhs.uk/developer
- group: docs
  title: ''
  type: APIReference
  url: https://digital.nhs.uk/developer/api-catalogue
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NHSDigital
- group: operate
  title: ''
  type: Support
  url: https://digital.nhs.uk/developer/help-and-support
- group: auth
  href: https://artifacts.apis.io/nhs-england/well-known/nhs-england-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nhs-england-security.txt
- group: agent
  href: https://artifacts.apis.io/nhs-england/well-known/nhs-england-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nhs-england-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.england.nhs.uk/security-vulnerability-disclosure/
- group: agent
  href: https://artifacts.apis.io/nhs-england/mcp/nhs-england-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nhs-england-mcp.yml
- group: design
  href: https://artifacts.apis.io/nhs-england/conformance/nhs-england-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nhs-england-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.england.nhs.uk/long-read/digital-clinical-safety-assurance/
- group: design
  href: https://artifacts.apis.io/nhs-england/errors/nhs-england-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nhs-england-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nhs-england/lifecycle/nhs-england-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nhs-england-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://digital.nhs.uk/services/e-referral-service/api/updates-and-releases/sunsetting-policy
- group: design
  href: https://artifacts.apis.io/nhs-england/conventions/nhs-england-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nhs-england-conventions.yml
- group: design
  href: https://artifacts.apis.io/nhs-england/asyncapi/nhs-england-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nhs-england-webhooks.yml
- group: start
  href: https://artifacts.apis.io/nhs-england/sandbox/nhs-england-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nhs-england-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nhs-england/data-model/nhs-england-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nhs-england-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nhs-england/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://digital.nhs.uk/developer/guides-and-documentation/reference-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.nhs.uk/developer/guides-and-documentation
- group: company
  title: ''
  type: Blog
  url: https://digital.nhs.uk/blog
created: '2026-07-24'
description: 'NHS England (which absorbed NHS Digital in 2023) is the national body that runs England''s public health and social care API platform at digital.nhs.uk and api.service.nhs.uk. It publishes a large catalogue of internet-facing APIs - most of them HL7 FHIR R4 built to the FHIR UK Core profile - covering the national spine services: the Personal Demographics Service (PDS), GP Connect, the e-Referral Service (e-RS), the Electronic Prescription Service (EPS), the Organisation Data Service (ODS), Booking and Referral Standard (BaRS), immunisation history, the NHS App, NHS Notify, and the Directory of Healthcare Services. Access is governed centrally: applications onboard through the NHS API platform and authenticate with OAuth 2.0 bearer tokens - application-restricted (signed-JWT client credentials / API key) or user-restricted via NHS login (OIDC) and NHS CIS2 - with production access gated behind registration, assurance, and connection agreements. Home market is the United Kingdom
  (England). Positioning: a single national health system operating public, standards-based (FHIR UK Core) interoperability APIs rather than a commercial API vendor.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Appointment
  property_count: 0
  slug: nhs-england-appointment
- name: Capability
  property_count: 0
  slug: nhs-england-capability
- name: createMI_201_response
  property_count: 1
  slug: nhs-england-create-mi-201-response
- name: createMI_request
  property_count: 1
  slug: nhs-england-create-mi-request
- name: getLetterStatus_200_response
  property_count: 1
  slug: nhs-england-get-letter-status-200-response
- name: listLetters_200_response
  property_count: 1
  slug: nhs-england-list-letters-200-response
- name: MessageBundle
  property_count: 0
  slug: nhs-england-message-bundle
- name: MessageDefinition
  property_count: 0
  slug: nhs-england-message-definition
- name: OrganisationPostRequest
  property_count: 0
  slug: nhs-england-organisation-post-request
- name: patchLetter_request
  property_count: 1
  slug: nhs-england-patch-letter-request
- name: postLetters_request
  property_count: 1
  slug: nhs-england-post-letters-request
- name: SearchBundleAppt
  property_count: 0
  slug: nhs-england-search-bundle-appt
- name: SearchBundleRef
  property_count: 0
  slug: nhs-england-search-bundle-ref
- name: SearchBundleSlot
  property_count: 0
  slug: nhs-england-search-bundle-slot
- name: ServiceRequest
  property_count: 0
  slug: nhs-england-service-request
jsonld:
- class_count: 19
  name: Nhs England Context
  property_count: 48
  slug: nhs-england-context
layout: provider
modified: '2026-07-24'
name: NHS England
nav: Providers
network: true
overview: 'NHS England publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Booking API, Callbacks API, Channels API, and 27 more. Tagged areas include Healthcare, United Kingdom, National Health System, FHIR, and HL7.


  The NHS England catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NHS England''s developer surface includes authentication, API reference, support, sandbox, documentation, getting-started guide, engineering blog, and 38 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NHS England API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 9
  slug: nhs-england-rules
scopes:
- name: NHS England Scopes
  scope_count: 0
  slug: nhs-england-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.94
      facet: regulatory
      mean: 12.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 70.2
    developer_ergonomics: 64.5
    discoverability: 69.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 17.4
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nhs-england/nhs-england-2026-08-07T185240.png
security:
- kind: authentication
  name: NHS England Authentication
  slug: nhs-england-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NHS England Domain Security
  slug: nhs-england-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NHS England Vulnerability Disclosure
  slug: nhs-england-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: book-an-appointment-with-the-booking-and-referral-standard
  slug: nhs-england-book-appointment-bars
  url: https://artifacts.apis.io/nhs-england/skills/nhs-england-book-appointment-bars.md
- name: find-nhs-services-and-organisations
  slug: nhs-england-find-nhs-services
  url: https://artifacts.apis.io/nhs-england/skills/nhs-england-find-nhs-services.md
- name: Look up a patient's NHS immunisation history
  slug: nhs-england-lookup-immunisation-history
  url: https://artifacts.apis.io/nhs-england/skills/nhs-england-lookup-immunisation-history.md
- name: notify-a-citizen-through-the-nhs-app
  slug: nhs-england-notify-citizen
  url: https://artifacts.apis.io/nhs-england/skills/nhs-england-notify-citizen.md
slug: nhs-england
tags:
- Healthcare
- United Kingdom
- National Health System
- FHIR
- HL7
- Interoperability
- SMART on FHIR
- Health Data
- e-Prescribing
- Electronic Health Records
- Clinical
- Demographics
- Government
- Health
- NHS
- Open Data
- Patient Records
- Prescriptions
website: https://digital.nhs.uk/
---
