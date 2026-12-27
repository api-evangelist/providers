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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Medplum Agentic Access
  operation_count: 11
  slug: medplum-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: FHIR-aware GraphQL endpoint at https://api.medplum.com/fhir/R4/$graphql. Supports typed nested queries, reverse-reference traversal (_reference), FHIRPath-style array filtering, and access-policy enfo
  name: Medplum GraphQL API
  slug: medplum-graphql-api
- description: 'Bots are TypeScript serverless functions (AWS Lambda-style) executed in response to FHIR Subscriptions, HTTP triggers, or scheduled cron. Bots are the backbone of Medplum integrations — HL7v2 to FHIR '
  name: Medplum Bots
  slug: medplum-bots
- description: 'FHIR Subscription resources that match a search criteria and dispatch real-time notifications via REST hooks (webhooks) or Websockets when matching resources are created or updated. Subscriptions are '
  name: Medplum Subscriptions
  slug: medplum-subscriptions
- baseURL: https://api.medplum.com/fhir/R4
  baseurl_source: declared
  description: 'Medplum''s FHIR R4 REST API, as described by its own OpenAPI (https://api.medplum.com/openapi.json): batch/transaction, search, create (incl. conditional create via If-None-Exist), conditional update ('
  name: Medplum Fhir API
  phrasing_intents:
  - id: search
    intent: Search FHIR resources of a given type
    question: How do I list all the Patient resources stored in my Medplum project?
  - id: createResource
    intent: Create a new FHIR resource
    question: How do I add a brand-new Patient record to the FHIR server?
  - id: readResource
    intent: Fetch one FHIR resource by its id
    question: How do I fetch a single Patient by its FHIR id?
  - id: updateResource
    intent: Replace an existing FHIR resource
    question: How do I overwrite an existing FHIR resource with a complete new copy?
  - id: deleteResource
    intent: Delete a FHIR resource
    question: How do I remove a FHIR resource from my Medplum project?
  - id: patchResource
    intent: Partially update a FHIR resource
    question: How do I change just one field on a FHIR resource without resending the whole thing?
  - id: readResourceHistory
    intent: List the version history of a FHIR resource
    question: How can I see every change ever made to a Patient record?
  - id: readVersion
    intent: Fetch a specific past version of a FHIR resource
    question: How do I retrieve an older version of a FHIR resource by its version id?
  phrasing_ops: 8
  slug: medplum-fhir-api
arazzos:
- description: Read a resource, update it, then inspect its version history and prior version.
  name: Medplum Amend Resource With History
  slug: medplum-amend-resource-with-history-workflow
- description: Locate a patient by name, read the Patient resource, then pull that patient's Observations.
  name: Medplum Clinical Data Query
  slug: medplum-clinical-data-query-workflow
- description: Create an Observation result, then assemble a DiagnosticReport that references it.
  name: Medplum Create Diagnostic Report
  slug: medplum-create-diagnostic-report-workflow
- description: Create a Bot resource, then create a Subscription that invokes the Bot on resource changes.
  name: Medplum Deploy Bot
  slug: medplum-deploy-and-run-bot-workflow
- description: Create a FHIR R4 resource, read it back by id, update it, then search the resource type for it.
  name: Medplum FHIR Resource CRUD
  slug: medplum-fhir-resource-crud-workflow
- description: Find a preliminary Observation, patch its status to final, and read it back to confirm.
  name: Medplum Finalize Observation
  slug: medplum-finalize-observation-workflow
- description: Search a resource type, and if a match is found read it for audit then delete it.
  name: Medplum Find And Delete Resource
  slug: medplum-find-and-delete-resource-workflow
- description: Create a Patient, then record a vital-sign Observation that references that patient.
  name: Medplum Register Patient With Observation
  slug: medplum-register-patient-with-observation-workflow
- description: Create a FHIR resource, update it to mint a new version, read its history, then read a specific version.
  name: Medplum FHIR Resource Versioning
  slug: medplum-resource-versioning-workflow
- description: Create a Practitioner, create an Encounter linking the patient and practitioner, then read it back.
  name: Medplum Schedule Encounter
  slug: medplum-schedule-encounter-workflow
- description: Update a Patient matched by identifier, or create it, in one FHIR conditional update.
  name: Medplum Upsert Patient
  slug: medplum-upsert-patient-workflow
artifact_total: 81
asyncapis:
- description: ''
  name: Medplum Webhooks
  slug: medplum-webhooks
collections:
- collection_type: postman
  name: Medplum - OpenAPI 3.0
  slug: postman-medplum-openapi-original
- collection_type: open
  name: Medplum - OpenAPI 3.0 Fhir API
  slug: open-medplum-fhir-api
common:
- group: build
  href: https://artifacts.apis.io/medplum/integrations/medplum-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/medplum-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/medplum/rules/medplum-rules.yml
  title: ''
  type: Spectral
  url: rules/medplum-rules.yml
- group: design
  href: https://artifacts.apis.io/medplum/rules/medplum-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/medplum-jsonschema-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/medplum/hosts/medplum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medplum-hosts.yml
- group: other
  href: https://artifacts.apis.io/medplum/vendors/medplum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medplum-vendors.yml
- group: other
  href: https://artifacts.apis.io/medplum/capabilities/medplum-capability-edges.yml
  title: Medplum Business Capability Map
  type: CapabilityMap
  url: capabilities/medplum-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/medplum/medplum/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/medplum/medplum/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/medplum/medplum/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/medplum/mcp/medplum-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medplum-mcp.yml
- group: agent
  href: https://artifacts.apis.io/medplum/agentic-access/medplum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medplum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/medplum/security/medplum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medplum-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/medplum/security/medplum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medplum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medplum/security/medplum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medplum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medplum/authentication/medplum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medplum-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/medplum/overview
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-amend-resource-with-history-workflow.yml
  title: Medplum Amend Resource With History
  type: Arazzo
  url: arazzo/medplum-amend-resource-with-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-create-diagnostic-report-workflow.yml
  title: Medplum Create Diagnostic Report
  type: Arazzo
  url: arazzo/medplum-create-diagnostic-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-deploy-and-run-bot-workflow.yml
  title: Medplum Deploy Bot
  type: Arazzo
  url: arazzo/medplum-deploy-and-run-bot-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-finalize-observation-workflow.yml
  title: Medplum Finalize Observation
  type: Arazzo
  url: arazzo/medplum-finalize-observation-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-find-and-delete-resource-workflow.yml
  title: Medplum Find And Delete Resource
  type: Arazzo
  url: arazzo/medplum-find-and-delete-resource-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-register-patient-with-observation-workflow.yml
  title: Medplum Register Patient With Observation
  type: Arazzo
  url: arazzo/medplum-register-patient-with-observation-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-schedule-encounter-workflow.yml
  title: Medplum Schedule Encounter
  type: Arazzo
  url: arazzo/medplum-schedule-encounter-workflow.yml
- group: design
  href: https://artifacts.apis.io/medplum/arazzo/medplum-upsert-patient-workflow.yml
  title: Medplum Upsert Patient
  type: Arazzo
  url: arazzo/medplum-upsert-patient-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.medplum.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.medplum.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.medplum.com/docs/tutorials
- group: docs
  title: ''
  type: APIReference
  url: https://www.medplum.com/docs/api
- group: auth
  title: ''
  type: Authentication
  url: https://www.medplum.com/docs/auth
- group: build
  title: ''
  type: SDKs
  url: https://www.medplum.com/docs/sdk/core
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@medplum/core
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@medplum/react
- group: build
  title: ''
  type: CLI
  url: https://www.medplum.com/docs/cli
- group: start
  title: ''
  type: Console
  url: https://app.medplum.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.medplum.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medplum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medplum.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.medplum.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medplum
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/medplum/medplum
- group: operate
  title: ''
  type: Support
  url: mailto:support@medplum.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/medplum
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  href: https://artifacts.apis.io/medplum/rules/medplum-rules.yml
  title: ''
  type: SpectralRules
  url: rules/medplum-rules.yml
- group: design
  href: https://artifacts.apis.io/medplum/vocabulary/medplum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medplum-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/medplum/json-ld/medplum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medplum-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/medplum/plans/medplum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medplum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/medplum/rate-limits/medplum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medplum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medplum/finops/medplum-finops.yml
  title: ''
  type: FinOps
  url: finops/medplum-finops.yml
- group: build
  href: https://artifacts.apis.io/medplum/packages/medplum-packages.yml
  title: ''
  type: Packages
  url: packages/medplum-packages.yml
- group: agent
  href: https://artifacts.apis.io/medplum/well-known/medplum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medplum-well-known.yml
- group: build
  href: https://artifacts.apis.io/medplum/mcp/medplum-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/medplum-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medplum/llms/medplum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medplum-llms.txt
- group: other
  href: https://artifacts.apis.io/medplum/well-known/medplum-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/medplum-api-catalog.json
- group: other
  href: https://artifacts.apis.io/medplum/fhir/medplum-fhir-r4-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/medplum-fhir-r4-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/medplum/fhir/medplum-smart-configuration.json
  title: ''
  type: SMARTConfiguration
  url: fhir/medplum-smart-configuration.json
- group: other
  href: https://artifacts.apis.io/medplum/overlays/medplum-fhir-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medplum-fhir-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/medplum/conformance/medplum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medplum-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.medplum.com/docs/compliance
- group: design
  href: https://artifacts.apis.io/medplum/errors/medplum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medplum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medplum/lifecycle/medplum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medplum-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medplum.com
- group: operate
  title: ''
  type: Deprecation
  url: https://www.medplum.com/docs/compliance/alpha-beta
- group: auth
  href: https://artifacts.apis.io/medplum/scopes/medplum-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medplum-scopes.yml
- group: design
  href: https://artifacts.apis.io/medplum/conventions/medplum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medplum-conventions.yml
- group: design
  href: https://artifacts.apis.io/medplum/conventions/medplum-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/medplum-conventions.yml
- group: operate
  href: https://artifacts.apis.io/medplum/changelog/medplum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/medplum-changelog.yml
- group: build
  href: https://artifacts.apis.io/medplum/cli/medplum-cli.yml
  title: ''
  type: CLI
  url: cli/medplum-cli.yml
- group: design
  href: https://artifacts.apis.io/medplum/components/medplum-components.yml
  title: ''
  type: Components
  url: components/medplum-components.yml
- group: design
  href: https://artifacts.apis.io/medplum/data-model/medplum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medplum-data-model.yml
- group: agent
  href: https://artifacts.apis.io/medplum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medplum/asyncapi/medplum-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/medplum-webhooks.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/orgs/medplum/projects/1
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
- group: commercial
  href: https://artifacts.apis.io/medplum/terms/medplum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medplum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medplum/privacy/medplum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medplum-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/medplum/deprecation/medplum-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/medplum-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/medplum/compliance/medplum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/medplum-compliance.yml
- group: other
  href: https://artifacts.apis.io/medplum/eligibility/medplum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medplum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medplum/ai-preferences/medplum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medplum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medplum/data-license/medplum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medplum-data-license.yml
created: '2026-05-25'
description: Medplum is an Apache 2.0 open-source, FHIR-native developer platform for shipping clinical software. It bundles a FHIR R4 datastore, REST and GraphQL APIs, a TypeScript SDK, React component library, OAuth 2.0 / SMART on FHIR authentication, declarative Access Policies, Subscriptions, and TypeScript-based serverless Bots — sold as a hosted service at api.medplum.com and as a self-hostable monorepo on GitHub. Medplum is HIPAA, SOC 2 Type II, and ONC-certified.
examples:
- key_count: 6
  name: Medplum Bot Hl7 To Fhir Example
  slug: medplum-bot-hl7-to-fhir-example
- key_count: 4
  name: Medplum Graphql Patient Query Example
  slug: medplum-graphql-patient-query-example
- key_count: 7
  name: Medplum Observation Bloodpressure Example
  slug: medplum-observation-bloodpressure-example
- key_count: 7
  name: Medplum Patient Create Example
  slug: medplum-patient-create-example
- key_count: 6
  name: Medplum Subscription Webhook Example
  slug: medplum-subscription-webhook-example
features:
- description: PostgreSQL-backed datastore that natively models FHIR R4 resources, including search, history, and versioning.
  name: FHIR-Native Datastore
- description: Dual API surface — FHIR REST and FHIR-aware GraphQL — sharing the same authorization, schema, and access policies.
  name: REST + GraphQL APIs
- description: AWS Lambda-style TypeScript functions executed by Subscriptions, HTTP, or cron triggers; the integration backbone of Medplum.
  name: Bots (Serverless TypeScript Functions)
- description: FHIR Subscription resources dispatch real-time notifications when matching resources change.
  name: Subscriptions (Webhooks + Websockets)
- description: Declarative resource- and field-level authorization rules attached to ProjectMembership.
  name: Access Policies
- description: Standards-based authentication and authorization, supporting SMART App Launch 2.0.0 and Bulk Data 2.0.0.
  name: SMART on FHIR + OAuth 2.0
- description: '@medplum/core, @medplum/react, and @medplum/react-hooks provide typed client and reusable UI primitives.'
  name: TypeScript SDK and React Components
- description: Bridges local clinical systems (HL7v2, DICOM, MLLP) to Medplum cloud.
  name: On-Premise Agent
- description: First-class CDK constructs for self-hosting Medplum on AWS.
  name: AWS CDK Deployment
finops:
- has_sources: true
  method: derived
  name: Medplum Finops
  primary_unit: subscription
  service_category: ''
  slug: medplum-finops
  template: false
graphqls:
- description: FHIR-aware GraphQL endpoint at https://api.medplum.com/fhir/R4/$graphql. Supports typed nested queries, reverse-reference traversal (_reference), FHIRPath-style array filtering, and access-policy enfo
  name: Medplum GraphQL API
  slug: medplum-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medplum.png
integrations:
- description: First-class deployment on AWS via CDK, with Bots running on Lambda and storage on RDS PostgreSQL.
  name: AWS
- description: Bidirectional HL7v2 messaging via the Medplum on-premise Agent.
  name: HL7v2
- description: Real-time clinical-context synchronization protocol support.
  name: FHIRcast
- description: Billing and payment integration examples for revenue cycle.
  name: Stripe
- description: SMS, voice, and messaging integration patterns via Bots.
  name: Twilio
- description: Patient consent and document-signing integration examples.
  name: DocuSeal / DocuSign
- description: Transactional email integration patterns via Bots.
  name: SendGrid / Mailgun
- description: Cross-platform FHIR data exchange examples.
  name: AWS HealthLake
json_schemas:
- name: Bot
  property_count: 28
  slug: medplum-bot
- name: Condition
  property_count: 34
  slug: medplum-condition
- name: Encounter
  property_count: 32
  slug: medplum-encounter
- name: MedicationRequest
  property_count: 43
  slug: medplum-medicationrequest
- name: Observation
  property_count: 46
  slug: medplum-observation
- name: Organization
  property_count: 19
  slug: medplum-organization
- name: Patient
  property_count: 27
  slug: medplum-patient
- name: Practitioner
  property_count: 19
  slug: medplum-practitioner
- name: Subscription
  property_count: 16
  slug: medplum-subscription
json_structures:
- name: Medplum Patient Structure
  property_count: 8
  slug: medplum-patient-structure
jsonld:
- class_count: 18
  name: Medplum Context
  property_count: 2
  slug: medplum-context
layout: provider
mcp_servers:
- description: Official hosted Medplum MCP server. Exposes the Medplum FHIR API to AI clients through a single general-purpose FHIR request tool plus two client-compatibility shims, authenticated with OAuth 2.0 agai
  name: Medplum MCP Server
  slug: medplum-mcp-server
modified: '2026-10-11'
name: Medplum
nav: Providers
network: true
overview: 'Medplum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Fhir API, and 3 more. Tagged areas include Healthcare, FHIR, Open Source, Developer Platform, and HIPAA.


  The Medplum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Medplum''s developer surface includes authentication, documentation, getting-started guide, API reference, CLI, developer console, pricing, and 73 more developer resources.'
plans:
- name: Medplum Plans Pricing
  plan_count: 4
  slug: medplum-plans-pricing
- name: Medplum Price Estimates
  plan_count: 0
  slug: medplum-price-estimates
random_paper: 36
rate_limits:
- limit_count: 4
  name: Medplum Rate Limits
  slug: medplum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Medplum — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: medplum-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Medplum API Rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: medplum-rules
scopes:
- name: Medplum Scopes
  scope_count: 12
  slug: medplum-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 12.1
      score: 55.1
      weight: 0.15
    - against: base
      contribution: -0.75
      facet: open_source
      score: 60.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.6
  coverage:
    artifact_dirs: 55
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 79.3
    developer_ergonomics: 63.4
    discoverability: 66.7
    operational_transparency: 73.8
  open_source:
    applies: true
    score: 60.0
  previous_composite: 73.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 55.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/medplum/medplum-2026-06-20T185123.png
security:
- kind: authentication
  name: Medplum Authentication
  slug: medplum-authentication
  summary_line: http/openIdConnect/oauth2 (SMART App Launch 2.0.0, not declared in OpenAPI securitySchemes) · 4 schemes
- kind: domain-security
  name: Medplum Domain Security
  slug: medplum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Medplum Vulnerability Disclosure
  slug: medplum-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Medplum Trust Center
  slug: medplum-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: medplum-amend-resource-with-history
  slug: medplum-amend-resource-with-history
  url: https://artifacts.apis.io/medplum/skills/medplum-amend-resource-with-history.md
- name: medplum-register-patient-with-observation
  slug: medplum-register-patient-with-observation
  url: https://artifacts.apis.io/medplum/skills/medplum-register-patient-with-observation.md
- name: medplum-upsert-patient
  slug: medplum-upsert-patient
  url: https://artifacts.apis.io/medplum/skills/medplum-upsert-patient.md
slug: medplum
solutions:
- description: Build production EHR systems on top of Medplum.
  name: Custom EHR
- description: Reference patient-facing portal application.
  name: Patient Portal
- description: Reference provider-facing clinical application.
  name: Provider Portal
- description: Solution pattern for LLM-driven clinical documentation pipelines.
  name: AI-Powered Clinical Scribe
- description: Solution pattern for cohort identification and outcome tracking.
  name: Population Health Platform
- description: Solution pattern for automating claims, coverage, and billing workflows.
  name: Revenue Cycle Management
tags:
- Healthcare
- FHIR
- Open Source
- Developer Platform
- HIPAA
- SMART on FHIR
- Clinical
- Interoperability
use_cases:
- description: Build custom electronic health records on top of FHIR-native storage and React UI components.
  name: Custom EHR Development
- description: Ship patient-facing portals using SMART on FHIR auth and the Medplum React component library.
  name: Patient Engagement Portals
- description: Capture clinical notes, run them through LLM pipelines via Bots, and persist structured FHIR resources.
  name: AI Scribe and Clinical Documentation
- description: Receive legacy HL7v2 ADT, ORU, and SIU messages via the on-premise Agent and convert them to FHIR with Bots.
  name: HL7v2 to FHIR Integration
- description: Use Bulk Data 2.0 exports and GraphQL aggregations for cohort and population-level analysis.
  name: Population Health and Analytics
- description: Model longitudinal care plans, tasks, and questionnaires with FHIR-native resources.
  name: Care Management Workflows
- description: Automate claim, coverage, and explanation-of-benefit workflows with Bots and Subscriptions.
  name: Revenue Cycle Automation
website: https://www.medplum.com
---
