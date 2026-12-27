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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 3
  name: CueFrame Agentic Access
  operation_count: 179
  slug: cueframe-ai-agentic-access
  summary_line: 179 operations · 103 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The account API from CueFrame — 5 operation(s) for account.
  name: CueFrame Account API
  slug: cueframe-ai-account-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The api-keys API from CueFrame — 1 operation(s) for api-keys.
  name: CueFrame API Keys API
  slug: cueframe-ai-api-keys-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The billing API from CueFrame — 3 operation(s) for billing.
  name: CueFrame Billing API
  slug: cueframe-ai-billing-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Org-scoped brand kits (read-only).
  name: CueFrame Brand Kits API
  slug: cueframe-ai-brand-kits-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The briefs API from CueFrame — 2 operation(s) for briefs.
  name: CueFrame Briefs API
  slug: cueframe-ai-briefs-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The checkpoints API from CueFrame — 5 operation(s) for checkpoints.
  name: CueFrame Checkpoints API
  slug: cueframe-ai-checkpoints-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Clipping capability — find publishable moments in long-form media (suggestions) and compose from a chosen moment.
  name: CueFrame Clips API
  slug: cueframe-ai-clips-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Built-in + org-installed components.
  name: CueFrame Components API
  slug: cueframe-ai-components-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The compose API from CueFrame — 7 operation(s) for compose.
  name: CueFrame Compose API
  slug: cueframe-ai-compose-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: 'Warm reactive session: render frames, capture stills, and verify (judge-score) a composition in a loop.'
  name: CueFrame Compose Session API
  slug: cueframe-ai-compose-session-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The compositions API from CueFrame — 7 operation(s) for compositions.
  name: CueFrame Compositions API
  slug: cueframe-ai-compositions-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The consult API from CueFrame — 1 operation(s) for consult.
  name: CueFrame Consult API
  slug: cueframe-ai-consult-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The critics API from CueFrame — 2 operation(s) for critics.
  name: CueFrame Critics API
  slug: cueframe-ai-critics-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The editorial API from CueFrame — 15 operation(s) for editorial.
  name: CueFrame Editorial API
  slug: cueframe-ai-editorial-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The evidence API from CueFrame — 4 operation(s) for evidence.
  name: CueFrame Evidence API
  slug: cueframe-ai-evidence-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The exports API from CueFrame — 6 operation(s) for exports.
  name: CueFrame Exports API
  slug: cueframe-ai-exports-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The fonts API from CueFrame — 2 operation(s) for fonts.
  name: CueFrame Fonts API
  slug: cueframe-ai-fonts-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated health + introspection.
  name: CueFrame Health API
  slug: cueframe-ai-health-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The jobs API from CueFrame — 2 operation(s) for jobs.
  name: CueFrame Jobs API
  slug: cueframe-ai-jobs-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Media items — uploads, generation, transcripts.
  name: CueFrame Media API
  slug: cueframe-ai-media-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Projects container + metadata.
  name: CueFrame Projects API
  slug: cueframe-ai-projects-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The registry API from CueFrame — 5 operation(s) for registry.
  name: CueFrame Registry API
  slug: cueframe-ai-registry-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Render jobs — create, status, stream, cancel, refresh URL.
  name: CueFrame Renders API
  slug: cueframe-ai-renders-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The resources API from CueFrame — 2 operation(s) for resources.
  name: CueFrame Resources API
  slug: cueframe-ai-resources-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Multi-angle session recordings + mux.
  name: CueFrame Sessions API
  slug: cueframe-ai-sessions-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Public agent skills (SKILL.md) — discovery + markdown.
  name: CueFrame Skills API
  slug: cueframe-ai-skills-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The templates API from CueFrame — 15 operation(s) for templates.
  name: CueFrame Templates API
  slug: cueframe-ai-templates-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: The traces API from CueFrame — 1 operation(s) for traces.
  name: CueFrame Traces API
  slug: cueframe-ai-traces-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: Outbound webhooks (HMAC-signed, retried, dead-lettered).
  name: CueFrame Webhooks API
  slug: cueframe-ai-webhooks-api
- baseURL: https://api.cueframe.ai
  baseurl_source: declared
  description: 'One-call editing handle: mint a project + import its source URL in a single request.'
  name: CueFrame Workspace API
  slug: cueframe-ai-workspace-api
artifact_total: 125
asyncapis:
- description: ''
  name: Cueframe Ai Webhooks
  slug: cueframe-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cueframe-ai/capabilities/cueframe-ai-capability-edges.yml
  title: CueFrame Business Capability Map
  type: CapabilityMap
  url: capabilities/cueframe-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cueframe-ai/agentic-access/cueframe-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cueframe-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cueframe-ai/plans/cueframe-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cueframe-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/rules/cueframe-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cueframe-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/json-ld/cueframe-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cueframe-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cueframe-ai/vocabulary/cueframe-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cueframe-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cueframe-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/asyncapi/cueframe-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cueframe-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/data-model/cueframe-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cueframe-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/cueframe-ai/cli/cueframe-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cueframe-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/cueframe-ai/changelog/cueframe-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cueframe-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/conventions/cueframe-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cueframe-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/conventions/cueframe-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cueframe-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/cueframe-ai/sandbox/cueframe-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cueframe-ai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/cueframe-ai/lifecycle/cueframe-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cueframe-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/lifecycle/cueframe-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cueframe-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/errors/cueframe-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cueframe-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cueframe-ai/conformance/cueframe-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cueframe-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cueframe-ai/overlays/cueframe-ai-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cueframe-ai-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cueframe-ai/llms/cueframe-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cueframe-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/cueframe-ai/mcp/cueframe-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cueframe-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cueframe-ai/mcp/cueframe-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cueframe-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cueframe-ai/well-known/cueframe-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cueframe-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cueframe-ai/hosts/cueframe-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cueframe-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cueframe-ai/integrations/cueframe-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cueframe-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cueframe-ai/vendors/cueframe-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cueframe-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cueframe-ai/packages/cueframe-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cueframe-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cueframe-ai/scopes/cueframe-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cueframe-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cueframe-ai/authentication/cueframe-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cueframe-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cueframe.ai/
- group: auth
  href: https://artifacts.apis.io/cueframe-ai/security/cueframe-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cueframe-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cueframe.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cueframe.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cueframe.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cueframe.ai/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cueframe.ai/changelog
- group: build
  title: ''
  type: SDKs
  url: https://github.com/cueframe-ai/cueframe-mcp/tree/main/packages/sdk
- group: operate
  title: ''
  type: Support
  url: https://cueframe.ai/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cueframe.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cueframe-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://cueframe.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cueframe.ai/start
- group: start
  title: ''
  type: Login
  url: https://app.cueframe.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cueframe.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cueframe.ai/privacy
- group: company
  title: ''
  type: About
  url: https://cueframe.ai/about
- group: docs
  title: ''
  type: Guides
  url: https://cueframe.ai/guides
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cueframe-ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cueframe.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cueframe-ai/terms/cueframe-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cueframe-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cueframe-ai/privacy/cueframe-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cueframe-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cueframe-ai/eligibility/cueframe-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cueframe-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cueframe-ai/ai-preferences/cueframe-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cueframe-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cueframe-ai/data-license/cueframe-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cueframe-ai-data-license.yml
created: '2026-11-04'
description: 'CueFrame (CueFrame, Inc.) builds video editing tools for people, developers, and AI agents, combining a free desktop editor with cloud rendering. Its developer platform is a deterministic video composition API: the edit is written as data and CueFrame renders it, so the same input renders the same video every time and edits are surgical. It is reachable over REST (api.cueframe.ai, with an OpenAPI description and OAuth/PKCE), a CLI, an MCP server for agents, an SDK, and a keyless pay-per-call mode.'
image: https://cueframe.ai/opengraph-image
json_schemas:
- name: AccountResponse
  property_count: 8
  slug: cueframe-ai-account-response
- name: AcquireRegistryItemResponse
  property_count: 4
  slug: cueframe-ai-acquire-registry-item-response
- name: ApiKeyCreateRequest
  property_count: 3
  slug: cueframe-ai-api-key-create-request
- name: ApiKeyResponse
  property_count: 4
  slug: cueframe-ai-api-key-response
- name: BillingPlansResponse
  property_count: 2
  slug: cueframe-ai-billing-plans-response
- name: BrandKitCreateRequest
  property_count: 26
  slug: cueframe-ai-brand-kit-create-request
- name: BrandKitExemplarsResponse
  property_count: 2
  slug: cueframe-ai-brand-kit-exemplars-response
- name: BrandKitResponse
  property_count: 25
  slug: cueframe-ai-brand-kit-response
- name: BriefCreateRequest
  property_count: 21
  slug: cueframe-ai-brief-create-request
- name: BriefListResponse
  property_count: 2
  slug: cueframe-ai-brief-list-response
- name: BriefPatchRequest
  property_count: 20
  slug: cueframe-ai-brief-patch-request
- name: BriefResponse
  property_count: 27
  slug: cueframe-ai-brief-response
- name: BuiltinComponentResolveResponse
  property_count: 8
  slug: cueframe-ai-builtin-component-resolve-response
- name: CheckoutRequest
  property_count: 2
  slug: cueframe-ai-checkout-request
- name: CheckoutResponse
  property_count: 4
  slug: cueframe-ai-checkout-response
- name: CheckpointListResponse
  property_count: 2
  slug: cueframe-ai-checkpoint-list-response
- name: CheckpointResponse
  property_count: 18
  slug: cueframe-ai-checkpoint-response
- name: CheckpointResumeRequest
  property_count: 4
  slug: cueframe-ai-checkpoint-resume-request
- name: CheckpointResumeResponse
  property_count: 1
  slug: cueframe-ai-checkpoint-resume-response
- name: CompareFramesRequest
  property_count: 4
  slug: cueframe-ai-compare-frames-request
- name: CompareFramesResponse
  property_count: 3
  slug: cueframe-ai-compare-frames-response
- name: ComponentCreateRequest
  property_count: 11
  slug: cueframe-ai-component-create-request
- name: ComponentListResponse
  property_count: 0
  slug: cueframe-ai-component-list-response
- name: ComponentPatchRequest
  property_count: 15
  slug: cueframe-ai-component-patch-request
- name: ComponentPreviewRequest
  property_count: 7
  slug: cueframe-ai-component-preview-request
- name: ComponentSourceResponse
  property_count: 16
  slug: cueframe-ai-component-source-response
- name: ComponentUpdateRequest
  property_count: 15
  slug: cueframe-ai-component-update-request
- name: ComposeCreateRequest
  property_count: 13
  slug: cueframe-ai-compose-create-request
- name: ComposeCreateResponse
  property_count: 5
  slug: cueframe-ai-compose-create-response
- name: ComposeDispatchReconciliationResponse
  property_count: 4
  slug: cueframe-ai-compose-dispatch-reconciliation-response
- name: ComposeJobDetailResponse
  property_count: 13
  slug: cueframe-ai-compose-job-detail-response
- name: ComposeSelectRequest
  property_count: 3
  slug: cueframe-ai-compose-select-request
- name: ComposeSelectResponse
  property_count: 2
  slug: cueframe-ai-compose-select-response
- name: ComposeSessionOpenRequest
  property_count: 2
  slug: cueframe-ai-compose-session-open-request
- name: CompositionApplyRequest
  property_count: 9
  slug: cueframe-ai-composition-apply-request
- name: CompositionFromSuggestionRequest
  property_count: 2
  slug: cueframe-ai-composition-from-suggestion-request
- name: CompositionFromSuggestionResponse
  property_count: 5
  slug: cueframe-ai-composition-from-suggestion-response
- name: CompositionOp
  property_count: 0
  slug: cueframe-ai-composition-op
- name: CompositionReadResponse
  property_count: 0
  slug: cueframe-ai-composition-read-response
- name: CompositionReplaceRequest
  property_count: 0
  slug: cueframe-ai-composition-replace-request
- name: Composition
  property_count: 12
  slug: cueframe-ai-composition
- name: ConsultRequest
  property_count: 4
  slug: cueframe-ai-consult-request
- name: ConsultResponse
  property_count: 4
  slug: cueframe-ai-consult-response
- name: CriticCreateRequest
  property_count: 8
  slug: cueframe-ai-critic-create-request
- name: CriticListResponse
  property_count: 1
  slug: cueframe-ai-critic-list-response
- name: CriticResponse
  property_count: 4
  slug: cueframe-ai-critic-response
- name: DeriveCompositionRequest
  property_count: 3
  slug: cueframe-ai-derive-composition-request
- name: EditorialBriefCreateRequest
  property_count: 2
  slug: cueframe-ai-editorial-brief-create-request
- name: EditorialBriefUpdateRequest
  property_count: 3
  slug: cueframe-ai-editorial-brief-update-request
- name: ExemplarUploadsRequest
  property_count: 3
  slug: cueframe-ai-exemplar-uploads-request
- name: ExemplarUploadsResponse
  property_count: 4
  slug: cueframe-ai-exemplar-uploads-response
- name: ExternalRegistryCandidate
  property_count: 18
  slug: cueframe-ai-external-registry-candidate
- name: GetRegistryAcquisitionResponse
  property_count: 4
  slug: cueframe-ai-get-registry-acquisition-response
- name: JobEnqueueResponse
  property_count: 4
  slug: cueframe-ai-job-enqueue-response
- name: PreviewFrameRequest
  property_count: 7
  slug: cueframe-ai-preview-frame-request
- name: ProfileResponse
  property_count: 5
  slug: cueframe-ai-profile-response
- name: RegistrySearchResponse
  property_count: 9
  slug: cueframe-ai-registry-search-response
- name: ReviewDecisionResponse
  property_count: 4
  slug: cueframe-ai-review-decision-response
- name: ReviewPacketResponse
  property_count: 18
  slug: cueframe-ai-review-packet-response
- name: SuggestionsEnvelope
  property_count: 7
  slug: cueframe-ai-suggestions-envelope
- name: SuggestionsTriggerResponse
  property_count: 2
  slug: cueframe-ai-suggestions-trigger-response
- name: TasteCreateRequest
  property_count: 2
  slug: cueframe-ai-taste-create-request
- name: TasteEntry
  property_count: 5
  slug: cueframe-ai-taste-entry
- name: TasteListResponse
  property_count: 2
  slug: cueframe-ai-taste-list-response
- name: TasteUpdateRequest
  property_count: 2
  slug: cueframe-ai-taste-update-request
- name: UsageListResponse
  property_count: 2
  slug: cueframe-ai-usage-list-response
jsonld:
- class_count: 120
  name: Cueframe Ai Context
  property_count: 338
  slug: cueframe-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.cueframe.ai over streamable HTTP requiring OAuth; 107 tools listed.
  name: CueFrame MCP Server
  slug: cueframe
modified: '2026-11-04'
name: CueFrame
nav: Providers
network: true
overview: 'CueFrame publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Account API, API Keys API, Billing API, and 27 more. Tagged areas include Company, Video, Video Editing, Video Rendering, and AI Agents.


  The CueFrame catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CueFrame''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 47 more developer resources.'
plans:
- name: CueFrame Plans Pricing
  plan_count: 3
  slug: cueframe-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: CueFrame Rate Limits
  slug: cueframe-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: CueFrame API Rules
  rule_count: 77
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 18
  slug: cueframe-ai-rules
scopes:
- name: CueFrame Scopes
  scope_count: 12
  slug: cueframe-ai-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 68.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.85
  coverage:
    artifact_dirs: 39
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 83.7
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 76.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: CueFrame Authentication
  slug: cueframe-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: CueFrame Domain Security
  slug: cueframe-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 19
skills:
- name: add-music-bed
  slug: add-music-bed
- name: brand-reel
  slug: brand-reel
- name: clip-a-talking-head
  slug: clip-a-talking-head
- name: composing-video
  slug: composing-video
- name: cueframe-brand-demo
  slug: cueframe-brand-demo
- name: cueframe-cli
  slug: cueframe-cli
- name: cueframe-component-authoring
  slug: cueframe-component-authoring
- name: cueframe-compose-loop
  slug: cueframe-compose-loop
- name: cueframe-connect
  slug: cueframe-connect
- name: cueframe-product-video
  slug: cueframe-product-video
- name: cueframe-reference-video
  slug: cueframe-reference-video
- name: cueframe-scene-shot
  slug: cueframe-scene-shot
- name: cueframe-storyboard
  slug: cueframe-storyboard
- name: every-format-from-one-edit
  slug: every-format-from-one-edit
- name: extracting-brand-kits
  slug: extracting-brand-kits
- name: launch-video
  slug: launch-video
- name: make-a-social-reel
  slug: make-a-social-reel
- name: rebrand-a-video
  slug: rebrand-a-video
- name: video-craft-standards
  slug: video-craft-standards
slug: cueframe-ai
tags:
- Company
- Video
- Video Editing
- Video Rendering
- AI Agents
- MCP
- Media
- Developer Tools
website: https://cueframe.ai/
---
