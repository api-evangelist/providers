---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: Hopae Agentic Access
  operation_count: 42
  slug: hopae-inc-agentic-access
  summary_line: 42 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Workspace API key management (Console)
  name: Hopae, Inc. Console - API Keys API
  phrasing_intents:
  - id: ConsoleController_createApiKey
    intent: Create a workspace API key
    question: How do I get a new API key for my workspace?
  - id: ConsoleController_listApiKeys
    intent: List workspace API keys
    question: Which API keys exist in my workspace?
  - id: ConsoleController_revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from being used?
  - id: ConsoleController_deleteApiKey
    intent: Delete an API key
    question: How do I permanently remove an API key?
  phrasing_ops: 4
  slug: hopae-inc-console-api-keys-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: eID provider discovery
  name: Hopae, Inc. Providers API
  phrasing_intents:
  - id: getProviders
    intent: List eID providers
    question: Which electronic identity providers are available for verification?
  - id: ProvidersController_getProviderConfiguration
    intent: Get a provider's configuration
    question: What user data fields does a specific eID provider require?
  phrasing_ops: 2
  slug: hopae-inc-providers-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: OAuth 2.0 token exchange
  name: Hopae, Inc. Token API
  phrasing_intents:
  - id: exchangeCodeForToken
    intent: Exchange an authorization code for an ID token
    question: How do I turn an authorization code from a verification into an ID token?
  phrasing_ops: 1
  slug: hopae-inc-token-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Identity verification sessions
  name: Hopae, Inc. Verifications API
  phrasing_intents:
  - id: createVerification
    intent: Start an identity verification with an eID provider
    question: How do I start a new identity verification with a government eID provider?
  - id: getVerification
    intent: Check the status of a verification
    question: Has the user finished their identity verification yet?
  - id: deleteVerification
    intent: Cancel an ongoing verification
    question: Can I cancel a verification a user is still working on?
  - id: VerificationController_getVerificationEvidence
    intent: Get verification evidence
    question: How do I fetch the evidence collected during a verification?
  - id: VerificationController_getVerificationUserinfo
    intent: Get the user info from a verification
    question: What user claims did the verification return?
  - id: VerificationController_createDcRequest
    intent: Create a verifier request for a digital credentials flow
    question: How do I create the verifier request for a digital credentials QR code flow?
  phrasing_ops: 6
  slug: hopae-inc-verifications-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Provider activation per app
  name: Hopae, Inc. Workspace API - Activation API
  phrasing_intents:
  - id: WorkspaceActivationController_getActivationSteps
    intent: Get the activation steps for a provider
    question: What steps does my workspace need to activate a specific eID provider?
  - id: WorkspaceActivationController_enableProvider
    intent: Enable or disable a provider
    question: How do I turn on a provider in my workspace?
  - id: WorkspaceActivationController_submitActivationForm
    intent: Submit the activation form for a provider
    question: How do I submit the activation form for a provider?
  - id: WorkspaceActivationController_uploadDocuments
    intent: Upload documents for provider activation
    question: How do I upload the documents needed to activate a provider?
  - id: WorkspaceActivationController_deleteDocument
    intent: Delete an uploaded activation document
    question: How do I remove an activation document I uploaded by mistake?
  phrasing_ops: 5
  slug: hopae-inc-workspace-api-activation-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: App management
  name: Hopae, Inc. Workspace API - Apps API
  phrasing_intents:
  - id: WorkspaceAppsController_createApp
    intent: Create an application
    question: How do I create a new application in the workspace?
  - id: WorkspaceAppsController_listApps
    intent: List applications in the workspace
    question: Which applications exist in my hConnect workspace?
  - id: WorkspaceAppsController_batchCreateApps
    intent: Create several applications at once
    question: Can I create multiple apps in one request?
  - id: WorkspaceAppsController_getRedirectUris
    intent: Get an app's redirect URIs
    question: Which redirect URIs are configured for my app?
  - id: WorkspaceAppsController_updateRedirectUris
    intent: Update an app's redirect URIs
    question: How do I change the redirect URIs on an existing app?
  - id: WorkspaceAppsController_getWebhookConfig
    intent: Get an app's webhook configuration
    question: What webhook URL and events are configured for my app?
  - id: WorkspaceAppsController_updateWebhookConfig
    intent: Update an app's webhook configuration
    question: How do I turn on the webhook for an app?
  - id: WorkspaceAppsController_rotateWebhookSecret
    intent: Rotate an app's webhook secret
    question: How do I rotate the webhook secret on an app?
  phrasing_ops: 13
  slug: hopae-inc-workspace-api-apps-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Production test challenges
  name: Hopae, Inc. Workspace API - Production Tests API
  phrasing_intents:
  - id: WorkspaceProductionTestController_listChallenges
    intent: List an app's production test challenges
    question: Which production test challenges have been created for my app?
  - id: WorkspaceProductionTestController_createChallenge
    intent: Create a production test challenge
    question: How do I create a new production test challenge for my app?
  - id: WorkspaceProductionTestController_getChallengeReport
    intent: Get a production test challenge's report
    question: How many users completed each provider in a test challenge?
  phrasing_ops: 3
  slug: hopae-inc-workspace-api-production-tests-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Workflow configuration per app
  name: Hopae, Inc. Workspace API - Workflows API
  phrasing_intents:
  - id: WorkspaceWorkflowController_getNodeTypes
    intent: List the node types available in a workflow
    question: What node types can I place in a workflow?
  - id: WorkspaceWorkflowController_createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow for my app?
  - id: WorkspaceWorkflowController_listWorkflows
    intent: List all workflows for an app
    question: Which workflows exist for my app?
  - id: WorkspaceWorkflowController_getWorkflow
    intent: Get a workflow
    question: How do I view one workflow's nodes?
  - id: WorkspaceWorkflowController_updateWorkflow
    intent: Update a workflow
    question: Can I change just the entry node of an existing workflow?
  - id: WorkspaceWorkflowController_deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: WorkspaceWorkflowController_setDefault
    intent: Set a workflow as the app default
    question: How do I make a workflow the default?
  phrasing_ops: 7
  slug: hopae-inc-workspace-api-workflows-api
- baseURL: https://sandbox.api.hopae.com/connect
  baseurl_source: declared
  description: Workspace information
  name: Hopae, Inc. Workspace API - Workspace API
  phrasing_intents:
  - id: WorkspaceController_getWorkspace
    intent: Get my workspace details
    question: How many apps are in my hConnect workspace?
  phrasing_ops: 1
  slug: hopae-inc-workspace-api-workspace-api
artifact_total: 27
asyncapis:
- description: Outgoing webhook deliveries from Hopae Connect for the identity verification lifecycle. Every delivery is signed with an HMAC-SHA256 signature in the X-Hopae-Signature header (format `t=<unix-ts>,v1=<
  name: Hopae hConnect Webhooks
  slug: hopae-inc-hconnect-webhooks
collections:
- collection_type: open
  name: hConnect Console - API Keys API
  slug: open-hopae-inc-console-api-keys-api
- collection_type: open
  name: hConnect Console - API Keys Providers API
  slug: open-hopae-inc-providers-api
- collection_type: open
  name: hConnect Console - API Keys Token API
  slug: open-hopae-inc-token-api
- collection_type: open
  name: hConnect Console - API Keys Verifications API
  slug: open-hopae-inc-verifications-api
- collection_type: open
  name: hConnect Console - API Keys Workspace API - Activation API
  slug: open-hopae-inc-workspace-api-activation-api
- collection_type: open
  name: hConnect Console - API Keys Workspace API - Apps API
  slug: open-hopae-inc-workspace-api-apps-api
- collection_type: open
  name: hConnect Console - API Keys Workspace API - Production Tests API
  slug: open-hopae-inc-workspace-api-production-tests-api
- collection_type: open
  name: hConnect Console - API Keys Workspace API - Workflows API
  slug: open-hopae-inc-workspace-api-workflows-api
- collection_type: open
  name: hConnect Console - API Keys Workspace API - Workspace API
  slug: open-hopae-inc-workspace-api-workspace-api
common:
- group: other
  href: https://artifacts.apis.io/hopae-inc/capabilities/hopae-inc-capability-edges.yml
  title: Hopae Business Capability Map
  type: CapabilityMap
  url: capabilities/hopae-inc-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hopae-inc/overlays/hopae-inc-hconnect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hopae-inc-hconnect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hopae-inc/privacy/hopae-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hopae-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hopae-inc/compliance/hopae-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hopae-inc-compliance.yml
- group: auth
  href: https://artifacts.apis.io/hopae-inc/security/hopae-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopae-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hopae-inc/agentic-access/hopae-inc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hopae-inc-agentic-access.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hopae.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hopae.com
- group: auth
  href: https://artifacts.apis.io/hopae-inc/authentication/hopae-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopae-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hopae-inc/scopes/hopae-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hopae-inc-scopes.yml
- group: build
  href: https://artifacts.apis.io/hopae-inc/packages/hopae-inc-packages.yml
  title: ''
  type: Packages
  url: packages/hopae-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/hopae-inc/packages/hopae-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/hopae-inc-packages.yml
- group: agent
  href: https://artifacts.apis.io/hopae-inc/well-known/hopae-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hopae-inc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hopae-inc/mcp/hopae-inc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hopae-inc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hopae-inc/llms/hopae-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hopae-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/hopae-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/conventions/hopae-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hopae-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/conventions/hopae-inc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hopae-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/errors/hopae-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hopae-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/conformance/hopae-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hopae-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/lifecycle/hopae-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hopae-inc-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/hopae-inc/sandbox/hopae-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hopae-inc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/data-model/hopae-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hopae-inc-data-model.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.hopae.com/api-reference/workspace/rate-limit
- group: docs
  href: https://artifacts.apis.io/hopae-inc/asyncapi/hopae-inc-hconnect-webhooks.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hopae-inc-hconnect-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hopae-inc/asyncapi/hopae-inc-hconnect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hopae-inc-hconnect-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/hopae-inc/changelog/hopae-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hopae-inc-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.hopae.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hopae.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hopae.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hopae.com/guides/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:dev@hopae.com
- group: company
  title: ''
  type: Blog
  url: https://www.hopae.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hopae-official
- group: start
  title: ''
  type: SignUp
  url: https://console.hopae.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hopae.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://hopae.com
created: '2026-07-17'
description: Hopae, Inc. (Hopae S.A.) is a digital identity infrastructure company that connects verification providers, regulated businesses, and trust service providers to 65+ government-backed electronic IDs (eIDs) worldwide through a single, compliant API. Its flagship product, hConnect, is a unified global eID verification hub exposing an OIDC OpenID Provider surface plus a REST API for provider discovery and the verification lifecycle. Hopae also ships an accredited eIDAS 2.0 wallet SDK, authored the widely used SD-JWT / SD-JWT-VC reference implementation (donated to the OpenWallet Foundation), and builds around open standards including eIDAS 2.0, mDL, SD-JWT, and W3C Verifiable Credentials. The platform is developer-first with sandbox and production environments, HMAC-signed webhooks, and a published SOC 2 / ISO 27001 / GDPR compliance posture.
image: https://framerusercontent.com/assets/JDrpQK9QXlyYCuykjUrR228U2M.svg
layout: provider
modified: '2026-07-19'
name: Hopae
nav: Providers
network: true
overview: 'Hopae publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Hopae, Inc. Console - API Keys API, Hopae, Inc. Providers API, Hopae, Inc. Token API, and 6 more. Tagged areas include Company, Identity, Identity Verification, Digital Identity, and eID.


  The Hopae catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hopae''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, support, and 30 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Hopae API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 12
  slug: hopae-inc-rules
scopes:
- name: Hopae Scopes
  scope_count: 7
  slug: hopae-inc-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.9
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 66.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hopae-inc/hopae-inc-2026-07-25T221528.png
security:
- kind: authentication
  name: Hopae Authentication
  slug: hopae-inc-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Hopae Domain Security
  slug: hopae-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Hopae Trust Center
  slug: hopae-inc-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, eIDAS 2.0
skill_count: 2
skills:
- name: Create an App, activate providers, and wire webhooks
  slug: hopae-inc-onboard-app
  url: https://artifacts.apis.io/hopae-inc/skills/hopae-inc-onboard-app.md
- name: Verify a user's identity with a global eID
  slug: hopae-inc-verify-identity
  url: https://artifacts.apis.io/hopae-inc/skills/hopae-inc-verify-identity.md
slug: hopae-inc
tags:
- Company
- Identity
- Identity Verification
- Digital Identity
- eID
- Verifiable Credentials
- Authentication
- OpenID Connect
- eIDAS
- KYC
website: https://hopae.com
---
