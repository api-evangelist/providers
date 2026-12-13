---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 88
  human_in_the_loop: 0
  name: Fixture Agentic Access
  operation_count: 148
  slug: fixture-agentic-access
  summary_line: 148 operations · 88 acting
api_count: 2
apis:
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete company records.
  name: Fixture Accounts API
  slug: fixture-accounts-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List and ingest CRM Activity records.
  name: Fixture Activities API
  slug: fixture-activities-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete person records.
  name: Fixture Contacts API
  slug: fixture-contacts-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete Deal records.
  name: Fixture Deals API
  slug: fixture-deals-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Fixture API API from Fixture — 1 operation(s) for fixture api.
  name: Fixture API
  slug: fixture-fixture-api-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and convert Leads.
  name: Fixture Leads API
  slug: fixture-leads-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create Notes linked to CRM entities.
  name: Fixture Notes API
  slug: fixture-notes-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List Pipelines and inspect their nested stages.
  name: Fixture Pipelines API
  slug: fixture-pipelines-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List Task status definitions available to the current organization.
  name: Fixture Task Statuses API
  slug: fixture-task-statuses-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete Tasks.
  name: Fixture Tasks API
  slug: fixture-tasks-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Users API from Fixture — 1 operation(s) for users.
  name: Fixture Users API
  slug: fixture-users-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Fixture — 8 operation(s) for custom fields.
  name: Fixture Custom Fields API
  slug: fixture-custom-fields-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Lead Lists API from Fixture — 3 operation(s) for lead lists.
  name: Fixture Lead Lists API
  slug: fixture-lead-lists-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Describe and synchronously query authorized Semantic Query datasets.
  name: Fixture Reporting API
  slug: fixture-reporting-api
- baseURL: https://beta-api.fixture.app
  baseurl_source: declared
  description: The Event Subscriptions API from Fixture, for event subscriptions.
  name: Fixture Event Subscriptions API
  slug: fixture-event-subscriptions-api
artifact_total: 92
asyncapis:
- description: ''
  name: Fixture Webhooks
  slug: fixture-webhooks
collections:
- collection_type: open
  name: Fixture Accounts API
  slug: open-fixture-accounts-api
- collection_type: open
  name: Fixture Accounts Activities API
  slug: open-fixture-activities-api
- collection_type: open
  name: Fixture Accounts Contacts API
  slug: open-fixture-contacts-api
- collection_type: open
  name: Fixture Accounts Deals API
  slug: open-fixture-deals-api
- collection_type: open
  name: Fixture Accounts Fixture API API
  slug: open-fixture-fixture-api-api
- collection_type: open
  name: Fixture Accounts Leads API
  slug: open-fixture-leads-api
- collection_type: open
  name: Fixture Accounts Notes API
  slug: open-fixture-notes-api
- collection_type: open
  name: Fixture Accounts Pipelines API
  slug: open-fixture-pipelines-api
- collection_type: open
  name: Fixture Accounts Task Statuses API
  slug: open-fixture-task-statuses-api
- collection_type: open
  name: Fixture Accounts Tasks API
  slug: open-fixture-tasks-api
- collection_type: open
  name: Fixture Accounts Users API
  slug: open-fixture-users-api
common:
- group: operate
  href: https://artifacts.apis.io/fixture/lifecycle/fixture-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fixture-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/fixture/agentic-access/fixture-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixture-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fixture/rate-limits/fixture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fixture-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fixture/rules/fixture-rules.yml
  title: ''
  type: Spectral
  url: rules/fixture-rules.yml
- group: design
  href: https://artifacts.apis.io/fixture/json-ld/fixture-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixture-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixture/vocabulary/fixture-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixture-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fixture/asyncapi/fixture-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fixture-webhooks.yml
- group: other
  href: https://artifacts.apis.io/fixture/hosts/fixture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixture-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixture/vendors/fixture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixture-vendors.yml
- group: build
  href: https://artifacts.apis.io/fixture/packages/fixture-packages.yml
  title: ''
  type: SDKs
  url: packages/fixture-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fixture.ai/whats-new
- group: other
  href: https://artifacts.apis.io/fixture/capabilities/fixture-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fixture-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fixture/overlays/fixture-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fixture-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/fixture/security/fixture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixture.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fixture.app/docs
- group: docs
  title: ''
  type: Documentation
  url: https://fixture.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fixture.app/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://fixture.app/docs/getting-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://beta.fixture.app
- group: start
  title: ''
  type: SignUp
  url: https://fixture.app/beta
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fixture.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixture.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixture.app/privacy
- group: operate
  title: ''
  type: RateLimits
  url: https://fixture.app/docs/api-reference/rate-limiting
- group: design
  title: ''
  type: ErrorCodes
  url: https://fixture.app/docs/api-reference/errors
- group: design
  href: https://artifacts.apis.io/fixture/conventions/fixture-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixture-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixture/conventions/fixture-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixture-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixture/errors/fixture-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixture-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixture/lifecycle/fixture-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixture-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fixture/authentication/fixture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixture-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fixture/mcp/fixture-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixture-mcp.yml
- group: build
  href: https://artifacts.apis.io/fixture/cli/fixture-cli.yml
  title: ''
  type: CLI
  url: cli/fixture-cli.yml
- group: design
  href: https://artifacts.apis.io/fixture/data-model/fixture-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixture-data-model.yml
- group: design
  href: https://artifacts.apis.io/fixture/conformance/fixture-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixture-conformance.yml
- group: build
  href: https://artifacts.apis.io/fixture/packages/fixture-packages.yml
  title: ''
  type: Packages
  url: packages/fixture-packages.yml
- group: agent
  href: https://artifacts.apis.io/fixture/well-known/fixture-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixture-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fixture/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fixture/terms/fixture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fixture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fixture/privacy/fixture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fixture-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fixture/eligibility/fixture-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fixture-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fixture/ai-preferences/fixture-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fixture-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fixture/data-license/fixture-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fixture-data-license.yml
created: '2026-07-17'
description: Fixture is an AI-native CRM built for startups, backed by Y Combinator (Winter 2026 batch). Fixture aggregates every customer interaction — email, calendar, Slack and Slack Connect, meeting notes from Granola, Notion and Circleback, and Stripe billing events — into a single structured activity graph across Accounts, Contacts, Deals, Leads, Tasks and Notes, then uses agents to surface next actions and keep records current without manual data entry. The whole system is programmable — Fixture publishes a documented REST v1 API with a generated OpenAPI 3.1 description, a hosted remote MCP server with OAuth 2.1 and dynamic client registration, and a first-party agent-oriented CLI, so humans and agents work against the same surface.
image: https://fixture.app/logo-for-black.svg
json_schemas:
- name: BulkCreatePayload
  property_count: 4
  slug: fixture-bulk-create-payload
- name: CreateAccountRequest
  property_count: 15
  slug: fixture-create-account-request
- name: CreateContactRequest
  property_count: 10
  slug: fixture-create-contact-request
- name: CreateCustomFieldRequest
  property_count: 10
  slug: fixture-create-custom-field-request
- name: CustomFieldConversionPreviewResponse
  property_count: 1
  slug: fixture-custom-field-conversion-preview-response
- name: CustomFieldListPayload
  property_count: 6
  slug: fixture-custom-field-list-payload
- name: ExternalReportingCatalogPayload
  property_count: 10
  slug: fixture-external-reporting-catalog-payload
- name: ExternalReportingQueryRequest
  property_count: 2
  slug: fixture-external-reporting-query-request
- name: ExternalReportingResultPayload
  property_count: 10
  slug: fixture-external-reporting-result-payload
- name: SaveCustomFieldConversionMappingRequest
  property_count: 4
  slug: fixture-save-custom-field-conversion-mapping-request
- name: SaveCustomFieldLayoutRequest
  property_count: 3
  slug: fixture-save-custom-field-layout-request
- name: UpdateAccountRequest
  property_count: 16
  slug: fixture-update-account-request
- name: UpdateContactRequest
  property_count: 11
  slug: fixture-update-contact-request
- name: UpdateCustomFieldRequest
  property_count: 5
  slug: fixture-update-custom-field-request
- name: UpdateDealContactsRequest
  property_count: 2
  slug: fixture-update-deal-contacts-request
- name: UpdateNoteRequest
  property_count: 1
  slug: fixture-update-note-request
- name: V1AccountDeletePayload
  property_count: 2
  slug: fixture-v1-account-delete-payload
- name: V1AccountDetailResponsePayload
  property_count: 1
  slug: fixture-v1-account-detail-response-payload
- name: V1AccountListPayload
  property_count: 2
  slug: fixture-v1-account-list-payload
- name: V1ActivityDetailResponsePayload
  property_count: 1
  slug: fixture-v1-activity-detail-response-payload
- name: V1ActivityListPayload
  property_count: 2
  slug: fixture-v1-activity-list-payload
- name: V1ContactDeletePayload
  property_count: 2
  slug: fixture-v1-contact-delete-payload
- name: V1ContactDetailResponsePayload
  property_count: 1
  slug: fixture-v1-contact-detail-response-payload
- name: V1ContactListPayload
  property_count: 2
  slug: fixture-v1-contact-list-payload
- name: V1ConvertLeadRequest
  property_count: 17
  slug: fixture-v1-convert-lead-request
- name: V1CreateActivityRequest
  property_count: 8
  slug: fixture-v1-create-activity-request
- name: V1CreateDealRequest
  property_count: 10
  slug: fixture-v1-create-deal-request
- name: V1CreateLeadRequest
  property_count: 27
  slug: fixture-v1-create-lead-request
- name: V1CreateNoteRequest
  property_count: 4
  slug: fixture-v1-create-note-request
- name: V1CreateTaskRequest
  property_count: 8
  slug: fixture-v1-create-task-request
- name: V1DealContactAssociationsResponsePayload
  property_count: 1
  slug: fixture-v1-deal-contact-associations-response-payload
- name: V1DealListPayload
  property_count: 2
  slug: fixture-v1-deal-list-payload
- name: V1LeadListLeadsRequest
  property_count: 1
  slug: fixture-v1-lead-list-leads-request
- name: V1LeadListMembershipRequest
  property_count: 1
  slug: fixture-v1-lead-list-membership-request
- name: V1LeadListPayload
  property_count: 2
  slug: fixture-v1-lead-list-payload
- name: V1NoteCreateResponsePayload
  property_count: 1
  slug: fixture-v1-note-create-response-payload
- name: V1NoteDeletePayload
  property_count: 2
  slug: fixture-v1-note-delete-payload
- name: V1PipelineDetailResponsePayload
  property_count: 1
  slug: fixture-v1-pipeline-detail-response-payload
- name: V1PipelineListPayload
  property_count: 2
  slug: fixture-v1-pipeline-list-payload
- name: V1ProspectListCollectionPayload
  property_count: 2
  slug: fixture-v1-prospect-list-collection-payload
- name: V1ProspectListDeletePayload
  property_count: 2
  slug: fixture-v1-prospect-list-delete-payload
- name: V1ProspectListDetailResponsePayload
  property_count: 1
  slug: fixture-v1-prospect-list-detail-response-payload
- name: V1ProspectListLeadsMutationPayload
  property_count: 2
  slug: fixture-v1-prospect-list-leads-mutation-payload
- name: V1RootPayload
  property_count: 2
  slug: fixture-v1-root-payload
- name: V1TaskDeletePayload
  property_count: 2
  slug: fixture-v1-task-delete-payload
- name: V1TaskDetailResponsePayload
  property_count: 1
  slug: fixture-v1-task-detail-response-payload
- name: V1TaskListPayload
  property_count: 2
  slug: fixture-v1-task-list-payload
- name: V1TaskStatusListPayload
  property_count: 1
  slug: fixture-v1-task-status-list-payload
- name: V1UpdateDealRequest
  property_count: 9
  slug: fixture-v1-update-deal-request
- name: V1UpdateLeadListRequest
  property_count: 2
  slug: fixture-v1-update-lead-list-request
- name: V1UpdateLeadRequest
  property_count: 27
  slug: fixture-v1-update-lead-request
- name: V1UpdateTaskRequest
  property_count: 8
  slug: fixture-v1-update-task-request
- name: V1UserListPayload
  property_count: 2
  slug: fixture-v1-user-list-payload
jsonld:
- class_count: 120
  name: Fixture Context
  property_count: 197
  slug: fixture-context
layout: provider
mcp_servers:
- description: Remote MCP server at beta-api.fixture.app over HTTP.
  name: Fixture MCP
  slug: fixture-mcp
modified: '2026-09-16'
name: Fixture
nav: Providers
network: true
overview: 'Fixture publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Activities API, Contacts API, and 12 more. Tagged areas include Company, CRM, Sales, B2B, and Artificial Intelligence.


  The Fixture catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fixture''s developer surface includes changelog, documentation, API reference, getting-started guide, signup flow, authentication, CLI, and 36 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 1
  name: Fixture Rate Limits
  slug: fixture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Fixture API Rules
  rule_count: 70
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 11
  slug: fixture-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 61.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.13
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.2
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 87.8
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.3
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/fixture/fixture-2026-07-25T214655.png
security:
- kind: authentication
  name: Fixture Authentication
  slug: fixture-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Fixture Domain Security
  slug: fixture-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: fixture-contact-sync-with-merge-handling
  slug: fixture-contact-sync-with-merge-handling
- name: fixture-deal-pipeline-management
  slug: fixture-deal-pipeline-management
- name: fixture-idempotent-activity-ingestion
  slug: fixture-idempotent-activity-ingestion
- name: fixture-lead-intake-and-conversion
  slug: fixture-lead-intake-and-conversion
- name: fixture-task-triage
  slug: fixture-task-triage
slug: fixture
tags:
- Company
- CRM
- Sales
- B2B
- Artificial Intelligence
- Agents
- MCP
website: https://fixture.app
---
