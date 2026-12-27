---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Vetnio Agentic Access
  operation_count: 113
  slug: vetnio-agentic-access
  summary_line: 113 operations · 48 acting
api_count: 2
apis:
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Animal owners. A client owns one or more patients in a workspace.
  name: Vetnio Clients API
  slug: vetnio-clients-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: A consultation is one visit. It is the container for its recordings, transcript, uploaded files, linked patient and generated records.
  name: Vetnio Consultations API
  slug: vetnio-consultations-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Read-only exports of an organization''s, clinic''s or user''s own configuration: templates, settings and transcription terms, including retained versions. Requires a personal key (or session) with admin '
  name: Vetnio Customer Content API
  slug: vetnio-customer-content-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Read-only access to your organization's **usage statistics** in Vetnio, for BI tools, dashboards and data warehouses. It returns the same table as **Organization → Export** in the app. It never return
  name: Vetnio Data Export API
  slug: vetnio-data-export-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Structured templates: a typed set of fields that Vetnio fills to produce a form-like document instead of free text.'
  name: Vetnio JSON Templates API
  slug: vetnio-json-templates-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Endpoints for clinics that use the Link practice-management system: status, customer and animal lookup, form templates and export.'
  name: Vetnio Link API
  slug: vetnio-link-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: The OpenAPI document describing this API.
  name: Vetnio Meta API
  slug: vetnio-meta-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Animal patients. Each patient belongs to one client (owner) and can be linked to consultations.
  name: Vetnio Patients API
  slug: vetnio-patients-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Upload consultation audio, start transcription and read partial (live) transcripts.
  name: Vetnio Recordings API
  slug: vetnio-recordings-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Documents attached to a consultation: the clinical note, client communication, referral letter and structured documents. Read, write, generate and inspect their retained versions.'
  name: Vetnio Records API
  slug: vetnio-records-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Operations that return a short-lived pre-signed storage URL. Send the file bytes directly to that URL, not to the Vetnio API.
  name: Vetnio Signed URL API
  slug: vetnio-signed-url-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Instructions that control how Vetnio writes clinical notes and other free-text documents.
  name: Vetnio Templates API
  slug: vetnio-templates-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Partial and complete transcripts produced from a consultation's recordings.
  name: Vetnio Transcriptions API
  slug: vetnio-transcriptions-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: Files attached to a consultation, such as lab results or referral letters. Vetnio extracts their content so it can be used when generating documents.
  name: Vetnio Uploaded Files API
  slug: vetnio-uploaded-files-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: The authenticated user and their registered devices.
  name: Vetnio User API
  slug: vetnio-user-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Endpoints for clinics that use VetManager: status, patient search, creating or recovering the visit for a consultation, and clinical-note export.'
  name: Vetnio Vetmanager API
  slug: vetnio-vetmanager-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'VetsGPT, Vetnio''s clinical assistant: chats, messages, consultation and patient context, attachments and feedback.'
  name: Vetnio Vetsgpt API
  slug: vetnio-vetsgpt-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: 'Endpoints for clinics that use Vettigo: status, client and patient lookup, and clinical-note export.'
  name: Vetnio Vettigo API
  slug: vetnio-vettigo-api
- baseURL: https://vetnio.com/api/v2
  baseurl_source: declared
  description: A workspace is one veterinary clinic in Vetnio. It scopes every clinical resource; a user can belong to several workspaces with a different role in each.
  name: Vetnio Workspaces API
  slug: vetnio-workspaces-api
artifact_total: 38
common:
- group: build
  href: https://artifacts.apis.io/vetnio/integrations/vetnio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vetnio-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/vetnio/agentic-access/vetnio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vetnio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vetnio/rate-limits/vetnio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vetnio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vetnio/rules/vetnio-rules.yml
  title: ''
  type: Spectral
  url: rules/vetnio-rules.yml
- group: design
  href: https://artifacts.apis.io/vetnio/json-ld/vetnio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vetnio-context.jsonld
- group: design
  href: https://artifacts.apis.io/vetnio/vocabulary/vetnio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vetnio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vetnio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vetnio/data-model/vetnio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vetnio-data-model.yml
- group: design
  href: https://artifacts.apis.io/vetnio/conventions/vetnio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vetnio-conventions.yml
- group: design
  href: https://artifacts.apis.io/vetnio/conventions/vetnio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vetnio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vetnio/security/vetnio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vetnio-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/vetnio/lifecycle/vetnio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vetnio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vetnio/lifecycle/vetnio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vetnio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vetnio/errors/vetnio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vetnio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vetnio/conformance/vetnio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vetnio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vetnio/llms/vetnio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetnio-llms.txt
- group: auth
  href: https://artifacts.apis.io/vetnio/well-known/vetnio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vetnio-security.txt
- group: agent
  href: https://artifacts.apis.io/vetnio/well-known/vetnio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vetnio-well-known.yml
- group: other
  href: https://artifacts.apis.io/vetnio/hosts/vetnio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vetnio-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetnio/vendors/vetnio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vetnio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vetnio/authentication/vetnio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vetnio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vetnio/security/vetnio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vetnio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vetnio/security/vetnio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetnio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetnio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vetnio.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vetnio.com/developers
- group: company
  title: ''
  type: Blog
  url: https://vetnio.com/blog
- group: start
  title: ''
  type: Login
  url: https://vetnio.com/auth/signIn
- group: company
  title: ''
  type: Newsroom
  url: https://vetnio.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetnio.com/home/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetnio.com/home/en/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://vetnio.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vetnio/
- group: other
  title: ''
  type: DataResidency
  url: https://vetnio.com/home/en/gdpr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vetnio.com/home/en/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://vetnio.com/home/en/gdpr
created: '2026-12-24'
description: Vetnio is a Stockholm-based (Vetnio AB) AI co-pilot and scribe for veterinarians, backed by Y Combinator. It records consultations between veterinary professionals and pet owners and automatically generates clinical notes, client communication, referral letters and other documentation, and offers VetsGPT, a clinical assistant. Its public REST API (v2) gives practice-management systems, clinic groups and partners programmatic access to clinics (workspaces), consultations, recordings, transcripts, AI-written records, patients, clients, templates, data export and practice-system integrations such as Provet, Vettigo, VetManager and Link.
image: https://vetnio.com/favicon.ico
json_schemas:
- name: Link export result
  property_count: 5
  slug: vetnio-link-export-result
- name: Organization content export
  property_count: 7
  slug: vetnio-organization-content-export
- name: Organization export overview
  property_count: 4
  slug: vetnio-organization-export-overview
- name: User content export
  property_count: 7
  slug: vetnio-user-content-export
- name: Workspace content export
  property_count: 7
  slug: vetnio-workspace-content-export
- name: Workspace template export page
  property_count: 4
  slug: vetnio-workspace-template-export-page
jsonld:
- class_count: 72
  name: Vetnio Context
  property_count: 165
  slug: vetnio-context
layout: provider
modified: '2026-12-24'
name: Vetnio
nav: Providers
network: true
overview: 'Vetnio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Clients API, Consultations API, Customer Content API, and 16 more. Tagged areas include Company, Veterinary, Artificial Intelligence, Medical Scribe, and Clinical Documentation.


  The Vetnio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vetnio''s developer surface includes authentication, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: Vetnio Plans Pricing
  plan_count: 0
  slug: vetnio-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Vetnio Rate Limits
  slug: vetnio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Vetnio API Rules
  rule_count: 69
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 16
  slug: vetnio-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 12.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Vetnio Authentication
  slug: vetnio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vetnio Domain Security
  slug: vetnio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vetnio Vulnerability Disclosure
  slug: vetnio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: vetnio-ask-vetsgpt
  slug: vetnio-ask-vetsgpt
  url: https://artifacts.apis.io/vetnio/skills/vetnio-ask-vetsgpt.md
- name: vetnio-create-and-retrieve-patient
  slug: vetnio-create-and-retrieve-patient
  url: https://artifacts.apis.io/vetnio/skills/vetnio-create-and-retrieve-patient.md
- name: vetnio-create-client
  slug: vetnio-create-client
  url: https://artifacts.apis.io/vetnio/skills/vetnio-create-client.md
- name: vetnio-document-a-visit
  slug: vetnio-document-a-visit
  url: https://artifacts.apis.io/vetnio/skills/vetnio-document-a-visit.md
- name: vetnio-workspace-management
  slug: vetnio-workspace-management
  url: https://artifacts.apis.io/vetnio/skills/vetnio-workspace-management.md
slug: vetnio
tags:
- Company
- Veterinary
- Artificial Intelligence
- Medical Scribe
- Clinical Documentation
- Healthcare
- Speech-to-Text
- Practice Management
website: https://vetnio.com/
---
