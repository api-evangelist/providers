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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 6
  name: Nopaque Limited Agentic Access
  operation_count: 246
  slug: nopaque-co-uk-agentic-access
  summary_line: 246 operations · 122 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Identity anchoring. A workspace proves one real phone number by SMS one-time code, so every call it later places is attributable to a human who proved possession of that number. Accountability is deco
  name: Nopaque Limited Anchors API
  slug: nopaque-co-uk-anchors-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Workspace-scoped API key management.
  name: Nopaque Limited API Keys API
  slug: nopaque-co-uk-api-keys-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Audio file uploads, downloads, and metadata for mapping recordings and test artefacts.
  name: Nopaque Limited Audio API
  slug: nopaque-co-uk-audio-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: 'The workspace''s activity log: who changed what, when, and how (in the app, with an API key, or by nopaque staff). Read-only. Reading it with an API key is an Enterprise feature.'
  name: Nopaque Limited Audit API
  slug: nopaque-co-uk-audit-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Subscription, usage events, capacity packs, token packs, entitlement checks.
  name: Nopaque Limited Billing API
  slug: nopaque-co-uk-billing-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Handing an agent-created workspace to the human who will own it. The agent mints a one-hour single-use link; the human opens it, sets their own credentials and pays. The agent never learns those crede
  name: Nopaque Limited Claim API
  slug: nopaque-co-uk-claim-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: 'Comments on jobs: start a thread about a run (optionally anchored to a turn or to quoted text from its transcript), reply in it, list the workspace''s recent threads, and read every thread on one job. '
  name: Nopaque Limited Comments API
  slug: nopaque-co-uk-comments-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Regulatory compliance testing (Ofcom, FCA, etc.) with structured catalogue and PDF reports.
  name: Nopaque Limited Compliance API
  slug: nopaque-co-uk-compliance-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Shared data tables for test parameter expansion.
  name: Nopaque Limited Datasets API
  slug: nopaque-co-uk-datasets-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Chat-channel testing - step assertions, freeform missions and compliance, against Connect chat, REST bots or an embedded widget.
  name: Nopaque Limited Digital Testing API
  slug: nopaque-co-uk-digital-testing-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: UI walkthrough guides and reference pages, as text for agents.
  name: Nopaque Limited Guides API
  slug: nopaque-co-uk-guides-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: 'The platform''s two language sets, as reference data: the transcription languages a standard test or a mapping run is transcribed in, and the call languages a mission test is spoken in. The same answer'
  name: Nopaque Limited Languages API
  slug: nopaque-co-uk-languages-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Concurrent call simulations at scale to validate capacity.
  name: Nopaque Limited Load Testing API
  slug: nopaque-co-uk-load-testing-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Discover IVR call flows by calling the number and exploring DTMF menus.
  name: Nopaque Limited Mapping API
  slug: nopaque-co-uk-mapping-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: AI-judged tests where an LLM agent calls the IVR with a freeform "mission".
  name: Nopaque Limited Mission Tests API
  slug: nopaque-co-uk-mission-tests-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Alert rules and the email destinations they send to. A rule watches a schedule, a saved test or a batch, and emails its destinations when runs fail and when they recover.
  name: Nopaque Limited Notifications API
  slug: nopaque-co-uk-notifications-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Phone numbers a workspace rents from nopaque. Numbers are bought on nopaque's carrier account and sub-allocated for a workspace's exclusive use; the workspace never holds the number itself. Each numbe
  name: Nopaque Limited Numbers API
  slug: nopaque-co-uk-numbers-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Reusable voice and data profiles for test configuration.
  name: Nopaque Limited Profiles API
  slug: nopaque-co-uk-profiles-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Recurring schedules for any test type.
  name: Nopaque Limited Schedules API
  slug: nopaque-co-uk-schedules-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: 'Support tickets: raise one, read the ones this workspace has raised, and reply on the thread. In-app only (a signed-in person''s token) — there is no API key route, because raising a ticket is a human '
  name: Nopaque Limited Support API
  slug: nopaque-co-uk-support-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Reversed-direction testing - the customer's platform runs a survey and nopaque answers it as the respondent.
  name: Nopaque Limited Survey Tests API
  slug: nopaque-co-uk-survey-tests-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Scripted regression tests over real PSTN. One-shot, batch, sweep, and mission tests.
  name: Nopaque Limited Testing API
  slug: nopaque-co-uk-testing-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: User profile and preferences.
  name: Nopaque Limited Users API
  slug: nopaque-co-uk-users-api
- baseURL: https://api.nopaque.co.uk
  baseurl_source: declared
  description: Workspace CRUD, membership, settings, and invites.
  name: Nopaque Limited Workspaces API
  slug: nopaque-co-uk-workspaces-api
artifact_total: 119
common:
- group: other
  href: https://artifacts.apis.io/nopaque-co-uk/capabilities/nopaque-co-uk-capability-edges.yml
  title: Nopaque Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/nopaque-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nopaque-co-uk/agentic-access/nopaque-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nopaque-co-uk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nopaque-co-uk/rate-limits/nopaque-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nopaque-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nopaque-co-uk/plans/nopaque-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nopaque-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/rules/nopaque-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/nopaque-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/json-ld/nopaque-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nopaque-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/vocabulary/nopaque-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nopaque-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nopaque-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/data-model/nopaque-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nopaque-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/conventions/nopaque-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nopaque-co-uk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nopaque-co-uk/authentication/nopaque-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nopaque-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/errors/nopaque-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nopaque-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nopaque-co-uk/conformance/nopaque-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nopaque-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nopaque-co-uk/llms/nopaque-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nopaque-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/nopaque-co-uk/a2a/nopaque-co-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nopaque-co-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/nopaque-co-uk/mcp/nopaque-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nopaque-co-uk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nopaque-co-uk/well-known/nopaque-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nopaque-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/nopaque-co-uk/hosts/nopaque-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nopaque-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/nopaque-co-uk/vendors/nopaque-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nopaque-co-uk-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@nopaque/sdk
- group: start
  title: ''
  type: Login
  url: https://www.nopaque.co.uk/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nopaque
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nopaque.co.uk/docs/agent-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://www.nopaque.co.uk/llms.txt
- group: auth
  href: https://artifacts.apis.io/nopaque-co-uk/security/nopaque-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nopaque-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nopaque.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://www.nopaque.co.uk/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nopaque.co.uk/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nopaque.co.uk/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nopaque.co.uk/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nopaque.co.uk/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nopaque.co.uk/terms
created: '2026-11-29'
description: Nopaque Limited provides a voice testing platform for agentic IVR systems, enabling financial‑services teams and other regulated organisations to map, test, schedule and prove the compliance of their voice channels. The service runs real PSTN calls against IVRs and AI voice agents, generating dated, evidence‑grade reports that satisfy regulators such as the FCA and Ofcom. Features include route discovery, automated testing, alerting, and detailed compliance documentation, all delivered via a web‑based dashboard and API access.
image: https://www.nopaque.co.uk/og-default.png
json_schemas:
- name: AddProfileItemRequest
  property_count: 0
  slug: nopaque-co-uk-add-profile-item-request
- name: AlertRule
  property_count: 20
  slug: nopaque-co-uk-alert-rule
- name: AnchorReleaseRequest
  property_count: 2
  slug: nopaque-co-uk-anchor-release-request
- name: AnchorRequestCodeRequest
  property_count: 1
  slug: nopaque-co-uk-anchor-request-code-request
- name: AnchorVerifyCodeRequest
  property_count: 3
  slug: nopaque-co-uk-anchor-verify-code-request
- name: AudioObject
  property_count: 16
  slug: nopaque-co-uk-audio-object
- name: AuditEventsPage
  property_count: 4
  slug: nopaque-co-uk-audit-events-page
- name: BillingInfo
  property_count: 12
  slug: nopaque-co-uk-billing-info
- name: CommentAnchor
  property_count: 4
  slug: nopaque-co-uk-comment-anchor
- name: Comment
  property_count: 5
  slug: nopaque-co-uk-comment
- name: CommentThread
  property_count: 12
  slug: nopaque-co-uk-comment-thread
- name: ComplianceCatalogueResponse
  property_count: 4
  slug: nopaque-co-uk-compliance-catalogue-response
- name: ComplianceReport
  property_count: 0
  slug: nopaque-co-uk-compliance-report
- name: ContactRequest
  property_count: 6
  slug: nopaque-co-uk-contact-request
- name: CreateApiKeyRequest
  property_count: 1
  slug: nopaque-co-uk-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 5
  slug: nopaque-co-uk-create-api-key-response
- name: CreateAudioUploadUrlRequest
  property_count: 7
  slug: nopaque-co-uk-create-audio-upload-url-request
- name: CreateAudioUploadUrlResponse
  property_count: 4
  slug: nopaque-co-uk-create-audio-upload-url-response
- name: CreateDatasetRequest
  property_count: 3
  slug: nopaque-co-uk-create-dataset-request
- name: CreateDigitalTestRunRequest
  property_count: 19
  slug: nopaque-co-uk-create-digital-test-run-request
- name: CreateMappingJobRequest
  property_count: 5
  slug: nopaque-co-uk-create-mapping-job-request
- name: CreateProfileRequest
  property_count: 2
  slug: nopaque-co-uk-create-profile-request
- name: CreateScheduleRequest
  property_count: 9
  slug: nopaque-co-uk-create-schedule-request
- name: CreateSurveyTestConfigRequest
  property_count: 10
  slug: nopaque-co-uk-create-survey-test-config-request
- name: Dataset
  property_count: 8
  slug: nopaque-co-uk-dataset
- name: DeleteDatasetResponse
  property_count: 2
  slug: nopaque-co-uk-delete-dataset-response
- name: DeleteScheduleResponse
  property_count: 1
  slug: nopaque-co-uk-delete-schedule-response
- name: EnrichmentRun
  property_count: 8
  slug: nopaque-co-uk-enrichment-run
- name: Entitlement
  property_count: 9
  slug: nopaque-co-uk-entitlement
- name: FindProfilesByParametersResponse
  property_count: 2
  slug: nopaque-co-uk-find-profiles-by-parameters-response
- name: GenerateCompliancePdfResponse
  property_count: 0
  slug: nopaque-co-uk-generate-compliance-pdf-response
- name: GenerateSpeechRequest
  property_count: 4
  slug: nopaque-co-uk-generate-speech-request
- name: GenerateSpeechResponse
  property_count: 8
  slug: nopaque-co-uk-generate-speech-response
- name: GetAudioDownloadUrlResponse
  property_count: 5
  slug: nopaque-co-uk-get-audio-download-url-response
- name: GuideEntry
  property_count: 5
  slug: nopaque-co-uk-guide-entry
- name: Guide
  property_count: 6
  slug: nopaque-co-uk-guide
- name: LanguageCatalogue
  property_count: 2
  slug: nopaque-co-uk-language-catalogue
- name: ListDatasetsResponse
  property_count: 1
  slug: nopaque-co-uk-list-datasets-response
- name: ListPendingInviteForUser
  property_count: 8
  slug: nopaque-co-uk-list-pending-invite-for-user
- name: ListSchedulesResponse
  property_count: 2
  slug: nopaque-co-uk-list-schedules-response
- name: ListSurveyRunsResponse
  property_count: 2
  slug: nopaque-co-uk-list-survey-runs-response
- name: LoadTestFailurePatterns
  property_count: 13
  slug: nopaque-co-uk-load-test-failure-patterns
- name: MappingJob
  property_count: 19
  slug: nopaque-co-uk-mapping-job
- name: MappingTreeEmptyState
  property_count: 8
  slug: nopaque-co-uk-mapping-tree-empty-state
- name: MissionTestConfig
  property_count: 20
  slug: nopaque-co-uk-mission-test-config
- name: MissionTestRun
  property_count: 26
  slug: nopaque-co-uk-mission-test-run
- name: Pricing
  property_count: 10
  slug: nopaque-co-uk-pricing
- name: Profile
  property_count: 8
  slug: nopaque-co-uk-profile
- name: PublicInvite
  property_count: 6
  slug: nopaque-co-uk-public-invite
- name: RerunComplianceRunResponse
  property_count: 1
  slug: nopaque-co-uk-rerun-compliance-run-response
- name: RotateApiKeyRequest
  property_count: 1
  slug: nopaque-co-uk-rotate-api-key-request
- name: RotateApiKeyResponse
  property_count: 7
  slug: nopaque-co-uk-rotate-api-key-response
- name: RunComplianceBatchRequest
  property_count: 4
  slug: nopaque-co-uk-run-compliance-batch-request
- name: RunComplianceBatchResponse
  property_count: 2
  slug: nopaque-co-uk-run-compliance-batch-response
- name: Schedule
  property_count: 20
  slug: nopaque-co-uk-schedule
- name: StartMappingJobRequest
  property_count: 4
  slug: nopaque-co-uk-start-mapping-job-request
- name: StartSurveyTestRequest
  property_count: 5
  slug: nopaque-co-uk-start-survey-test-request
- name: StartSurveyTestResponse
  property_count: 8
  slug: nopaque-co-uk-start-survey-test-response
- name: SupportMessage
  property_count: 5
  slug: nopaque-co-uk-support-message
- name: SupportTicketDetail
  property_count: 10
  slug: nopaque-co-uk-support-ticket-detail
- name: SupportTicketSummary
  property_count: 8
  slug: nopaque-co-uk-support-ticket-summary
- name: SurveyTestConfig
  property_count: 14
  slug: nopaque-co-uk-survey-test-config
- name: TestConfig
  property_count: 20
  slug: nopaque-co-uk-test-config
- name: UpdateApiKeyRequest
  property_count: 3
  slug: nopaque-co-uk-update-api-key-request
- name: UpdateApiKeyResponse
  property_count: 4
  slug: nopaque-co-uk-update-api-key-response
- name: UpdateDatasetRequest
  property_count: 3
  slug: nopaque-co-uk-update-dataset-request
- name: UpdateMissionTestConfigRequest
  property_count: 15
  slug: nopaque-co-uk-update-mission-test-config-request
- name: UpdatePathRuleRequest
  property_count: 4
  slug: nopaque-co-uk-update-path-rule-request
- name: UpdateProfileItemRequest
  property_count: 2
  slug: nopaque-co-uk-update-profile-item-request
- name: UpdateProfileRequest
  property_count: 2
  slug: nopaque-co-uk-update-profile-request
- name: UpdateScheduleRequest
  property_count: 8
  slug: nopaque-co-uk-update-schedule-request
- name: UpdateSurveyTestConfigRequest
  property_count: 10
  slug: nopaque-co-uk-update-survey-test-config-request
- name: UpdateUserPreferencesRequest
  property_count: 2
  slug: nopaque-co-uk-update-user-preferences-request
- name: UpdateUserRequest
  property_count: 1
  slug: nopaque-co-uk-update-user-request
- name: UsageSummary
  property_count: 5
  slug: nopaque-co-uk-usage-summary
- name: UserPreferences
  property_count: 2
  slug: nopaque-co-uk-user-preferences
- name: User
  property_count: 7
  slug: nopaque-co-uk-user
- name: V2BalanceResponse
  property_count: 11
  slug: nopaque-co-uk-v2-balance-response
- name: WorkspaceInvite
  property_count: 9
  slug: nopaque-co-uk-workspace-invite
- name: WorkspaceMember
  property_count: 6
  slug: nopaque-co-uk-workspace-member
- name: WorkspacePlanSummary
  property_count: 8
  slug: nopaque-co-uk-workspace-plan-summary
- name: Workspace
  property_count: 12
  slug: nopaque-co-uk-workspace
jsonld:
- class_count: 120
  name: Nopaque Co Uk Context
  property_count: 366
  slug: nopaque-co-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nopaque.co.uk requiring an API key.
  name: Nopaque Limited MCP Server
  slug: nopaque-co-uk-mcp-yml
modified: '2026-11-29'
name: Nopaque Limited
nav: Providers
network: true
overview: 'Nopaque Limited publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Anchors API, API Keys API, Audio API, and 21 more. Tagged areas include Voice Testing, IVR Testing, Compliance, Financial Services, and Load Testing.


  The Nopaque Limited catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nopaque Limited''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: Nopaque Limited Plans Pricing
  plan_count: 4
  slug: nopaque-co-uk-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Nopaque Limited Rate Limits
  slug: nopaque-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Nopaque Limited API Rules
  rule_count: 76
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 14
  slug: nopaque-co-uk-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 87.5
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Nopaque Limited Authentication
  slug: nopaque-co-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nopaque Limited Domain Security
  slug: nopaque-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: nopaque-co-uk-buy-number
  slug: nopaque-co-uk-buy-number
  url: https://artifacts.apis.io/nopaque-co-uk/skills/nopaque-co-uk-buy-number.md
- name: nopaque-co-uk-create-profile-with-item
  slug: nopaque-co-uk-create-profile-with-item
  url: https://artifacts.apis.io/nopaque-co-uk/skills/nopaque-co-uk-create-profile-with-item.md
- name: nopaque-co-uk-create-workspace-with-invites
  slug: nopaque-co-uk-create-workspace-with-invites
  url: https://artifacts.apis.io/nopaque-co-uk/skills/nopaque-co-uk-create-workspace-with-invites.md
- name: nopaque-co-uk-schedule-management
  slug: nopaque-co-uk-schedule-management
  url: https://artifacts.apis.io/nopaque-co-uk/skills/nopaque-co-uk-schedule-management.md
- name: nopaque-co-uk-upgrade-subscription
  slug: nopaque-co-uk-upgrade-subscription
  url: https://artifacts.apis.io/nopaque-co-uk/skills/nopaque-co-uk-upgrade-subscription.md
slug: nopaque-co-uk
tags:
- Voice Testing
- IVR Testing
- Compliance
- Financial Services
- Load Testing
website: https://www.nopaque.co.uk
---
