---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Solum Health Agentic Access
  operation_count: 29
  slug: solum-health-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 1
apis:
- description: Public, unauthenticated remote MCP server hosted on the Solum Health documentation site that lets agents search the knowledge base, read documentation files and submit page feedback. It covers documen
  name: Solum Health Docs MCP
  slug: solum-health-docs-mcp
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Monitoring API from Solum Health, for monitoring.
  name: Solum Health Monitoring API
  slug: solum-health-monitoring-api
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Patient External IDs API from Solum Health, for patient external ids.
  name: Solum Health Patient External IDs API
  slug: solum-health-patient-external-ids-api
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Patient Policies API from Solum Health, for patient policies.
  name: Solum Health Patient Policies API
  slug: solum-health-patient-policies-api
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Patients API from Solum Health, for patients.
  name: Solum Health Patients API
  slug: solum-health-patients-api
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Specialties API from Solum Health, for specialties.
  name: Solum Health Specialties API
  slug: solum-health-specialties-api
- baseURL: https://api.getsolum.com
  baseurl_source: declared
  description: The Verification of Benefits API from Solum Health, for verification of benefits.
  name: Solum Health Verification of Benefits API
  slug: solum-health-verification-of-benefits-api
artifact_total: 26
asyncapis:
- description: ''
  name: Solum Health Webhooks
  slug: solum-health-webhooks
common:
- group: build
  href: https://artifacts.apis.io/solum-health/integrations/solum-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/solum-health-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/solum-health/agentic-access/solum-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solum-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/solum-health/rules/solum-health-rules.yml
  title: ''
  type: Spectral
  url: rules/solum-health-rules.yml
- group: design
  href: https://artifacts.apis.io/solum-health/json-ld/solum-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solum-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/solum-health/vocabulary/solum-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solum-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solum-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solum-health/asyncapi/solum-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/solum-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/solum-health/data-model/solum-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solum-health-data-model.yml
- group: operate
  href: https://artifacts.apis.io/solum-health/changelog/solum-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solum-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/solum-health/conventions/solum-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/solum-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/solum-health/conventions/solum-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solum-health-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getsolum.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getsolum.com/
- group: design
  href: https://artifacts.apis.io/solum-health/lifecycle/solum-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solum-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solum-health/errors/solum-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solum-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solum-health/conformance/solum-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solum-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/solum-health/overlays/solum-health-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solum-health-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/solum-health/llms/solum-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solum-health-llms.txt
- group: other
  href: https://artifacts.apis.io/solum-health/a2a/solum-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solum-health-a2a.yml
- group: build
  href: https://artifacts.apis.io/solum-health/mcp/solum-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/solum-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/solum-health/well-known/solum-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solum-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/solum-health/hosts/solum-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solum-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/solum-health/vendors/solum-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solum-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solum-health/authentication/solum-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solum-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solum-health/security/solum-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solum-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/solum-health/security/solum-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solum-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsolum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getsolum.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getsolum.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getsolum.com/api-reference/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getsolum.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://getsolum.com/blog
- group: auth
  title: ''
  type: Security
  url: https://getsolum.com/security
- group: start
  title: ''
  type: Login
  url: https://app.getsolum.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsolum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsolum.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solum-health
- group: operate
  title: ''
  type: Contact
  url: https://getsolum.com/book
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://getsolum.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getsolum.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://getsolum.com/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://getsolum.com/privacy-policy
created: '2026-12-23'
description: Solum Health builds Annie, an AI insurance coordinator for outpatient practices and revenue-cycle teams that verifies benefits by CPT code, runs eligibility checks, discovers and monitors coverage, and manages prior authorizations before care starts. Its public REST API (api.getsolum.com, X-API-Key auth) lets clinics create and upsert patients, manage patient insurance policies, and request, review and follow up on verifications of benefits, with HMAC-signed, PHI-free webhooks for patient and task events. Solum is backed by Y Combinator.
image: https://getsolum.com/og-image-homepage.png?v=3
json_schemas:
- name: PatientCreateRequest
  property_count: 26
  slug: solum-health-patient-create-request
- name: PatientPolicy
  property_count: 29
  slug: solum-health-patient-policy
- name: PatientPolicyUpdateRequest
  property_count: 17
  slug: solum-health-patient-policy-update-request
- name: PatientUpdateRequest
  property_count: 25
  slug: solum-health-patient-update-request
- name: PatientUpsertRequest
  property_count: 25
  slug: solum-health-patient-upsert-request
- name: Vob
  property_count: 28
  slug: solum-health-vob
jsonld:
- class_count: 120
  name: Solum Health Context
  property_count: 304
  slug: solum-health-context
layout: provider
mcp_servers:
- description: ''
  name: Solum Health MCP Server
  slug: mcp
modified: '2026-12-23'
name: Solum Health
nav: Providers
network: true
overview: 'Solum Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Monitoring API, Patient External IDs API, Patient Policies API, and 4 more. Tagged areas include Company, Healthcare, Insurance Verification, Eligibility, and Prior Authorization.


  The Solum Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Solum Health''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Solum Health Plans Pricing
  plan_count: 0
  slug: solum-health-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Solum Health Rate Limits
  slug: solum-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Solum Health API Rules
  rule_count: 48
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 11
  slug: solum-health-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 12.1
      score: 34.9
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 51.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Solum Health Authentication
  slug: solum-health-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Solum Health Domain Security
  slug: solum-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solum Health Trust Center
  slug: solum-health-trust-center
  summary_line: SOC 2, HIPAA, FIPS 140
skill_count: 3
skills:
- name: onboard-patient-and-verify-benefits
  slug: solum-health-onboard-patient-and-verify-benefits
  url: https://artifacts.apis.io/solum-health/skills/solum-health-onboard-patient-and-verify-benefits.md
- name: review-and-close-vob
  slug: solum-health-review-and-close-vob
  url: https://artifacts.apis.io/solum-health/skills/solum-health-review-and-close-vob.md
- name: solumhealth
  slug: solum-health-solumhealth
  url: https://artifacts.apis.io/solum-health/skills/solum-health-solumhealth.md
slug: solum-health
tags:
- Company
- Healthcare
- Insurance Verification
- Eligibility
- Prior Authorization
- Revenue Cycle Management
- Patients
- Artificial Intelligence
- Webhook
website: https://getsolum.com/
---
