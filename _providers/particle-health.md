---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Particle Health Agentic Access
  operation_count: 67
  slug: particle-health-agentic-access
  summary_line: 67 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: OAuth 2 client-credentials JWT issuance.
  name: Particle Health Authentication API
  slug: particle-health-authentication-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Batch query orchestration over patient cohorts.
  name: Particle Health Batches API
  slug: particle-health-batches-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: C-CDA clinical document retrieval.
  name: Particle Health CCDA API
  slug: particle-health-ccda-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Incremental change retrieval since a previous query.
  name: Particle Health Deltas API
  slug: particle-health-deltas-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Document upload, retrieval, and deletion.
  name: Particle Health Documents API
  slug: particle-health-documents-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: FHIR R4 resource search and read.
  name: Particle Health FHIR API
  slug: particle-health-fhir-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Query result file download.
  name: Particle Health Files API
  slug: particle-health-files-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Flat (normalized columnar) clinical data domains.
  name: Particle Health Flat API
  slug: particle-health-flat-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: HL7v2 ADT messages.
  name: Particle Health HL7v2 API
  slug: particle-health-hl7v2-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Directory search over connected network organizations.
  name: Particle Health NetworkParticipants API
  slug: particle-health-networkparticipants-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Project-level webhook notification configuration.
  name: Particle Health Notifications API
  slug: particle-health-notifications-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient demographic registration and lookup.
  name: Particle Health Patients API
  slug: particle-health-patients-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Project and service-account management.
  name: Particle Health Projects API
  slug: particle-health-projects-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient provider mapping across the network.
  name: Particle Health ProviderMap API
  slug: particle-health-providermap-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: One-time network query orchestration.
  name: Particle Health Queries API
  slug: particle-health-queries-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Real-time encounter, transition, and ADT alerts.
  name: Particle Health Signal API
  slug: particle-health-signal-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient subscription management for Signal.
  name: Particle Health Subscriptions API
  slug: particle-health-subscriptions-api
arazzos:
- description: Register a patient, subscribe to encounter (ADT) notifications, trigger a sandbox event, and retrieve the resulting HL7 v2 messages.
  name: Particle Health ADT Event Subscription
  slug: particle-health-adt-subscription-workflow
- description: Submit a clinical document to the network, then retrieve it and list all documents on file for the patient.
  name: Particle Health Clinical Document Exchange
  slug: particle-health-clinical-document-exchange-workflow
- description: Create a FHIR Patient, run a FHIR-native network query, poll for completion, then search and read individual US Core resources.
  name: Particle Health FHIR R4 Resource Query
  slug: particle-health-fhir-r4-resource-query-workflow
- description: Register a patient, run a network query, then discover which providers and organizations hold records for that patient.
  name: Particle Health Network Provider Discovery
  slug: particle-health-network-provider-discovery-workflow
- description: Authenticate, register a patient demographic, run a national query across the health information networks, poll until the query completes, then collect the aggregated clinical record.
  name: Particle Health National Patient Record Retrieval
  slug: particle-health-patient-record-retrieval-workflow
artifact_total: 76
asyncapis:
- description: ''
  name: Particle Health Webhooks
  slug: particle-health-webhooks
collections:
- collection_type: postman
  name: Particle Health Authentication API
  slug: postman-particle-health-authentication-api
- collection_type: postman
  name: Particle Health Authentication Batches API
  slug: postman-particle-health-batches-api
- collection_type: postman
  name: Particle Health Authentication CCDA API
  slug: postman-particle-health-ccda-api
- collection_type: postman
  name: Particle Health Authentication Deltas API
  slug: postman-particle-health-deltas-api
- collection_type: postman
  name: Particle Health Authentication Documents API
  slug: postman-particle-health-documents-api
- collection_type: postman
  name: Particle Health Authentication FHIR API
  slug: postman-particle-health-fhir-api
- collection_type: postman
  name: Particle Health Authentication Files API
  slug: postman-particle-health-files-api
- collection_type: postman
  name: Particle Health Authentication Flat API
  slug: postman-particle-health-flat-api
- collection_type: postman
  name: Particle Health Authentication HL7v2 API
  slug: postman-particle-health-hl7v2-api
- collection_type: postman
  name: Particle Health Authentication NetworkParticipants API
  slug: postman-particle-health-networkparticipants-api
- collection_type: postman
  name: Particle Health Authentication Notifications API
  slug: postman-particle-health-notifications-api
- collection_type: postman
  name: Particle Health Authentication Patients API
  slug: postman-particle-health-patients-api
- collection_type: postman
  name: Particle Health Authentication Projects API
  slug: postman-particle-health-projects-api
- collection_type: postman
  name: Particle Health Authentication ProviderMap API
  slug: postman-particle-health-providermap-api
- collection_type: postman
  name: Particle Health Authentication Queries API
  slug: postman-particle-health-queries-api
- collection_type: postman
  name: Particle Health Authentication Signal API
  slug: postman-particle-health-signal-api
- collection_type: postman
  name: Particle Health Authentication Subscriptions API
  slug: postman-particle-health-subscriptions-api
- collection_type: open
  name: Particle Health Authentication API
  slug: open-particle-health-authentication-api
- collection_type: open
  name: Particle Health Authentication Batches API
  slug: open-particle-health-batches-api
- collection_type: open
  name: Particle Health Authentication CCDA API
  slug: open-particle-health-ccda-api
- collection_type: open
  name: Particle Health Authentication Deltas API
  slug: open-particle-health-deltas-api
- collection_type: open
  name: Particle Health Authentication Documents API
  slug: open-particle-health-documents-api
- collection_type: open
  name: Particle Health Authentication FHIR API
  slug: open-particle-health-fhir-api
- collection_type: open
  name: Particle Health Authentication Files API
  slug: open-particle-health-files-api
- collection_type: open
  name: Particle Health Authentication Flat API
  slug: open-particle-health-flat-api
- collection_type: open
  name: Particle Health Authentication HL7v2 API
  slug: open-particle-health-hl7v2-api
- collection_type: open
  name: Particle Health Authentication NetworkParticipants API
  slug: open-particle-health-networkparticipants-api
- collection_type: open
  name: Particle Health Authentication Notifications API
  slug: open-particle-health-notifications-api
- collection_type: open
  name: Particle Health Authentication Patients API
  slug: open-particle-health-patients-api
- collection_type: open
  name: Particle Health Authentication Projects API
  slug: open-particle-health-projects-api
- collection_type: open
  name: Particle Health Authentication ProviderMap API
  slug: open-particle-health-providermap-api
- collection_type: open
  name: Particle Health Authentication Queries API
  slug: open-particle-health-queries-api
- collection_type: open
  name: Particle Health Authentication Signal API
  slug: open-particle-health-signal-api
- collection_type: open
  name: Particle Health Authentication Subscriptions API
  slug: open-particle-health-subscriptions-api
- collection_type: open
  name: Particle Health API
  slug: open-particle-health
common:
- group: other
  href: https://artifacts.apis.io/particle-health/capabilities/particle-health-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/particle-health-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/particle-health/overview
- group: agent
  href: https://artifacts.apis.io/particle-health/agentic-access/particle-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/particle-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/particle-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/particle-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/particle-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/authentication/particle-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/particle-health-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParticleHealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/particle-health
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/particle_health
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCMT35sx6GKvA1mzMP6qyVkw
- group: company
  title: ''
  type: Website
  url: https://particlehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.particlehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.particlehealth.com/reference/getting-started
- group: other
  title: ''
  type: Developer
  url: https://docs.particlehealth.com/docs/getting-started-for-developers
- group: start
  title: ''
  type: Sandbox
  url: https://docs.particlehealth.com/docs/test-patient-sandbox
- group: operate
  title: ''
  type: StatusPage
  url: https://status.particlehealth.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.particlehealth.com/docs/
- group: other
  title: ''
  type: Glossary
  url: https://docs.particlehealth.com/docs/glossary
- group: company
  title: ''
  type: Blog
  url: https://particlehealth.com/blog
- group: other
  title: ''
  type: Resources
  url: https://particlehealth.com/resources
- group: operate
  title: ''
  type: Contact
  url: https://particlehealth.com/contact
- group: operate
  title: ''
  type: Support
  url: ''
- group: auth
  title: ''
  type: ComplianceContact
  url: ''
- group: operate
  title: ''
  type: MediaContact
  url: ''
- group: operate
  title: ''
  type: PressReleases
  url: https://particlehealth.com/blog
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/particlehealth/particle-health-api
- group: agent
  title: ''
  type: LLMs
  url: https://docs.particlehealth.com/llms.txt
- group: design
  href: https://artifacts.apis.io/particle-health/json-ld/particle-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/particle-health-context.jsonld
- group: docs
  href: https://artifacts.apis.io/particle-health/json-schema/particle-health-patient-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/particle-health-patient-schema.json
- group: docs
  href: https://artifacts.apis.io/particle-health/json-schema/particle-health-query-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/particle-health-query-schema.json
- group: commercial
  href: https://artifacts.apis.io/particle-health/plans/particle-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/particle-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/particle-health/rate-limits/particle-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/particle-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/particle-health/finops/particle-health-finops.yml
  title: ''
  type: FinOps
  url: finops/particle-health-finops.yml
- group: design
  href: https://artifacts.apis.io/particle-health/vocabulary/particle-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/particle-health-vocabulary.yml
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
- group: build
  href: https://artifacts.apis.io/particle-health/packages/particle-health-packages.yml
  title: ''
  type: Packages
  url: packages/particle-health-packages.yml
- group: build
  href: https://artifacts.apis.io/particle-health/packages/particle-health-packages.yml
  title: ''
  type: SDKs
  url: packages/particle-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/mcp/particle-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/particle-health-mcp.yml
- group: design
  href: https://artifacts.apis.io/particle-health/asyncapi/particle-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/particle-health-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/particle-health/conformance/particle-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/particle-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-trust-center.yml
  title: ''
  type: Compliance
  url: security/particle-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/particle-health/errors/particle-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/particle-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/particle-health/lifecycle/particle-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/particle-health-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/particle-health/lifecycle/particle-health-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/particle-health-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/particle-health-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/particle-health/sandbox/particle-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/particle-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/particle-health/conventions/particle-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/particle-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/particle-health/data-model/particle-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/particle-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/llms/particle-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/particle-health-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://particlehealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://particlehealth.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://particlehealth.com/developers
- group: commercial
  href: https://artifacts.apis.io/particle-health/terms/particle-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/particle-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/particle-health/privacy/particle-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/particle-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/particle-health/compliance/particle-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/particle-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/particle-health/eligibility/particle-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/particle-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/particle-health/ai-preferences/particle-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/particle-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/particle-health/data-license/particle-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/particle-health-data-license.yml
created: '2026-05-24'
description: Particle Health is a healthcare data interoperability platform that aggregates patient medical records from across the US healthcare system into a single RESTful API. Particle is connected to all three nationwide health information exchange networks (Carequality, CommonWell, eHealth Exchange), TEFCA / QHIN partners, state HIEs (Healthix in New York, Manifest MedEx in California), and Surescripts for pharmacy data. The platform exposes patient demographics, clinical resources, and document retrieval via FHIR R4, C-CDA, Flat, and Deltas formats, layered with deduplication, normalization, AI summarization (Particle Snapshot), real-time encounter and transition alerts (Particle Signal), and longitudinal patient journey tracking (Particle Navigator). Customer segments include value-based care organizations, payers, health systems, primary and specialty providers, and digital health developers.
finops:
- has_sources: false
  method: generated
  name: Particle Health Finops
  primary_unit: query
  service_category: API
  slug: particle-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/particle-health.png
json_schemas:
- name: Particle Health Patient
  property_count: 10
  slug: particle-health-patient
- name: Particle Health Query
  property_count: 9
  slug: particle-health-query
jsonld:
- class_count: 0
  name: Particle Health Context
  property_count: 9
  slug: particle-health-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.particlehealth.com.
  name: Particle Health MCP Server
  slug: particle-health-mcp-yml
modified: '2026-08-14'
name: Particle Health
nav: Providers
network: true
overview: 'Particle Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Authentication API, Batches API, CCDA API, and 14 more. Tagged areas include ADT, C-CDA, Care Coordination, Carequality, and Clinical Data.


  The Particle Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Particle Health''s developer surface includes authentication, YouTube channel, documentation, API reference, sandbox, changelog, engineering blog, and 49 more developer resources.'
plans:
- name: Particle Health Plans Pricing
  plan_count: 3
  slug: particle-health-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Particle Health Rate Limits
  slug: particle-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Particle Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: particle-health-jsonschema-spectral-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.85
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 23.5
    contract_quality: 57.7
    developer_ergonomics: 80.2
    discoverability: 76.7
    operational_transparency: 85.7
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/particle-health/particle-health-2026-06-20T191425.png
security:
- kind: authentication
  name: Particle Health Authentication
  slug: particle-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Particle Health Domain Security
  slug: particle-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Particle Health Vulnerability Disclosure
  slug: particle-health-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Particle Health Trust Center
  slug: particle-health-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: particle-health-adt-event-subscription
  slug: particle-health-adt-event-subscription
- name: particle-health-clinical-document-exchange
  slug: particle-health-clinical-document-exchange
- name: particle-health-fhir-r4-resource-query
  slug: particle-health-fhir-r4-resource-query
- name: particle-health-national-patient-record-retrieval
  slug: particle-health-national-patient-record-retrieval
- name: particle-health-network-provider-discovery
  slug: particle-health-network-provider-discovery
slug: particle-health
tags:
- ADT
- C-CDA
- Care Coordination
- Carequality
- Clinical Data
- Common Well
- Deltas
- eHealth Exchange
- Electronic Health Records
- FHIR
- Health Data
- Health Information Exchange
- Healthcare
- HIE
- HL7
- HL7v2
- Interoperability
- Medical Records
- Patients
- Pharmacy
- QHIN
- Surescripts
- TEFCA
- USCDI
website: https://particlehealth.com/
---
