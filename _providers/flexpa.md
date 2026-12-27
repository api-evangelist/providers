---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Flexpa Agentic Access
  operation_count: 47
  slug: flexpa-agentic-access
  summary_line: 47 operations · 10 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.flexpa.com
  baseurl_source: declared
  description: 'The Flexpa API as published by Flexpa at www.flexpa.com/openapi.json, covering OAuth 2.0 / SMART authorization and token introspection, consent records, payer organizations and endpoints, the FHIR R4 '
  name: Flexpa API
  slug: flexpa-api
- baseURL: https://api.flexpa.com
  baseurl_source: declared
  description: Exchanges a Flexpa Consent authorization code (OAuth 2.0 with PKCE) or application credentials for patient and application access tokens used to call the Flexpa FHIR R4 API.
  name: Flexpa Access Tokens API
  phrasing_intents:
  - id: token
    intent: Exchange a code or refresh an access token
    question: What do I send to Flexpa to swap a Link authorization code and PKCE verifier for a Patient Access Token?
  phrasing_ops: 1
  slug: flexpa-access-tokens-api
- baseURL: https://api.flexpa.com
  baseurl_source: declared
  description: Reads patient-consented claims and coverage (ExplanationOfBenefit, Coverage and related resources) from health plans connected through CMS Patient Access APIs, returned as FHIR R4.
  name: Flexpa Claims Data API
  phrasing_intents:
  - id: patientEverything
    intent: Get every record for a patient
    question: Can I pull every resource in a patient's compartment in a single call instead of searching each type?
  - id: patientSummary
    intent: Generate an International Patient Summary
    question: Can I generate an International Patient Summary (IPS) document for a connected patient?
  - id: patientPdf
    intent: Export a patient's health data as a PDF
    question: Can I export a patient's health data as a printable PDF?
  - id: searchExplanationOfBenefit
    intent: Search a patient's insurance claims
    question: How do I list a patient's health insurance claims as ExplanationOfBenefit resources?
  - id: readExplanationOfBenefit
    intent: Get one insurance claim
    question: Can I open a single ExplanationOfBenefit by its resource ID to see the full claim detail?
  phrasing_ops: 5
  slug: flexpa-claims-data-api
- baseURL: https://api.flexpa.com
  baseurl_source: declared
  conformant_ops: 0
  description: Reads a patient's consented records from health plans (CMS Patient Access), EHR patient portals (ONC (g)(10)) and TEFCA Individual Access Services as FHIR R4 resources at https://api.flexpa.com/fhir.
  name: Flexpa FHIR API
  phrasing_intents:
  - id: getCapabilityStatement
    intent: Check which FHIR resources the server supports
    question: Which FHIR resources and operations does the Flexpa server support?
  - id: searchPatient
    intent: Search patients by identifier
    question: Can I find a Patient resource using an identifier such as a member ID?
  - id: readPatient
    intent: Get a patient's demographic record
    question: How do I read one patient's demographics once I have their Patient ID?
  - id: searchCoverage
    intent: Search a patient's insurance coverage
    question: Which health insurance plans cover a given patient?
  - id: readCoverage
    intent: Get one insurance coverage record
    question: What plan, payer and period does one specific Coverage resource describe?
  - id: searchPractitioner
    intent: Look up individual healthcare providers
    question: Can I look up an individual doctor by NPI number?
  - id: searchOrganization
    intent: Look up healthcare organizations
    question: Can I find hospitals or clinics by organizational NPI?
  - id: runViewDefinition
    intent: Extract tabular data with a ViewDefinition
    question: Can I flatten FHIR resources into rows and columns using a SQL-on-FHIR ViewDefinition?
  phrasing_ops: 8
  slug: flexpa-fhir-api
- baseURL: https://api.flexpa.com
  baseurl_source: declared
  description: Starts the Flexpa Consent OAuth 2.0 with PKCE authorization flow, in which the patient selects a health plan, provider or TEFCA exchange and authorizes access. Flexpa Consent replaces Flexpa Link, whi
  name: Flexpa Consent Authorization API
  phrasing_intents:
  - id: authorize
    intent: Start a patient's health plan authorization
    question: Where do I send a patient so they can pick their health insurance plan and authorize my app in Flexpa Link?
  phrasing_ops: 1
  slug: flexpa-link-api
artifact_total: 35
asyncapis:
- description: ''
  name: Flexpa Webhooks
  slug: flexpa-webhooks
collections:
- collection_type: open
  name: Flexpa Access Tokens API
  slug: open-flexpa-access-tokens-api
- collection_type: open
  name: Flexpa Access Tokens Claims Data API
  slug: open-flexpa-claims-data-api
- collection_type: open
  name: Flexpa Access Tokens FHIR API
  slug: open-flexpa-fhir-api
- collection_type: open
  name: Flexpa Access Tokens Link API
  slug: open-flexpa-link-api
- collection_type: open
  name: Flexpa API
  slug: open-flexpa
common:
- group: auth
  title: ''
  type: Security
  url: https://www.flexpa.com/security
- group: auth
  href: https://artifacts.apis.io/flexpa/security/flexpa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexpa-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/flexpa/integrations/flexpa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flexpa-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/flexpa/rules/flexpa-rules.yml
  title: ''
  type: Spectral
  url: rules/flexpa-rules.yml
- group: design
  href: https://artifacts.apis.io/flexpa/json-ld/flexpa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexpa-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexpa/vocabulary/flexpa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexpa-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/flexpa/lifecycle/flexpa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flexpa-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/flexpa/hosts/flexpa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexpa-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexpa/vendors/flexpa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexpa-vendors.yml
- group: other
  href: https://artifacts.apis.io/flexpa/capabilities/flexpa-capability-edges.yml
  title: Flexpa Business Capability Map
  type: CapabilityMap
  url: capabilities/flexpa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flexpa/agentic-access/flexpa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexpa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flexpa/security/flexpa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexpa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flexpa/authentication/flexpa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexpa-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexpa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flexpa
- group: company
  title: ''
  type: Website
  url: https://www.flexpa.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.flexpa.com/docs
- group: commercial
  href: https://artifacts.apis.io/flexpa/plans/flexpa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexpa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flexpa/rate-limits/flexpa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexpa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flexpa/finops/flexpa-finops.yml
  title: ''
  type: FinOps
  url: finops/flexpa-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.flexpa.com/blog
- group: agent
  href: https://artifacts.apis.io/flexpa/well-known/flexpa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexpa-well-known.yml
- group: agent
  href: https://artifacts.apis.io/flexpa/mcp/flexpa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flexpa-mcp.yml
- group: build
  href: https://artifacts.apis.io/flexpa/mcp/flexpa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flexpa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flexpa/llms/flexpa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexpa-llms.txt
- group: build
  href: https://artifacts.apis.io/flexpa/packages/flexpa-packages.yml
  title: ''
  type: Packages
  url: packages/flexpa-packages.yml
- group: build
  href: https://artifacts.apis.io/flexpa/packages/flexpa-packages.yml
  title: ''
  type: SDKs
  url: packages/flexpa-packages.yml
- group: design
  href: https://artifacts.apis.io/flexpa/conventions/flexpa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flexpa-conventions.yml
- group: design
  href: https://artifacts.apis.io/flexpa/errors/flexpa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexpa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexpa/lifecycle/flexpa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flexpa-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://flexpastatus.com
- group: operate
  href: https://artifacts.apis.io/flexpa/changelog/flexpa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flexpa-changelog.yml
- group: design
  href: https://artifacts.apis.io/flexpa/conformance/flexpa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexpa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.flexpa.com
- group: auth
  href: https://artifacts.apis.io/flexpa/security/flexpa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexpa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flexpa/scopes/flexpa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flexpa-scopes.yml
- group: start
  href: https://artifacts.apis.io/flexpa/sandbox/flexpa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flexpa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/flexpa/components/flexpa-components.yml
  title: ''
  type: Components
  url: components/flexpa-components.yml
- group: design
  href: https://artifacts.apis.io/flexpa/data-model/flexpa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexpa-data-model.yml
- group: design
  href: https://artifacts.apis.io/flexpa/asyncapi/flexpa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flexpa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/flexpa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.flexpa.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.flexpa.com/docs/records
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flexpa.com/docs/guides/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.flexpa.com/docs/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flexpa.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.flexpa.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flexpa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flexpa.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/flexpa
- group: commercial
  href: https://artifacts.apis.io/flexpa/terms/flexpa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexpa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexpa/privacy/flexpa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexpa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexpa/eligibility/flexpa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexpa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexpa/ai-preferences/flexpa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexpa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flexpa/data-license/flexpa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexpa-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flexpa/trophe
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flexpa/kinbook
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flexpa.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.flexpa.com/.well-known/agent-skills/index.json
created: '2026-06-21'
description: Flexpa connects patient-consented health records (claims, coverage, labs, notes and medications from health plans, EHRs and TEFCA Individual Access Services) to apps, AI agents and assistants through FHIR R4 APIs and MCP servers. Patients authorize access through Flexpa Consent.
finops:
- has_sources: true
  method: derived
  name: Flexpa Finops
  primary_unit: platform license
  service_category: ''
  slug: flexpa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flexpa.png
json_schemas:
- name: Bundle
  property_count: 4
  slug: flexpa-bundle
- name: Consent
  property_count: 8
  slug: flexpa-consent
- name: Endpoint
  property_count: 9
  slug: flexpa-endpoint
- name: Introspection
  property_count: 8
  slug: flexpa-introspection
- name: JsonRpcRequest
  property_count: 4
  slug: flexpa-json-rpc-request
- name: TokenRequest
  property_count: 6
  slug: flexpa-token-request
- name: TokenResponse
  property_count: 5
  slug: flexpa-token-response
jsonld:
- class_count: 3
  name: Flexpa Context
  property_count: 14
  slug: flexpa-context
layout: provider
mcp_servers:
- description: 'Flexpa runs two first-party remote MCP servers on api.flexpa.com, both listed in the official MCP Registry. com.flexpa/registry (https://api.flexpa.com/mcp) is public with no authentication: a registr'
  name: Flexpa MCP Server
  slug: flexpa-mcp-yml
modified: '2026-12-03'
name: Flexpa
nav: Providers
network: true
overview: 'Flexpa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access Tokens API, Claims Data API, and 3 more. Tagged areas include Healthcare, FHIR, Patient Access, Claims Data, and Health Insurance.


  The Flexpa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flexpa''s developer surface includes authentication, documentation, engineering blog, changelog, sandbox, API reference, getting-started guide, and 52 more developer resources.'
plans:
- name: Flexpa Plans Pricing
  plan_count: 7
  slug: flexpa-plans-pricing
- name: Flexpa Price Estimates
  plan_count: 0
  slug: flexpa-price-estimates
random_paper: 0
rate_limits:
- limit_count: 6
  name: Flexpa Rate Limits
  slug: flexpa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Flexpa API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: flexpa-rules
scopes:
- name: Flexpa Scopes
  scope_count: 2
  slug: flexpa-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: exemplar
  composite: 75.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.78
      facet: regulatory
      mean: 12.1
      score: 50.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.48
  coverage:
    artifact_dirs: 49
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 66.2
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 75.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 50.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexpa/flexpa-2026-07-25T214752.png
security:
- kind: authentication
  name: Flexpa Authentication
  slug: flexpa-authentication
  summary_line: oauth2/http/apiKey · 3 schemes
- kind: domain-security
  name: Flexpa Domain Security
  slug: flexpa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flexpa Vulnerability Disclosure
  slug: flexpa-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Flexpa Trust Center
  slug: flexpa-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: flexpa-connect-patient
  slug: flexpa-connect-patient
  url: https://artifacts.apis.io/flexpa/skills/flexpa-connect-patient.md
- name: flexpa-extract-tabular
  slug: flexpa-extract-tabular
  url: https://artifacts.apis.io/flexpa/skills/flexpa-extract-tabular.md
- name: flexpa-find-payer-endpoint
  slug: flexpa-find-payer-endpoint
  url: https://artifacts.apis.io/flexpa/skills/flexpa-find-payer-endpoint.md
- name: flexpa-read-claims
  slug: flexpa-read-claims
  url: https://artifacts.apis.io/flexpa/skills/flexpa-read-claims.md
slug: flexpa
tags:
- Healthcare
- FHIR
- Patient Access
- Claims Data
- Health Insurance
website: https://www.flexpa.com
---
