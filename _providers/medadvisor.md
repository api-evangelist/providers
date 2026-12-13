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
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 90
  human_in_the_loop: 1
  name: MedAdvisor Agentic Access
  operation_count: 174
  slug: medadvisor-agentic-access
  summary_line: 174 operations · 90 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The 3rd-Party Integration API from MedAdvisor — 4 operation(s) for 3rd-party integration.
  name: MedAdvisor 3rd-Party Integration API
  slug: medadvisor-3rd-party-integration-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Account API from MedAdvisor — 1 operation(s) for account.
  name: MedAdvisor Account API
  slug: medadvisor-account-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Booking API from MedAdvisor — 27 operation(s) for booking.
  name: MedAdvisor Booking API
  slug: medadvisor-booking-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The BookingService API from MedAdvisor — 34 operation(s) for bookingservice.
  name: MedAdvisor Booking Service API
  slug: medadvisor-bookingservice-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The CalendarSetting API from MedAdvisor — 6 operation(s) for calendarsetting.
  name: MedAdvisor Calendar Setting API
  slug: medadvisor-calendarsetting-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Clinic API from MedAdvisor — 8 operation(s) for clinic.
  name: MedAdvisor Clinic API
  slug: medadvisor-clinic-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Communication API from MedAdvisor — 6 operation(s) for communication.
  name: MedAdvisor Communication API
  slug: medadvisor-communication-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Config API from MedAdvisor — 2 operation(s) for config.
  name: MedAdvisor Config API
  slug: medadvisor-config-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The HeadOffice API from MedAdvisor — 6 operation(s) for headoffice.
  name: MedAdvisor Head Office API
  slug: medadvisor-headoffice-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Inbox API from MedAdvisor — 8 operation(s) for inbox.
  name: MedAdvisor Inbox API
  slug: medadvisor-inbox-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Logging API from MedAdvisor — 1 operation(s) for logging.
  name: MedAdvisor Logging API
  slug: medadvisor-logging-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Pharmacist API from MedAdvisor — 3 operation(s) for pharmacist.
  name: MedAdvisor Pharmacist API
  slug: medadvisor-pharmacist-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The Pharmacy API from MedAdvisor — 31 operation(s) for pharmacy.
  name: MedAdvisor Pharmacy API
  slug: medadvisor-pharmacy-api
- baseURL: https://pharmacy-unified.api.medadvisor.com.au
  baseurl_source: declared
  description: The RefillOrder API from MedAdvisor — 14 operation(s) for refillorder.
  name: MedAdvisor Refill Order API
  slug: medadvisor-refillorder-api
artifact_total: 24
collections:
- collection_type: open
  name: Pharmacy Unified API v2.0
  slug: open-medadvisor-pharmacy-unified-v2
- collection_type: open
  name: Pharmacy Unified API v1.0
  slug: open-medadvisor-pharmacy-unified
common:
- group: other
  href: https://artifacts.apis.io/medadvisor/capabilities/medadvisor-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/medadvisor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/medadvisor/agentic-access/medadvisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medadvisor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/medadvisor/security/medadvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medadvisor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medadvisor/authentication/medadvisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medadvisor-authentication.yml
- group: docs
  href: https://artifacts.apis.io/medadvisor/openapi/_original/medadvisor-pharmacy-unified-v2-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/medadvisor-pharmacy-unified-v2-openapi.json
- group: design
  href: https://artifacts.apis.io/medadvisor/conventions/medadvisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medadvisor-conventions.yml
- group: design
  href: https://artifacts.apis.io/medadvisor/errors/medadvisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medadvisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medadvisor/lifecycle/medadvisor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medadvisor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medadvisor/data-model/medadvisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medadvisor-data-model.yml
- group: design
  href: https://artifacts.apis.io/medadvisor/conformance/medadvisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medadvisor-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.medadvisorsolutions.com/en-au/data-and-privacy
- group: auth
  href: https://artifacts.apis.io/medadvisor/security/medadvisor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medadvisor-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/medadvisor/mcp/medadvisor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/medadvisor-mcp.yml
- group: build
  href: https://artifacts.apis.io/medadvisor/mcp/medadvisor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/medadvisor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medadvisor/llms/medadvisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medadvisor-llms.txt
- group: other
  href: https://artifacts.apis.io/medadvisor/overlays/medadvisor-pharmacy-unified-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medadvisor-pharmacy-unified-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/medadvisor/overlays/medadvisor-pharmacy-unified-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medadvisor-pharmacy-unified-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/medadvisor/skills/medadvisor-third-party-escript-integration.md
  title: ''
  type: AgentSkill
  url: skills/medadvisor-third-party-escript-integration.md
- group: agent
  href: https://artifacts.apis.io/medadvisor/skills/medadvisor-book-pharmacy-service.md
  title: ''
  type: AgentSkill
  url: skills/medadvisor-book-pharmacy-service.md
- group: agent
  href: https://artifacts.apis.io/medadvisor/skills/medadvisor-fulfil-refill-order.md
  title: ''
  type: AgentSkill
  url: skills/medadvisor-fulfil-refill-order.md
- group: company
  title: ''
  type: Website
  url: https://www.medadvisor.com.au
- group: company
  title: ''
  type: CompanyWebsite
  url: https://www.medadvisorsolutions.com/
- group: docs
  title: ''
  type: APIReference
  url: https://pharmacy-unified.api.medadvisor.com.au/swagger/
- group: docs
  title: ''
  type: Documentation
  url: https://support.medadvisor.com.au
- group: operate
  title: ''
  type: Support
  url: https://support.medadvisor.com.au
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medadvisor.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medadvisorsolutions.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.medadvisorsolutions.com/contact
created: '2026-07-24'
description: MedAdvisor (MedAdvisor Solutions) is an Australian-founded, ASX-listed medication management and patient engagement technology company whose pharmacy workflow software runs in more than 95% of Australian community pharmacies and reaches over 4 million patients. Its clinician-facing platform - the web-based "MedAdvisor for Pharmacy" that replaced the long-running PlusOne desktop software - handles dispense workflow, medication adherence, appointment and service booking (vaccinations, health checks, scope-of-practice services), e-script (eScript) token handling, refill ordering, and omnichannel patient communication, alongside a consumer medication app. On the developer side MedAdvisor exposes a real, Swagger-documented HTTP REST surface, the Pharmacy Unified API, at pharmacy-unified.api.medadvisor.com.au, including a "3rd-Party Integration" family (partner login, pharmacy lookup, eScript status, and order notification into the pharmacy PlusOne inbox) for third-party widgets and
  eCommerce integrations. Authentication is a JWT bearer token obtained via a clientId/clientSecret plus Base64-encoded pharmacy credentials exchange; the surface is HL7/HTTP REST rather than HL7 FHIR - no public FHIR CapabilityStatement or SMART-on-FHIR configuration is served. Home market is Australia, positioned as the dominant community-pharmacy engagement layer sitting between dispense systems, pharmaceutical programs, and patients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-16'
name: MedAdvisor
nav: Providers
network: true
overview: 'MedAdvisor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including 3rd-Party Integration API, Account API, Booking API, and 11 more. Tagged areas include Healthcare, Australia, Pharmacy, Medication Management, and Medication Adherence.


  The MedAdvisor catalog on APIs.io includes 1 Spectral governance ruleset.


  MedAdvisor''s developer surface includes authentication, API reference, documentation, support, and 24 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MedAdvisor API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 9
  slug: medadvisor-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 12.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 48.9
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 71.4
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/medadvisor/medadvisor-2026-08-07T172313.png
security:
- kind: authentication
  name: MedAdvisor Authentication
  slug: medadvisor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MedAdvisor Domain Security
  slug: medadvisor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: MedAdvisor Trust Center
  slug: medadvisor-trust-center
  summary_line: ISO 27001, HIPAA, GDPR, Australian Privacy Principles
skill_count: 3
skills:
- name: Book a pharmacy clinical service
  slug: medadvisor-book-pharmacy-service
- name: Fulfil a medication refill order
  slug: medadvisor-fulfil-refill-order
- name: Third-party eScript & order integration
  slug: medadvisor-third-party-escript-integration
slug: medadvisor
tags:
- Healthcare
- Australia
- Pharmacy
- Medication Management
- Medication Adherence
- e-Prescribing
- E Script
- Patient Engagement
- Appointment Booking
- Digital Health
- Healthcare API
website: https://www.medadvisor.com.au
---
