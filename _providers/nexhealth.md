---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: NexHealth Agentic Access
  operation_count: 88
  slug: nexhealth-agentic-access
  summary_line: 88 operations · 22 acting
api_count: 1
apis:
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Adjustment types used to create adjustment
  name: NexHealth Adjustment Types API
  slug: nexhealth-adjustment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Adjustments resources
  name: NexHealth Adjustments API
  slug: nexhealth-adjustments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Defines booking parameters for services offerred by the practice
  name: NexHealth Appointment Types API
  slug: nexhealth-appointment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A booking on the Practice's calendar
  name: NexHealth Appointments API
  slug: nexhealth-appointments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Authentication endpoints for NexHealth resources
  name: NexHealth Authenticates API
  slug: nexhealth-authenticates-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Available start date/times for an appointment
  name: NexHealth Available Slots API
  slug: nexhealth-available-slots-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Guarantor and Insurance Balances resources
  name: NexHealth Balances API
  slug: nexhealth-balances-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Charges resources
  name: NexHealth Charges API
  slug: nexhealth-charges-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Claims resources
  name: NexHealth Claims API
  slug: nexhealth-claims-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Clinical notes are the official documentation of a patient's clinical encounter or care interaction
  name: NexHealth Clinical Notes API
  slug: nexhealth-clinical-notes-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A document types resource
  name: NexHealth Document Types API
  slug: nexhealth-document-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A fee schedules resource
  name: NexHealth Fee Schedules API
  slug: nexhealth-fee-schedules-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An organization containing at least one location is refered to as Institution
  name: NexHealth Institutions API
  slug: nexhealth-institutions-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An insurance resource
  name: NexHealth Insurance API
  slug: nexhealth-insurance-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A singular Practice/clinic/office
  name: NexHealth Locations API
  slug: nexhealth-locations-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: NexHealth staff users
  name: NexHealth Nex Staff API
  slug: nexhealth-nex-staff-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An Onboarding resource
  name: NexHealth Onboardings API
  slug: nexhealth-onboardings-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A chair or room that can be booked
  name: NexHealth Operatories API
  slug: nexhealth-operatories-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Short communication contents to Patients requiring a response
  name: NexHealth Patient Alerts API
  slug: nexhealth-patient-alerts-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A patient documents resource
  name: NexHealth Patient Documents API
  slug: nexhealth-patient-documents-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Notifications used for encouraging patients to book follow-up appointments with providers
  name: NexHealth Patient Recalls API
  slug: nexhealth-patient-recalls-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A patients resource
  name: NexHealth Patients API
  slug: nexhealth-patients-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payment plans resource
  name: NexHealth Payment Plans API
  slug: nexhealth-payment-plans-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payments types used to create payments
  name: NexHealth Payment Types API
  slug: nexhealth-payment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payments resources to view and create payments
  name: NexHealth Payments API
  slug: nexhealth-payments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A procedures resource
  name: NexHealth Procedures API
  slug: nexhealth-procedures-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A providers resource
  name: NexHealth Providers API
  slug: nexhealth-providers-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A recall notification type
  name: NexHealth Recall Types API
  slug: nexhealth-recall-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Status of a NexHealth EHR synchronization service
  name: NexHealth Sync Status API
  slug: nexhealth-sync-status-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A treatment plans resource
  name: NexHealth Treatment Plans API
  slug: nexhealth-treatment-plans-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Save and configure API user endpoints for use with webhooks
  name: NexHealth Webhook Endpoints API
  slug: nexhealth-webhook-endpoints-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Configure webhook subscriptions to receive event based hooks
  name: NexHealth Webhook Subscriptions API
  slug: nexhealth-webhook-subscriptions-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Configure working hours for providers
  name: NexHealth Working Hours API
  slug: nexhealth-working-hours-api
artifact_total: 110
asyncapis:
- description: ''
  name: Nexhealth Webhooks
  slug: nexhealth-webhooks
collections:
- collection_type: postman
  name: NexHealth Adjustment Types API
  slug: postman-nexhealth-adjustment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Adjustments API
  slug: postman-nexhealth-adjustments-api
- collection_type: postman
  name: NexHealth Adjustment Types Appointment Types API
  slug: postman-nexhealth-appointment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Appointments API
  slug: postman-nexhealth-appointments-api
- collection_type: postman
  name: NexHealth Adjustment Types Authenticates API
  slug: postman-nexhealth-authenticates-api
- collection_type: postman
  name: NexHealth Adjustment Types Available Slots API
  slug: postman-nexhealth-available-slots-api
- collection_type: postman
  name: NexHealth Adjustment Types Balances API
  slug: postman-nexhealth-balances-api
- collection_type: postman
  name: NexHealth Adjustment Types Charges API
  slug: postman-nexhealth-charges-api
- collection_type: postman
  name: NexHealth Adjustment Types Claims API
  slug: postman-nexhealth-claims-api
- collection_type: postman
  name: NexHealth Adjustment Types Clinical Notes API
  slug: postman-nexhealth-clinical-notes-api
- collection_type: postman
  name: NexHealth Adjustment Types Document Types API
  slug: postman-nexhealth-document-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Fee Schedules API
  slug: postman-nexhealth-fee-schedules-api
- collection_type: postman
  name: NexHealth Adjustment Types Institutions API
  slug: postman-nexhealth-institutions-api
- collection_type: postman
  name: NexHealth Adjustment Types Insurance API
  slug: postman-nexhealth-insurance-api
- collection_type: postman
  name: NexHealth Adjustment Types Locations API
  slug: postman-nexhealth-locations-api
- collection_type: postman
  name: NexHealth Adjustment Types Nex Staff API
  slug: postman-nexhealth-nex-staff-api
- collection_type: postman
  name: NexHealth Adjustment Types Onboardings API
  slug: postman-nexhealth-onboardings-api
- collection_type: postman
  name: NexHealth Adjustment Types Operatories API
  slug: postman-nexhealth-operatories-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Alerts API
  slug: postman-nexhealth-patient-alerts-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Documents API
  slug: postman-nexhealth-patient-documents-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Recalls API
  slug: postman-nexhealth-patient-recalls-api
- collection_type: postman
  name: NexHealth Adjustment Types Patients API
  slug: postman-nexhealth-patients-api
- collection_type: postman
  name: NexHealth Adjustment Types Payment Plans API
  slug: postman-nexhealth-payment-plans-api
- collection_type: postman
  name: NexHealth Adjustment Types Payment Types API
  slug: postman-nexhealth-payment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Payments API
  slug: postman-nexhealth-payments-api
- collection_type: postman
  name: NexHealth Adjustment Types Procedures API
  slug: postman-nexhealth-procedures-api
- collection_type: postman
  name: NexHealth Adjustment Types Providers API
  slug: postman-nexhealth-providers-api
- collection_type: postman
  name: NexHealth Adjustment Types Recall Types API
  slug: postman-nexhealth-recall-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Sync Status API
  slug: postman-nexhealth-sync-status-api
- collection_type: postman
  name: NexHealth Adjustment Types Treatment Plans API
  slug: postman-nexhealth-treatment-plans-api
- collection_type: postman
  name: NexHealth Adjustment Types Webhook Endpoints API
  slug: postman-nexhealth-webhook-endpoints-api
- collection_type: postman
  name: NexHealth Adjustment Types Webhook Subscriptions API
  slug: postman-nexhealth-webhook-subscriptions-api
- collection_type: postman
  name: NexHealth Adjustment Types Working Hours API
  slug: postman-nexhealth-working-hours-api
- collection_type: open
  name: NexHealth Adjustment Types API
  slug: open-nexhealth-adjustment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Adjustments API
  slug: open-nexhealth-adjustments-api
- collection_type: open
  name: NexHealth Adjustment Types Appointment Types API
  slug: open-nexhealth-appointment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Appointments API
  slug: open-nexhealth-appointments-api
- collection_type: open
  name: NexHealth Adjustment Types Authenticates API
  slug: open-nexhealth-authenticates-api
- collection_type: open
  name: NexHealth Adjustment Types Available Slots API
  slug: open-nexhealth-available-slots-api
- collection_type: open
  name: NexHealth Adjustment Types Balances API
  slug: open-nexhealth-balances-api
- collection_type: open
  name: NexHealth Adjustment Types Charges API
  slug: open-nexhealth-charges-api
- collection_type: open
  name: NexHealth Adjustment Types Claims API
  slug: open-nexhealth-claims-api
- collection_type: open
  name: NexHealth Adjustment Types Clinical Notes API
  slug: open-nexhealth-clinical-notes-api
- collection_type: open
  name: NexHealth Adjustment Types Document Types API
  slug: open-nexhealth-document-types-api
- collection_type: open
  name: NexHealth Adjustment Types Fee Schedules API
  slug: open-nexhealth-fee-schedules-api
- collection_type: open
  name: NexHealth Adjustment Types Institutions API
  slug: open-nexhealth-institutions-api
- collection_type: open
  name: NexHealth Adjustment Types Insurance API
  slug: open-nexhealth-insurance-api
- collection_type: open
  name: NexHealth Adjustment Types Locations API
  slug: open-nexhealth-locations-api
- collection_type: open
  name: NexHealth Adjustment Types Nex Staff API
  slug: open-nexhealth-nex-staff-api
- collection_type: open
  name: NexHealth Adjustment Types Onboardings API
  slug: open-nexhealth-onboardings-api
- collection_type: open
  name: NexHealth Adjustment Types Operatories API
  slug: open-nexhealth-operatories-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Alerts API
  slug: open-nexhealth-patient-alerts-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Documents API
  slug: open-nexhealth-patient-documents-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Recalls API
  slug: open-nexhealth-patient-recalls-api
- collection_type: open
  name: NexHealth Adjustment Types Patients API
  slug: open-nexhealth-patients-api
- collection_type: open
  name: NexHealth Adjustment Types Payment Plans API
  slug: open-nexhealth-payment-plans-api
- collection_type: open
  name: NexHealth Adjustment Types Payment Types API
  slug: open-nexhealth-payment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Payments API
  slug: open-nexhealth-payments-api
- collection_type: open
  name: NexHealth Adjustment Types Procedures API
  slug: open-nexhealth-procedures-api
- collection_type: open
  name: NexHealth Adjustment Types Providers API
  slug: open-nexhealth-providers-api
- collection_type: open
  name: NexHealth Adjustment Types Recall Types API
  slug: open-nexhealth-recall-types-api
- collection_type: open
  name: NexHealth Adjustment Types Sync Status API
  slug: open-nexhealth-sync-status-api
- collection_type: open
  name: NexHealth Adjustment Types Treatment Plans API
  slug: open-nexhealth-treatment-plans-api
- collection_type: open
  name: NexHealth Adjustment Types Webhook Endpoints API
  slug: open-nexhealth-webhook-endpoints-api
- collection_type: open
  name: NexHealth Adjustment Types Webhook Subscriptions API
  slug: open-nexhealth-webhook-subscriptions-api
- collection_type: open
  name: NexHealth Adjustment Types Working Hours API
  slug: open-nexhealth-working-hours-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nexhealth.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nexhealth.com/resources/rss.xml
- group: commercial
  href: https://artifacts.apis.io/nexhealth/plans/nexhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexhealth-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/capabilities/nexhealth-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nexhealth-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nexhealth/overview
- group: docs
  href: https://artifacts.apis.io/nexhealth/openapi/_original/nexhealth-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/nexhealth-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/nexhealth/authentication/nexhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexhealth-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/agentic-access/nexhealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexhealth-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/conventions/nexhealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexhealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/errors/nexhealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexhealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/lifecycle/nexhealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexhealth-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nexhealth.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.nexhealth.com/docs/api-v2-to-v20240412-migration-guide
- group: operate
  href: https://artifacts.apis.io/nexhealth/changelog/nexhealth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexhealth-changelog.yml
- group: start
  href: https://artifacts.apis.io/nexhealth/sandbox/nexhealth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nexhealth-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/data-model/nexhealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexhealth-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/conformance/nexhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-trust-center.yml
  title: ''
  type: Compliance
  url: security/nexhealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexhealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexhealth-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/mcp/nexhealth-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nexhealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/llms/nexhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexhealth-llms.txt
- group: other
  href: https://artifacts.apis.io/nexhealth/overlays/nexhealth-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexhealth-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nexhealth/packages/nexhealth-packages.yml
  title: ''
  type: Packages
  url: packages/nexhealth-packages.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/asyncapi/nexhealth-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexhealth-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nexhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexhealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexhealth.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexhealth.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.nexhealth.com/reference/contact-us-1
- group: company
  title: ''
  type: Blog
  url: https://www.nexhealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexhealth
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexhealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developers.nexhealth.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexhealth.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/19774779-358d4afa-f4b1-4aac-8167-2d73f9a92882
- group: company
  title: ''
  type: Website
  url: https://www.nexhealth.com
- group: commercial
  href: https://artifacts.apis.io/nexhealth/terms/nexhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/privacy/nexhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexhealth-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nexhealth/deprecation/nexhealth-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nexhealth-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/eligibility/nexhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexhealth/ai-preferences/nexhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexhealth/data-license/nexhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexhealth-data-license.yml
created: '2026-07-17'
description: NexHealth is a universal, real-time API for healthcare that lets developers read from and write to dozens of electronic health record (EHR) and practice management systems through a single standardized interface. The NexHealth Synchronizer API covers patients, providers, locations, scheduling and available slots, appointments, working hours, clinical notes, treatment plans, documents, insurance (plans, coverages, claims, balances), and practice financials (charges, payments, adjustments, fee schedules), with signed webhooks for real-time events. It is used across dental and medical practices and by health-tech companies building scheduling, billing, and patient-engagement products.
finops:
- has_sources: true
  method: derived
  name: NexHealth Finops
  primary_unit: ''
  service_category: ''
  slug: nexhealth-finops
  template: true
image: https://files.readme.io/85735db-Full_Logo_White.svg
layout: provider
modified: '2026-10-06'
name: NexHealth
nav: Providers
network: true
overview: 'NexHealth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Adjustment Types API, Adjustments API, Appointment Types API, and 30 more. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and Scheduling.


  The NexHealth catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  NexHealth''s developer surface includes engineering blog, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: NexHealth Plans Pricing
  plan_count: 1
  slug: nexhealth-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: NexHealth API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 10
  slug: nexhealth-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 12.1
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 61.3
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexhealth/nexhealth-2026-08-07T185152.png
security:
- kind: authentication
  name: NexHealth Authentication
  slug: nexhealth-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NexHealth Domain Security
  slug: nexhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: NexHealth Trust Center
  slug: nexhealth-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: Book a patient appointment
  slug: nexhealth-book-an-appointment
- name: Register webhooks and subscribe to practice events
  slug: nexhealth-setup-webhooks
- name: Sync patients and appointments from a practice
  slug: nexhealth-sync-patient-data
slug: nexhealth
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- Scheduling
- Appointments
- Dental
- Patients
- Health Records
- Insurance
- Webhook
website: https://www.nexhealth.com
---
