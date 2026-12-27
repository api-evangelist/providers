---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 277
  human_in_the_loop: 1
  name: Google Dialogflow Agentic Access
  operation_count: 437
  slug: google-dialogflow-agentic-access
  summary_line: 437 operations · 277 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Natural Language Processing
  name: Dialogflow
  slug: dialogflow
- baseURL: https://dialogflow.googleapis.com
  baseurl_source: declared
  description: The projects API from Google Dialogflow — 1 operation(s) for projects.
  name: Google Dialogflow Projects API
  phrasing_intents:
  - id: dialogflow.projects.getAgent
    intent: Get a project's ES agent
    question: Which Dialogflow ES agent is attached to my Google Cloud project?
  - id: dialogflow.projects.deleteAgent
    intent: Delete a project's ES agent
    question: Can I delete the Dialogflow ES agent from my project?
  - id: dialogflow.projects.setAgent
    intent: Create or update a project's ES agent
    question: How do I create or change the Dialogflow ES agent for my project?
  phrasing_ops: 3
  slug: google-dialogflow-projects-api
artifact_total: 152
asyncapis:
- description: ''
  name: Google Dialogflow Webhooks
  slug: google-dialogflow-webhooks
collections:
- collection_type: open
  name: Dialogflow ES Projects API
  slug: open-google-dialogflow-projects-api
- collection_type: open
  name: Dialogflow ES API
  slug: open-google-dialogflow
common:
- group: design
  href: https://artifacts.apis.io/google-dialogflow/rules/google-dialogflow-rules.yml
  title: ''
  type: Spectral
  url: rules/google-dialogflow-rules.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/json-ld/google-dialogflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-dialogflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-dialogflow/vocabulary/google-dialogflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-dialogflow-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/hosts/google-dialogflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-dialogflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-dialogflow/integrations/google-dialogflow-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-dialogflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/capabilities/google-dialogflow-capability-edges.yml
  title: Google Dialogflow Business Capability Map
  type: CapabilityMap
  url: capabilities/google-dialogflow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/overlays/google-dialogflow-cx-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-dialogflow-cx-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/overlays/google-dialogflow-es-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-dialogflow-es-v2-overlay.yaml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/dialogflow
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.google.com/dialogflow/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/dialogflow/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/dialogflow/docs/reference/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/dialogflow/es/docs/quick/setup
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/authentication/google-dialogflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-dialogflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/scopes/google-dialogflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-dialogflow-scopes.yml
- group: agent
  href: https://artifacts.apis.io/google-dialogflow/agentic-access/google-dialogflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-dialogflow-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/google-dialogflow/packages/google-dialogflow-packages.yml
  title: ''
  type: Packages
  url: packages/google-dialogflow-packages.yml
- group: build
  href: https://artifacts.apis.io/google-dialogflow/packages/google-dialogflow-packages.yml
  title: ''
  type: SDKs
  url: packages/google-dialogflow-packages.yml
- group: build
  href: https://artifacts.apis.io/google-dialogflow/cli/google-dialogflow-cli.yml
  title: ''
  type: CLI
  url: cli/google-dialogflow-cli.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/components/google-dialogflow-components.yml
  title: ''
  type: Components
  url: components/google-dialogflow-components.yml
- group: start
  href: https://artifacts.apis.io/google-dialogflow/sandbox/google-dialogflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-dialogflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/conventions/google-dialogflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-dialogflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/data-model/google-dialogflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-dialogflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/errors/google-dialogflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-dialogflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-dialogflow/lifecycle/google-dialogflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-dialogflow-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  href: https://artifacts.apis.io/google-dialogflow/lifecycle/google-dialogflow-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-dialogflow-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-dialogflow/changelog/google-dialogflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-dialogflow-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://cloud.google.com/dialogflow/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-dialogflow/conformance/google-dialogflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-dialogflow-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/dialogflow/docs/compliance-security-controls
- group: design
  href: https://artifacts.apis.io/google-dialogflow/asyncapi/google-dialogflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-dialogflow-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/google-dialogflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/google-dialogflow/llms/google-dialogflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-dialogflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-dialogflow/well-known/google-dialogflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-dialogflow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/well-known/google-dialogflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-dialogflow-security.txt
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/security/google-dialogflow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-dialogflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/security/google-dialogflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-dialogflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-dialogflow/security/google-dialogflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-dialogflow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/google-dialogflow/plans/google-dialogflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-dialogflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-dialogflow/rate-limits/google-dialogflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-dialogflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-dialogflow/finops/google-dialogflow-finops.yml
  title: ''
  type: FinOps
  url: finops/google-dialogflow-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/dialogflow/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.cloud.google.com/freetrial
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/dialogflow/docs/support
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/ai-machine-learning
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://cloud.google.com/dialogflow/sla
- group: operate
  title: ''
  type: Quotas
  url: https://cloud.google.com/dialogflow/quotas
- group: commercial
  href: https://artifacts.apis.io/google-dialogflow/terms/google-dialogflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-dialogflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/compliance/google-dialogflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-dialogflow-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-dialogflow/eligibility/google-dialogflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-dialogflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-dialogflow/ai-preferences/google-dialogflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-dialogflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-dialogflow/data-license/google-dialogflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-dialogflow-data-license.yml
created: '2024-01-01'
description: Google Dialogflow is Google Cloud's conversational-agent platform, shipped as two editions on one API host. Dialogflow ES (Essentials, API v2) builds intent-, entity- and context-driven agents with knowledge connectors and the Agent Assist surface for human contact-centre agents. Dialogflow CX — now branded Conversational Agents, API v3 — builds flow-based state-machine agents and generative playbook agents backed by Gemini models, data stores, generators and tool calling, with test cases, experiments, versions and environments as first-class API resources. Both are called at dialogflow.googleapis.com with a Google OAuth 2.0 bearer token; there is no API key. Google publishes no OpenAPI for Dialogflow — the first-party machine-readable contracts are the Google Discovery Documents served by the API host itself (279 operations on v2, 158 on v3) and the protobuf IDL in googleapis/googleapis (42 gRPC services, 267 RPCs).
finops:
- has_sources: true
  method: derived
  name: Google Dialogflow Finops
  primary_unit: count (request)
  service_category: ''
  slug: google-dialogflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-dialogflow.png
json_schemas:
- name: GoogleCloudDialogflowCxV3Agent
  property_count: 24
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-agent
- name: GoogleCloudDialogflowCxV3AgentValidationResult
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-agent-validation-result
- name: GoogleCloudDialogflowCxV3BatchRunTestCasesRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-batch-run-test-cases-request
- name: GoogleCloudDialogflowCxV3CalculateCoverageResponse
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-calculate-coverage-response
- name: GoogleCloudDialogflowCxV3Changelog
  property_count: 8
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-changelog
- name: GoogleCloudDialogflowCxV3Deployment
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-deployment
- name: GoogleCloudDialogflowCxV3DetectIntentRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-detect-intent-request
- name: GoogleCloudDialogflowCxV3DetectIntentResponse
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-detect-intent-response
- name: GoogleCloudDialogflowCxV3EntityType
  property_count: 8
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-entity-type
- name: GoogleCloudDialogflowCxV3Environment
  property_count: 7
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-environment
- name: GoogleCloudDialogflowCxV3Example
  property_count: 11
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-example
- name: GoogleCloudDialogflowCxV3Experiment
  property_count: 15
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-experiment
- name: GoogleCloudDialogflowCxV3ExportAgentRequest
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-export-agent-request
- name: GoogleCloudDialogflowCxV3ExportFlowRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-export-flow-request
- name: GoogleCloudDialogflowCxV3ExportIntentsRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-export-intents-request
- name: GoogleCloudDialogflowCxV3ExportPlaybookRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-export-playbook-request
- name: GoogleCloudDialogflowCxV3ExportTestCasesRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-export-test-cases-request
- name: GoogleCloudDialogflowCxV3Flow
  property_count: 13
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-flow
- name: GoogleCloudDialogflowCxV3FlowValidationResult
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-flow-validation-result
- name: GoogleCloudDialogflowCxV3FulfillIntentRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-fulfill-intent-request
- name: GoogleCloudDialogflowCxV3GenerativeSettings
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-generative-settings
- name: GoogleCloudDialogflowCxV3Generator
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-generator
- name: GoogleCloudDialogflowCxV3ImportEntityTypesRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-import-entity-types-request
- name: GoogleCloudDialogflowCxV3ImportFlowRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-import-flow-request
- name: GoogleCloudDialogflowCxV3ImportIntentsRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-import-intents-request
- name: GoogleCloudDialogflowCxV3ImportPlaybookRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-import-playbook-request
- name: GoogleCloudDialogflowCxV3Intent
  property_count: 9
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-intent
- name: GoogleCloudDialogflowCxV3ListChangelogsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-changelogs-response
- name: GoogleCloudDialogflowCxV3ListContinuousTestResultsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-continuous-test-results-response
- name: GoogleCloudDialogflowCxV3ListDeploymentsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-deployments-response
- name: GoogleCloudDialogflowCxV3ListEnvironmentsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-environments-response
- name: GoogleCloudDialogflowCxV3ListExamplesResponse
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-examples-response
- name: GoogleCloudDialogflowCxV3ListExperimentsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-experiments-response
- name: GoogleCloudDialogflowCxV3ListFlowsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-flows-response
- name: GoogleCloudDialogflowCxV3ListGeneratorsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-generators-response
- name: GoogleCloudDialogflowCxV3ListPagesResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-pages-response
- name: GoogleCloudDialogflowCxV3ListPlaybookVersionsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-playbook-versions-response
- name: GoogleCloudDialogflowCxV3ListPlaybooksResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-playbooks-response
- name: GoogleCloudDialogflowCxV3ListSecuritySettingsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-security-settings-response
- name: GoogleCloudDialogflowCxV3ListTestCaseResultsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-test-case-results-response
- name: GoogleCloudDialogflowCxV3ListTestCasesResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-test-cases-response
- name: GoogleCloudDialogflowCxV3ListToolsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-tools-response
- name: GoogleCloudDialogflowCxV3ListTransitionRouteGroupsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-list-transition-route-groups-response
- name: GoogleCloudDialogflowCxV3LookupEnvironmentHistoryResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-lookup-environment-history-response
- name: GoogleCloudDialogflowCxV3MatchIntentResponse
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-match-intent-response
- name: GoogleCloudDialogflowCxV3Page
  property_count: 10
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-page
- name: GoogleCloudDialogflowCxV3Playbook
  property_count: 17
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-playbook
- name: GoogleCloudDialogflowCxV3PlaybookVersion
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-playbook-version
- name: GoogleCloudDialogflowCxV3RestoreAgentRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-restore-agent-request
- name: GoogleCloudDialogflowCxV3SecuritySettings
  property_count: 11
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-security-settings
- name: GoogleCloudDialogflowCxV3SessionEntityType
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-session-entity-type
- name: GoogleCloudDialogflowCxV3TestCaseResult
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-test-case-result
- name: GoogleCloudDialogflowCxV3TestCase
  property_count: 8
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-test-case
- name: GoogleCloudDialogflowCxV3Tool
  property_count: 7
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-tool
- name: GoogleCloudDialogflowCxV3ToolVersion
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-tool-version
- name: GoogleCloudDialogflowCxV3TransitionRouteGroup
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-transition-route-group
- name: GoogleCloudDialogflowCxV3Version
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-version
- name: GoogleCloudDialogflowCxV3Webhook
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-cx-v3-webhook
- name: GoogleCloudDialogflowV2Agent
  property_count: 12
  slug: google-dialogflow-google-cloud-dialogflow-v2-agent
- name: GoogleCloudDialogflowV2AnalyzeContentRequest
  property_count: 9
  slug: google-dialogflow-google-cloud-dialogflow-v2-analyze-content-request
- name: GoogleCloudDialogflowV2AnalyzeContentResponse
  property_count: 7
  slug: google-dialogflow-google-cloud-dialogflow-v2-analyze-content-response
- name: GoogleCloudDialogflowV2AnswerRecord
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-answer-record
- name: GoogleCloudDialogflowV2BatchCreateEntitiesRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-batch-create-entities-request
- name: GoogleCloudDialogflowV2BatchDeleteEntitiesRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-batch-delete-entities-request
- name: GoogleCloudDialogflowV2BatchUpdateEntitiesRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-batch-update-entities-request
- name: GoogleCloudDialogflowV2BatchUpdateIntentsRequest
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-v2-batch-update-intents-request
- name: GoogleCloudDialogflowV2ClearSuggestionFeatureConfigRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-clear-suggestion-feature-config-request
- name: GoogleCloudDialogflowV2CompleteConversationRequest
  property_count: 0
  slug: google-dialogflow-google-cloud-dialogflow-v2-complete-conversation-request
- name: GoogleCloudDialogflowV2Context
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-context
- name: GoogleCloudDialogflowV2ConversationDataset
  property_count: 9
  slug: google-dialogflow-google-cloud-dialogflow-v2-conversation-dataset
- name: GoogleCloudDialogflowV2ConversationModelEvaluation
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-v2-conversation-model-evaluation
- name: GoogleCloudDialogflowV2ConversationModel
  property_count: 10
  slug: google-dialogflow-google-cloud-dialogflow-v2-conversation-model
- name: GoogleCloudDialogflowV2ConversationProfile
  property_count: 17
  slug: google-dialogflow-google-cloud-dialogflow-v2-conversation-profile
- name: GoogleCloudDialogflowV2Conversation
  property_count: 11
  slug: google-dialogflow-google-cloud-dialogflow-v2-conversation
- name: GoogleCloudDialogflowV2CreateConversationModelEvaluationRequest
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-create-conversation-model-evaluation-request
- name: GoogleCloudDialogflowV2DeployConversationModelRequest
  property_count: 0
  slug: google-dialogflow-google-cloud-dialogflow-v2-deploy-conversation-model-request
- name: GoogleCloudDialogflowV2DetectIntentRequest
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-v2-detect-intent-request
- name: GoogleCloudDialogflowV2DetectIntentResponse
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-v2-detect-intent-response
- name: GoogleCloudDialogflowV2Document
  property_count: 10
  slug: google-dialogflow-google-cloud-dialogflow-v2-document
- name: GoogleCloudDialogflowV2EncryptionSpec
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-encryption-spec
- name: GoogleCloudDialogflowV2EntityType
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-v2-entity-type
- name: GoogleCloudDialogflowV2EnvironmentHistory
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-environment-history
- name: GoogleCloudDialogflowV2Environment
  property_count: 7
  slug: google-dialogflow-google-cloud-dialogflow-v2-environment
- name: GoogleCloudDialogflowV2ExportDocumentRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-export-document-request
- name: GoogleCloudDialogflowV2Fulfillment
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-v2-fulfillment
- name: GoogleCloudDialogflowV2GenerateStatelessSuggestionRequest
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-v2-generate-stateless-suggestion-request
- name: GoogleCloudDialogflowV2GenerateStatelessSuggestionResponse
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-generate-stateless-suggestion-response
- name: GoogleCloudDialogflowV2GenerateStatelessSummaryRequest
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-v2-generate-stateless-summary-request
- name: GoogleCloudDialogflowV2GenerateSuggestionsRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-generate-suggestions-request
- name: GoogleCloudDialogflowV2GeneratorEvaluation
  property_count: 10
  slug: google-dialogflow-google-cloud-dialogflow-v2-generator-evaluation
- name: GoogleCloudDialogflowV2Generator
  property_count: 15
  slug: google-dialogflow-google-cloud-dialogflow-v2-generator
- name: GoogleCloudDialogflowV2ImportAgentRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-import-agent-request
- name: GoogleCloudDialogflowV2ImportConversationDataRequest
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-import-conversation-data-request
- name: GoogleCloudDialogflowV2ImportDocumentsRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-import-documents-request
- name: GoogleCloudDialogflowV2IngestContextReferencesRequest
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-ingest-context-references-request
- name: GoogleCloudDialogflowV2IngestContextReferencesResponse
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-ingest-context-references-response
- name: GoogleCloudDialogflowV2InitializeEncryptionSpecRequest
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-initialize-encryption-spec-request
- name: GoogleCloudDialogflowV2Intent
  property_count: 20
  slug: google-dialogflow-google-cloud-dialogflow-v2-intent
- name: GoogleCloudDialogflowV2KnowledgeBase
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-knowledge-base
- name: GoogleCloudDialogflowV2ListAnswerRecordsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-answer-records-response
- name: GoogleCloudDialogflowV2ListContextsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-contexts-response
- name: GoogleCloudDialogflowV2ListConversationDatasetsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-conversation-datasets-response
- name: GoogleCloudDialogflowV2ListConversationModelEvaluationsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-conversation-model-evaluations-response
- name: GoogleCloudDialogflowV2ListConversationModelsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-conversation-models-response
- name: GoogleCloudDialogflowV2ListConversationProfilesResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-conversation-profiles-response
- name: GoogleCloudDialogflowV2ListConversationsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-conversations-response
- name: GoogleCloudDialogflowV2ListDocumentsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-documents-response
- name: GoogleCloudDialogflowV2ListGeneratorEvaluationsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-generator-evaluations-response
- name: GoogleCloudDialogflowV2ListGeneratorsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-generators-response
- name: GoogleCloudDialogflowV2ListKnowledgeBasesResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-knowledge-bases-response
- name: GoogleCloudDialogflowV2ListMessagesResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-messages-response
- name: GoogleCloudDialogflowV2ListParticipantsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-participants-response
- name: GoogleCloudDialogflowV2ListSipTrunksResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-sip-trunks-response
- name: GoogleCloudDialogflowV2ListToolsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-list-tools-response
- name: GoogleCloudDialogflowV2Participant
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-v2-participant
- name: GoogleCloudDialogflowV2ReloadDocumentRequest
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-reload-document-request
- name: GoogleCloudDialogflowV2RestoreAgentRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-restore-agent-request
- name: GoogleCloudDialogflowV2SearchAgentsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-search-agents-response
- name: GoogleCloudDialogflowV2SearchKnowledgeRequest
  property_count: 10
  slug: google-dialogflow-google-cloud-dialogflow-v2-search-knowledge-request
- name: GoogleCloudDialogflowV2SearchKnowledgeResponse
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-search-knowledge-response
- name: GoogleCloudDialogflowV2SessionEntityType
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-session-entity-type
- name: GoogleCloudDialogflowV2SetSuggestionFeatureConfigRequest
  property_count: 2
  slug: google-dialogflow-google-cloud-dialogflow-v2-set-suggestion-feature-config-request
- name: GoogleCloudDialogflowV2SipTrunk
  property_count: 6
  slug: google-dialogflow-google-cloud-dialogflow-v2-sip-trunk
- name: GoogleCloudDialogflowV2SuggestKnowledgeAssistResponse
  property_count: 4
  slug: google-dialogflow-google-cloud-dialogflow-v2-suggest-knowledge-assist-response
- name: GoogleCloudDialogflowV2SuggestSmartRepliesResponse
  property_count: 3
  slug: google-dialogflow-google-cloud-dialogflow-v2-suggest-smart-replies-response
- name: GoogleCloudDialogflowV2Tool
  property_count: 13
  slug: google-dialogflow-google-cloud-dialogflow-v2-tool
- name: GoogleCloudDialogflowV2UndeployConversationModelRequest
  property_count: 0
  slug: google-dialogflow-google-cloud-dialogflow-v2-undeploy-conversation-model-request
- name: GoogleCloudDialogflowV2ValidationResult
  property_count: 1
  slug: google-dialogflow-google-cloud-dialogflow-v2-validation-result
- name: GoogleCloudDialogflowV2Version
  property_count: 5
  slug: google-dialogflow-google-cloud-dialogflow-v2-version
- name: GoogleCloudLocationListLocationsResponse
  property_count: 2
  slug: google-dialogflow-google-cloud-location-list-locations-response
- name: GoogleCloudLocationLocation
  property_count: 5
  slug: google-dialogflow-google-cloud-location-location
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-dialogflow-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-dialogflow-google-longrunning-operation
- name: GoogleProtobufEmpty
  property_count: 0
  slug: google-dialogflow-google-protobuf-empty
jsonld:
- class_count: 120
  name: Google Dialogflow Context
  property_count: 296
  slug: google-dialogflow-context
layout: provider
modified: '2026-09-12'
name: Google Dialogflow
nav: Providers
network: true
overview: 'Google Dialogflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Projects API, and 1 more. Tagged areas include Agents, Artificial Intelligence, Chatbots, Conversational AI, and Google Cloud.


  The Google Dialogflow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Google Dialogflow''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, sandbox, changelog, and 50 more developer resources.'
plans:
- name: Google Dialogflow Plans Pricing
  plan_count: 5
  slug: google-dialogflow-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 25
  name: Google Dialogflow Rate Limits
  slug: google-dialogflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Google Dialogflow API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: google-dialogflow-rules
scopes:
- name: Google Dialogflow Scopes
  scope_count: 2
  slug: google-dialogflow-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 17.9
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.75
  coverage:
    artifact_dirs: 52
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 74.0
    developer_ergonomics: 73.8
    discoverability: 76.8
    operational_transparency: 90.5
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-dialogflow/google-dialogflow-2026-06-20T182157.png
security:
- kind: authentication
  name: Google Dialogflow Authentication
  slug: google-dialogflow-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Google Dialogflow Domain Security
  slug: google-dialogflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Dialogflow Vulnerability Disclosure
  slug: google-dialogflow-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: google-dialogflow-detect-intent
  slug: google-dialogflow-detect-intent
  url: https://artifacts.apis.io/google-dialogflow/skills/google-dialogflow-detect-intent.md
- name: google-dialogflow-manage-intents
  slug: google-dialogflow-manage-intents
  url: https://artifacts.apis.io/google-dialogflow/skills/google-dialogflow-manage-intents.md
- name: google-dialogflow-webhook-fulfillment
  slug: google-dialogflow-webhook-fulfillment
  url: https://artifacts.apis.io/google-dialogflow/skills/google-dialogflow-webhook-fulfillment.md
slug: google-dialogflow
tags:
- Agents
- Artificial Intelligence
- Chatbots
- Conversational AI
- Google Cloud
- Machine Learning
- Natural Language Processing
- Speech Recognition
- Virtual Agents
- Voice Assistant
website: https://cloud.google.com/dialogflow
---
