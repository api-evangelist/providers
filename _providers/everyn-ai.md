---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 3
  name: Everyn Agentic Access
  operation_count: 133
  slug: everyn-ai-agentic-access
  summary_line: 133 operations · 54 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Event-based alert rules and public-safe alert delivery inspection.
  name: Everyn Alert Rules API
  slug: everyn-ai-alert-rules-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Organization-scoped human billing reads and owner/admin billing mutations.
  name: Everyn Billing API
  slug: everyn-ai-billing-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Human-owned immutable deployment authoring and previews; authenticated machine Invocation submission, status, history, cancellation and results.
  name: Everyn Callable Jobs API
  slug: everyn-ai-callable-jobs-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: CSV dataset intake. Direct multipart uploads are limited to 25 MiB and return 202 DatasetUpload resources for async processing.
  name: Everyn Dataset Uploads API
  slug: everyn-ai-dataset-uploads-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Dataset reads and creation from run results. Use /v1/dataset-uploads for CSV intake.
  name: Everyn Datasets API
  slug: everyn-ai-datasets-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Self-starting CSV exports. Clients create, poll/list/read, and download ready exports through the API; there is no public execute action.
  name: Everyn Exports API
  slug: everyn-ai-exports-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Unauthenticated operational readiness checks.
  name: Everyn Health API
  slug: everyn-ai-health-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Reusable job specs and immutable job-spec versions.
  name: Everyn Job Specs API
  slug: everyn-ai-job-specs-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Product model catalog. Reads require job_specs:read; job-spec create/update still validates model IDs against this catalog.
  name: Everyn Models API
  slug: everyn-ai-models-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Browser-admin routes for organizations, members, invitations, API-key management, and audit events. API keys cannot call these admin routes.
  name: Everyn Organization Admin API
  slug: everyn-ai-organization-admin-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Managed run creation, start/cancel/retry, rows, events, outputs, failures, and resolved retry-lineage results.
  name: Everyn Runs API
  slug: everyn-ai-runs-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: 'Organization usage and funding reads: the browser workspace usage snapshot and the machine-readable managed-AI balance preflight (runs:read). The execution-safe balance is advisory — settlement drains'
  name: Everyn Usage API
  slug: everyn-ai-usage-api
- baseURL: https://api.everyn.ai
  baseurl_source: declared
  description: Webhook endpoint management, one-time signing-secret display/rotation, test deliveries, and public-safe delivery inspection.
  name: Everyn Webhooks API
  slug: everyn-ai-webhooks-api
artifact_total: 61
common:
- group: other
  href: https://artifacts.apis.io/everyn-ai/capabilities/everyn-ai-capability-edges.yml
  title: Everyn Business Capability Map
  type: CapabilityMap
  url: capabilities/everyn-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/everyn-ai/agentic-access/everyn-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everyn-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/everyn-ai/plans/everyn-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everyn-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/rules/everyn-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/everyn-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/json-ld/everyn-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everyn-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/everyn-ai/vocabulary/everyn-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everyn-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everyn-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/data-model/everyn-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everyn-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/conventions/everyn-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everyn-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/conventions/everyn-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everyn-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everyn-ai/authentication/everyn-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everyn-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/everyn-ai/lifecycle/everyn-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/everyn-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/lifecycle/everyn-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everyn-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/errors/everyn-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everyn-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everyn-ai/conformance/everyn-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everyn-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everyn-ai/llms/everyn-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everyn-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/everyn-ai/hosts/everyn-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everyn-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/everyn-ai/vendors/everyn-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everyn-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.everyn.ai/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.everyn.ai`
- group: auth
  href: https://artifacts.apis.io/everyn-ai/security/everyn-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everyn-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everyn.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.everyn.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.everyn.ai/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.everyn.ai/docs/api/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.everyn.ai/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.everyn.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everyn.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everyn.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/everyn-ai/terms/everyn-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everyn-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everyn-ai/privacy/everyn-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everyn-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everyn-ai/eligibility/everyn-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everyn-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everyn-ai/ai-preferences/everyn-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everyn-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everyn-ai/data-license/everyn-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everyn-ai-data-license.yml
created: '2026-11-07'
description: 'I started Everyn because I want people to have more control over their future. As AI automates more work traditionally done by humans, we need easy to use tools that give individuals the same power as the organizations automating their jobs. Our mission is to ensure every human can prosper in the age of AI. The metric I think captures this is Agents per Average Human. If the average human can have hundreds of agents working around the clock to help them achieve their goals, they can independently create more value, earn income, and own valuable assets. Our vision is to be the place where humans deploy the AI workforces that help them achieve their dreams. The idea came from building agent orchestrations myself. I kept rebuilding the same machinery: take some information, have an agent do work, and collect the results in a common structure. I thought we could make that pattern reusable, so people could describe what they wanted done without having to do complex technical work
  every time. Building the machinery was only half the problem. Even when AI helped write the code, I still had to figure out whether the results were any good and maintain it over time. That''s the basis for Everyn: make bulk AI work easy to set up, and make it easy to evaluate and improve. I want the average human to have hundreds of AI agents working alongside them, in ways they can understand and afford. The person still brings the idea. Everyn should give them more capacity to act on it: to test an idea, build a business, and create something of their own. That''s the future I want to help make possible. Max Bryan Founder, Everyn Everyn, Inc. is a Delaware corporation. Product and support questions go to help@everyn.ai. Legal notices go to legal@everyn.ai. For account, billing, product, or service questions, email help@everyn.ai. Policies live on this site.'
image: https://www.everyn.ai/icon.svg
json_schemas:
- name: AlertRuleCreateRequestBody
  property_count: 5
  slug: everyn-ai-alert-rule-create-request-body
- name: AlertRuleResponse
  property_count: 9
  slug: everyn-ai-alert-rule-response
- name: AlertRuleUpdateRequestBody
  property_count: 5
  slug: everyn-ai-alert-rule-update-request-body
- name: ApiKeyResponse
  property_count: 10
  slug: everyn-ai-api-key-response
- name: AuditEventResponse
  property_count: 8
  slug: everyn-ai-audit-event-response
- name: BillingOverviewResponse
  property_count: 13
  slug: everyn-ai-billing-overview-response
- name: Body_create_dataset_upload_v1_dataset_uploads_post
  property_count: 4
  slug: everyn-ai-body-create-dataset-upload-v1-dataset-uploads-post
- name: CallableHistoryResponse
  property_count: 25
  slug: everyn-ai-callable-history-response
- name: CountedBidirectionalPage[DatasetReadResponse]
  property_count: 4
  slug: everyn-ai-counted-bidirectional-page-dataset-read-response
- name: CreatedApiKeyResponse
  property_count: 11
  slug: everyn-ai-created-api-key-response
- name: CreatedOrganizationInvitationResponse
  property_count: 14
  slug: everyn-ai-created-organization-invitation-response
- name: DatasetProfileResponse
  property_count: 5
  slug: everyn-ai-dataset-profile-response
- name: DatasetReadResponse
  property_count: 10
  slug: everyn-ai-dataset-read-response
- name: DatasetUploadResponse
  property_count: 13
  slug: everyn-ai-dataset-upload-response
- name: ExportCreateRequestBody
  property_count: 3
  slug: everyn-ai-export-create-request-body
- name: ExportResponse
  property_count: 13
  slug: everyn-ai-export-response
- name: JobSpecDetailResponse
  property_count: 16
  slug: everyn-ai-job-spec-detail-response
- name: ManagedAiBalanceResponse
  property_count: 4
  slug: everyn-ai-managed-ai-balance-response
- name: ModelResponse
  property_count: 19
  slug: everyn-ai-model-response
- name: OrganizationInvitationResponse
  property_count: 13
  slug: everyn-ai-organization-invitation-response
- name: OrganizationMemberResponse
  property_count: 10
  slug: everyn-ai-organization-member-response
- name: Page[AlertDeliveryResponse]
  property_count: 2
  slug: everyn-ai-page-alert-delivery-response
- name: Page[AlertRuleResponse]
  property_count: 2
  slug: everyn-ai-page-alert-rule-response
- name: Page[DatasetRowResponse]
  property_count: 2
  slug: everyn-ai-page-dataset-row-response
- name: Page[DatasetUploadResponse]
  property_count: 2
  slug: everyn-ai-page-dataset-upload-response
- name: Page[ExportResponse]
  property_count: 2
  slug: everyn-ai-page-export-response
- name: Page[ModelProviderResponse]
  property_count: 2
  slug: everyn-ai-page-model-provider-response
- name: Page[ModelResponse]
  property_count: 2
  slug: everyn-ai-page-model-response
- name: Page[WebhookDeliveryResponse]
  property_count: 2
  slug: everyn-ai-page-webhook-delivery-response
- name: PlanTransitionQuoteResponse
  property_count: 28
  slug: everyn-ai-plan-transition-quote-response
- name: RunDatasetCreateRequest
  property_count: 2
  slug: everyn-ai-run-dataset-create-request
- name: RunResponse
  property_count: 29
  slug: everyn-ai-run-response
- name: TopUpIntentResponse
  property_count: 19
  slug: everyn-ai-top-up-intent-response
- name: WebhookDeliveryDetailResponse
  property_count: 13
  slug: everyn-ai-webhook-delivery-detail-response
- name: WebhookEndpointCreateRequestBody
  property_count: 4
  slug: everyn-ai-webhook-endpoint-create-request-body
- name: WebhookEndpointResponse
  property_count: 9
  slug: everyn-ai-webhook-endpoint-response
- name: WebhookEndpointSecretResponse
  property_count: 10
  slug: everyn-ai-webhook-endpoint-secret-response
- name: WebhookEndpointUpdateRequestBody
  property_count: 4
  slug: everyn-ai-webhook-endpoint-update-request-body
- name: WorkspaceUsageResponse
  property_count: 9
  slug: everyn-ai-workspace-usage-response
- name: WorkspaceUsageUnavailableResponse
  property_count: 7
  slug: everyn-ai-workspace-usage-unavailable-response
jsonld:
- class_count: 120
  name: Everyn Ai Context
  property_count: 335
  slug: everyn-ai-context
layout: provider
modified: '2026-11-07'
name: Everyn
nav: Providers
network: true
overview: 'Everyn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Alert Rules API, Billing API, Callable Jobs API, and 10 more. Tagged areas include Artificial Intelligence, Automation, Productivity, Agents, and Platform.


  The Everyn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Everyn''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 28 more developer resources.'
plans:
- name: Everyn Plans Pricing
  plan_count: 2
  slug: everyn-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Everyn Rate Limits
  slug: everyn-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Everyn API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 14
  slug: everyn-ai-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Everyn Authentication
  slug: everyn-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Everyn Domain Security
  slug: everyn-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: everyn-ai-basic
  slug: everyn-ai-basic
  url: https://artifacts.apis.io/everyn-ai/skills/everyn-ai-basic.md
slug: everyn-ai
tags:
- Artificial Intelligence
- Automation
- Productivity
- Agents
- Platform
website: https://everyn.ai/
---
