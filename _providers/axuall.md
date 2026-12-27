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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Axuall Agentic Access
  operation_count: 43
  slug: axuall-agentic-access
  summary_line: 43 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Actor API from Axuall — 1 operation(s) for actor.
  name: Axuall Actor API
  phrasing_intents:
  - id: get_current_actor_v2_current_actor_get
    intent: Get the current actor
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: axuall-actor-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Address Deduplications API from Axuall — 2 operation(s) for address deduplications.
  name: Axuall Address Deduplications API
  phrasing_intents:
  - id: create_address_deduplication_v2_address_deduplications_post
    intent: Rank candidate addresses against a target
    question: How do I find the best match among several candidate addresses for a target?
  - id: get_address_deduplication_v2_address_deduplications__task_id__get
    intent: Get address deduplication results
    question: Which of my candidate addresses best matches the target?
  phrasing_ops: 2
  slug: axuall-address-deduplications-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Agent API from Axuall — 6 operation(s) for agent.
  name: Axuall Agent API
  phrasing_intents:
  - id: agent_chat_v2_agent_chat_post
    intent: Ask an agent a question
    question: How do I send a message to an agent and get its reply?
  - id: list_agent_suggest_prompts_v2_agent_suggest_prompts_get
    intent: List suggested prompts for an agent
    question: What starter prompts does an agent type suggest?
  - id: list_agent_conversations_v2_agent_conversations_get
    intent: List my agent conversations
    question: Which agent conversations have I had?
  - id: get_agent_task_status_v2_agent_task__task_id__get
    intent: Check an agent task's status
    question: Has my agent task finished yet?
  - id: get_agent_conversation_messages_v2_agent_conversations__conversation_id__messages_get
    intent: Read messages in an agent conversation
    question: What did the agent say in a conversation?
  - id: post_agent_message_feedback_v2_agent_conversations__conversation_id__messages__message_id__feedback_post
    intent: Rate an agent's message
    question: Can I tell an agent whether its answer was helpful?
  phrasing_ops: 6
  slug: axuall-agent-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Authentication API from Axuall — 2 operation(s) for authentication.
  name: Axuall Authentication API
  phrasing_intents:
  - id: authenticate_user_v2_auth_post
    intent: Get an API token to call the Axuall API
    question: How do I get a bearer token for the Axuall API?
  - id: sso_initiation_v2_sso_get
    intent: Get a link to start single sign-on
    question: Where do I send a user to begin single sign-on?
  phrasing_ops: 2
  slug: axuall-authentication-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Case Log Artifact API from Axuall — 1 operation(s) for case log artifact.
  name: Axuall Case Log Artifact API
  phrasing_intents:
  - id: get_case_log_artifact_v2_case_logs__npi___type__get
    intent: Download a clinician's case log artifact
    question: Can I download the clinician case logs for the past two years as an XLSX file?
  phrasing_ops: 1
  slug: axuall-case-log-artifact-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Documents API from Axuall — 1 operation(s) for documents.
  name: Axuall Documents API
  phrasing_intents:
  - id: get_document_artifact_v2_documents__npi___type__get
    intent: Stream a provider's generated document
    question: Can I download a provider's case logs as a PDF?
  phrasing_ops: 1
  slug: axuall-documents-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Email API from Axuall — 2 operation(s) for email.
  name: Axuall Email API
  phrasing_intents:
  - id: email_inbound_v2_email_inbound_post
    intent: Receive inbound outreach emails
    question: How does Axuall confirm an SNS subscription for inbound outreach emails?
  - id: verification_email_inbound_v2_verification_emails_inbound_post
    intent: Receive inbound verification emails
    question: How do I receive verification emails sent to my inbox?
  phrasing_ops: 2
  slug: axuall-email-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Facilities API from Axuall — 1 operation(s) for facilities.
  name: Axuall Facilities API
  phrasing_intents:
  - id: list_facilities_v2_facility_list_get
    intent: List facilities a clinician can be privileged at
    question: Which facilities can a clinician be privileged at?
  phrasing_ops: 1
  slug: axuall-facilities-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The FSMB Artifact API from Axuall — 1 operation(s) for fsmb artifact.
  name: Axuall FSMB Artifact API
  phrasing_intents:
  - id: get_fsmb_artifact_v2_fsmb_artifact_get
    intent: Download an FSMB data PDF for a provider
    question: How do I get the FSMB data PDF for a provider?
  phrasing_ops: 1
  slug: axuall-fsmb-artifact-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Invite API from Axuall — 2 operation(s) for invite.
  name: Axuall Invite API
  phrasing_intents:
  - id: create_invite_v2_invite_post
    intent: Create a clinician credentialing invite
    question: How do I create an invite to collect a clinician's credentials?
  - id: send_invite_v2_send_invite_post
    intent: Send a credentialing invite email to a clinician
    question: How do I email a clinician an invite to onboard and share their credentials?
  phrasing_ops: 2
  slug: axuall-invite-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Monitoring reports API from Axuall — 5 operation(s) for monitoring reports.
  name: Axuall Monitoring reports API
  phrasing_intents:
  - id: list_dimensions_v2_monitoring_dimensions_get
    intent: List monitoring report dimensions
    question: What dimensions can I use to filter clinician verification findings?
  - id: get_credential_dimension_v2_monitoring_dimensions_credential_get
    intent: Get credential dimension values
    question: What credential categories and names does the credential dimension return?
  - id: get_dimension_v2_monitoring_dimensions__dimension_name__get
    intent: Get a monitoring dimension
    question: What values does a specific monitoring dimension return?
  - id: list_findings_v2_monitoring_findings_get
    intent: List clinician verification findings
    question: Which clinician verification findings have been reported recently?
  - id: list_expirables_v2_monitoring_expirables_get
    intent: List expiring clinician credentials
    question: Which clinician credentials are expiring soon?
  phrasing_ops: 5
  slug: axuall-monitoring-reports-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Provider Preview API from Axuall — 2 operation(s) for provider preview.
  name: Axuall Provider Preview API
  phrasing_intents:
  - id: provider_preview_v2_provider_preview_get
    intent: Look up a clinician by NPI
    question: Is a given NPI licensed in a state and board certified?
  - id: provider_prefill_v2_provider_prefill_get
    intent: Prefill a clinician's profile
    question: Can I prefill a provider's profile from their NPI or other ID?
  phrasing_ops: 2
  slug: axuall-provider-preview-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Providers API from Axuall — 13 operation(s) for providers.
  name: Axuall Providers API
  phrasing_intents:
  - id: provider_preview_v2_provider_preview_get
    intent: Preview a clinician's credentials
    question: Can I instantly pull a physician's NPI, state licenses and DEA number?
  - id: provider_prefill_v2_provider_prefill_get
    intent: Prefill a provider's profile from an ID
    question: Can I prefill a provider's profile using their NCSBN or NPI?
  - id: list_providers_v2_providers_get
    intent: List providers
    question: Which providers hold a given state license number?
  - id: register_provider_v2_providers_post
    intent: Register a new provider
    question: How do I register a new clinician with Axuall?
  - id: get_provider_v2_providers__provider_id__get
    intent: Get a provider's identifying information
    question: What identifying information is available for one provider?
  - id: list_provider_files_v2_providers__provider_id__files_get
    intent: List a provider's files
    question: Which files are available for a provider to download?
  - id: get_provider_verified_share_v2_providers__provider_id__verified_share_get
    intent: Get a provider's verified credential data
    question: Can I get the latest verified credential data a provider shared with my org?
  - id: list_provider_credential_changes_v2_providers__provider_id__changes_get
    intent: List credential changes for a provider
    question: What credential changes were reported for a provider between two dates?
  phrasing_ops: 15
  slug: axuall-providers-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Recipes API from Axuall — 1 operation(s) for recipes.
  name: Axuall Recipes API
  phrasing_intents:
  - id: list_application_requirements_v2_app_req_list_get
    intent: List invite recipe configurations
    question: Which recipe configurations can I include in an invite?
  phrasing_ops: 1
  slug: axuall-recipes-api
- baseURL: https://api.axuall.net
  baseurl_source: declared
  description: The Tasks API from Axuall — 3 operation(s) for tasks.
  name: Axuall Tasks API
  phrasing_intents:
  - id: list_task_sets_v2_task_sets_get
    intent: List task sets
    question: What task sets are available for providers to pick from?
  - id: List_Tasks_v2_tasks_get
    intent: List tasks available to assign
    question: Which tasks are open for providers to take on?
  - id: list_assigned_tasks_v2_assigned_tasks_get
    intent: List tasks assigned to a provider
    question: Which tasks has a provider been assigned?
  phrasing_ops: 3
  slug: axuall-tasks-api
artifact_total: 48
asyncapis:
- description: ''
  name: Axuall Webhooks
  slug: axuall-webhooks
common:
- group: other
  href: https://artifacts.apis.io/axuall/capabilities/axuall-capability-edges.yml
  title: Axuall Business Capability Map
  type: CapabilityMap
  url: capabilities/axuall-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/axuall/finops/axuall-finops.yml
  title: ''
  type: FinOps
  url: finops/axuall-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.readme.com/main/docs/plans-and-pricing
- group: agent
  href: https://artifacts.apis.io/axuall/agentic-access/axuall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axuall-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/axuall/plans/axuall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axuall-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axuall/rules/axuall-rules.yml
  title: ''
  type: Spectral
  url: rules/axuall-rules.yml
- group: design
  href: https://artifacts.apis.io/axuall/json-ld/axuall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axuall-context.jsonld
- group: design
  href: https://artifacts.apis.io/axuall/vocabulary/axuall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axuall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axuall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axuall/asyncapi/axuall-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/axuall-webhooks.yml
- group: design
  href: https://artifacts.apis.io/axuall/data-model/axuall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axuall-data-model.yml
- group: build
  href: https://artifacts.apis.io/axuall/cli/axuall-cli.yml
  title: ''
  type: CLI
  url: cli/axuall-cli.yml
- group: auth
  href: https://artifacts.apis.io/axuall/authentication/axuall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axuall-authentication.yml
- group: design
  href: https://artifacts.apis.io/axuall/errors/axuall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axuall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axuall/conformance/axuall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axuall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/axuall/well-known/axuall-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axuall-help-security.txt
- group: agent
  href: https://artifacts.apis.io/axuall/well-known/axuall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axuall-well-known.yml
- group: other
  href: https://artifacts.apis.io/axuall/hosts/axuall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axuall-hosts.yml
- group: other
  href: https://artifacts.apis.io/axuall/vendors/axuall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axuall-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.axuall.com/
- group: other
  title: ''
  type: Leadership
  url: https://axuall.com/about-axuall/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://axuall.com/post/whats-new
- group: auth
  href: https://artifacts.apis.io/axuall/security/axuall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axuall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axuall.com
- group: docs
  title: ''
  type: Documentation
  url: https://axuall.readme.io
- group: docs
  title: ''
  type: APIReference
  url: https://axuall.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://axuall.readme.io/docs/welcome-to-axuall
- group: operate
  title: ''
  type: Support
  url: https://help.axuall.net/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axuall.com/utility/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axuall.com/utility/termsofuse
- group: commercial
  href: https://artifacts.apis.io/axuall/terms/axuall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axuall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axuall/privacy/axuall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axuall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axuall/compliance/axuall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/axuall-compliance.yml
- group: other
  href: https://artifacts.apis.io/axuall/eligibility/axuall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axuall-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/axuall/data-license/axuall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axuall-data-license.yml
created: '2026-09-27'
description: Axuall provides a healthcare data network that empowers credentialing teams with AI‑assisted insights. Their platform integrates with enterprise systems to streamline verification of clinicians, reduce administrative workload, and improve patient access. Axuall offers solutions for exploring, confirming, and syncing credential data, targeting hospitals, health systems, and insurers.
finops:
- has_sources: true
  method: derived
  name: Axuall Finops
  primary_unit: subscription
  service_category: ''
  slug: axuall-finops
  template: false
json_schemas:
- name: AddressDeduplicationRequestSchema
  property_count: 3
  slug: axuall-address-deduplication-request-schema
- name: AddressDeduplicationStatusSchema
  property_count: 4
  slug: axuall-address-deduplication-status-schema
- name: AddressDeduplicationTaskSchema
  property_count: 1
  slug: axuall-address-deduplication-task-schema
- name: AgentChatRequestSchema
  property_count: 8
  slug: axuall-agent-chat-request-schema
- name: AuthRequest
  property_count: 4
  slug: axuall-auth-request
- name: AuthResponse
  property_count: 4
  slug: axuall-auth-response
- name: CredentialDimensionOption
  property_count: 3
  slug: axuall-credential-dimension-option
- name: MonitoringResultSet[Expirable]
  property_count: 4
  slug: axuall-monitoring-result-set-expirable
- name: MonitoringResultSet[Finding]
  property_count: 4
  slug: axuall-monitoring-result-set-finding
- name: PaginatedResultsSchema[AssignedTaskSchema]
  property_count: 2
  slug: axuall-paginated-results-schema-assigned-task-schema
- name: PaginatedResultsSchema[SubscriberGroupTaskSchema]
  property_count: 2
  slug: axuall-paginated-results-schema-subscriber-group-task-schema
- name: PaginatedResultsSchema[TaskSetSchema]
  property_count: 2
  slug: axuall-paginated-results-schema-task-set-schema
- name: ProviderFile
  property_count: 9
  slug: axuall-provider-file
- name: ProviderPrefillSchema
  property_count: 4
  slug: axuall-provider-prefill-schema
- name: ProviderPreviewSchema
  property_count: 6
  slug: axuall-provider-preview-schema
- name: ProviderProfile
  property_count: 7
  slug: axuall-provider-profile
- name: ProviderRegistrationRequestSchema
  property_count: 27
  slug: axuall-provider-registration-request-schema
- name: ProviderSearchResult
  property_count: 17
  slug: axuall-provider-search-result
- name: Response[ApplicationRequirementsSchema]
  property_count: 2
  slug: axuall-response-application-requirements-schema
- name: Response[FacilitiesSchema]
  property_count: 2
  slug: axuall-response-facilities-schema
- name: Response[SSOResponse]
  property_count: 2
  slug: axuall-response-ssoresponse
- name: Response[WalletActor]
  property_count: 2
  slug: axuall-response-wallet-actor
- name: SendInviteRequestSchema
  property_count: 21
  slug: axuall-send-invite-request-schema
jsonld:
- class_count: 120
  name: Axuall Context
  property_count: 452
  slug: axuall-context
layout: provider
modified: '2026-09-27'
name: Axuall
nav: Providers
network: true
overview: 'Axuall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Actor API, Address Deduplications API, Agent API, and 12 more. Tagged areas include Company, Healthcare, Data, Credentialing, and Artificial Intelligence.


  The Axuall catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Axuall''s developer surface includes pricing, CLI, authentication, changelog, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: Axuall Plans Pricing
  plan_count: 3
  slug: axuall-plans-pricing
- name: Axuall Price Estimates
  plan_count: 0
  slug: axuall-price-estimates
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Axuall API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 12
  slug: axuall-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 37
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 80.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axuall/axuall-2026-10-11T101402.png
security:
- kind: authentication
  name: Axuall Authentication
  slug: axuall-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Axuall Domain Security
  slug: axuall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: axuall-send-message-and-retrieve-response
  slug: axuall-send-message-and-retrieve-response
  url: https://artifacts.apis.io/axuall/skills/axuall-send-message-and-retrieve-response.md
slug: axuall
tags:
- Company
- Healthcare
- Data
- Credentialing
- Artificial Intelligence
website: https://axuall.com
---
