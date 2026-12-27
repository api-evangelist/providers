---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: LawVu Agentic Access
  operation_count: 32
  slug: lawvu-agentic-access
  summary_line: 32 operations · 12 acting
api_count: 3
apis:
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Fields API from LawVu — 5 operation(s) for fields.
  name: LawVu Fields API
  phrasing_intents:
  - id: get-v2-fields
    intent: List custom form fields
    question: Which custom fields can I add to a matter form?
  - id: get-v2-fields-fieldid-options
    intent: List options for a form field
    question: What values can a multi-option form field take?
  - id: post-v2-fields-fieldid-options
    intent: Add an option to a form field
    question: How do I add a new choice to a multi-option form field?
  - id: get-v2-fields-fieldid-options-value
    intent: Get one option of a form field
    question: What label is attached to a given form field option value?
  - id: patch-v2-fields-fieldid-options-value
    intent: Update an option on a form field
    question: Can I rename an existing choice on a form field?
  - id: delete-v2-fields-fieldid-options-value
    intent: Remove an option from a form field
    question: How do I delete a choice from a multi-option form field?
  phrasing_ops: 6
  slug: lawvu-fields-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Files API from LawVu — 9 operation(s) for files.
  name: LawVu Files API
  phrasing_intents:
  - id: get-v2-files
    intent: List files and folders
    question: How do I list all files and folders in a resource?
  - id: post-v2-files
    intent: Upload a file or create a folder
    question: How do I upload a document into a folder?
  - id: get-v2-files-fileid
    intent: Get a file or folder
    question: How do I look up one file or folder by its ID?
  - id: delete-v2-files-fileid
    intent: Delete a file or folder
    question: How do I delete a file or folder?
  - id: patch-v2-files-fileid
    intent: Rename or move a file
    question: How do I rename a file?
  - id: post-v2-files-fileid
    intent: Upload a new version of a file
    question: How do I upload a revised version of a document?
  - id: get-v2-files-fileid-content
    intent: Download a file's content
    question: How do I download the binary content of a file?
  phrasing_ops: 7
  slug: lawvu-files-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Invoices API from LawVu — 3 operation(s) for invoices.
  name: LawVu Invoices API
  phrasing_intents:
  - id: get-v1-invoices
    intent: List invoices
    question: Which invoices have been raised for a client?
  - id: patch-v1-invoices-invoiceid
    intent: Update an invoice
    question: How do I change an invoice's status or amount?
  - id: get-v1-invoices-recipients
    intent: List invoice recipients
    question: Who are the recipients of invoices?
  phrasing_ops: 3
  slug: lawvu-invoices-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Matters API from LawVu — 11 operation(s) for matters.
  name: LawVu Matters API
  phrasing_intents:
  - id: get-v2-matters
    intent: List matters
    question: How do I list all matters in my organization?
  - id: post-v2-matters
    intent: Create a matter
    question: How do I create a new matter from a matter type?
  - id: get-v2-matters-matterid
    intent: Get a matter
    question: How do I look up one matter by its ID?
  - id: patch-v2-matters-matterid
    intent: Update a matter
    question: How do I change the owner or status of an existing matter?
  - id: get-v2-matters-matterid-files-fileid
    intent: Get a file on a matter
    question: How do I get the details of one file attached to a matter?
  - id: get-v2-mattertypes
    intent: List matter types
    question: What matter types can I create?
  phrasing_ops: 6
  slug: lawvu-matters-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Teams API from LawVu — 1 operation(s) for teams.
  name: LawVu Teams API
  phrasing_intents:
  - id: get-v2-teams
    intent: List teams
    question: Which teams exist in LawVu Teams?
  - id: get-v2-teams-teamid
    intent: Get a team
    question: What details are stored for one team?
  phrasing_ops: 2
  slug: lawvu-teams-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Users API from LawVu — 2 operation(s) for users.
  name: LawVu Users API
  phrasing_intents:
  - id: get-v2-users
    intent: List users
    question: Who are the users in my LawVu account?
  - id: get-v2-users-userid
    intent: Get a user
    question: How do I look up one user by their ID?
  phrasing_ops: 2
  slug: lawvu-users-api
- baseURL: https://api.lawvu.com
  baseurl_source: declared
  description: The Contracts API from LawVu, for contracts.
  name: LawVu Contracts API
  phrasing_intents:
  - id: get-v2-contracts
    intent: List contracts
    question: Which contracts exist in my LawVu account?
  - id: post-v2-contracts
    intent: Create a contract
    question: How do I create a new contract from a contract type?
  - id: get-v2-contracts-contractid
    intent: Get a contract
    question: How do I look up one contract by its ID?
  - id: patch-v2-contracts-contractid
    intent: Update a contract
    question: How do I change the owner or expiry of an existing contract?
  - id: get-v2-contracts-contractid-files-fileid
    intent: Get a file on a contract
    question: How do I get the details of one file attached to a contract?
  - id: get-v2-contracttypes
    intent: List contract types
    question: What contract types are available to create contracts from?
  phrasing_ops: 6
  slug: lawvu-contracts-api
artifact_total: 78
asyncapis:
- description: ''
  name: Lawvu Webhooks
  slug: lawvu-webhooks
collections:
- collection_type: open
  name: LawVu Account Auth API
  slug: open-lawvu-auth-api
- collection_type: open
  name: LawVu Account Auth ContractFiles API
  slug: open-lawvu-contractfiles-api
- collection_type: open
  name: LawVu Account Auth ContractKeyDate API
  slug: open-lawvu-contractkeydate-api
- collection_type: open
  name: LawVu Account Auth Contracts API
  slug: open-lawvu-contracts-api
- collection_type: open
  name: LawVu Account Auth ContractStatusMessage API
  slug: open-lawvu-contractstatusmessage-api
- collection_type: open
  name: LawVu Account Auth ContractTemplates API
  slug: open-lawvu-contracttemplates-api
- collection_type: open
  name: LawVu Account Auth ContractUser API
  slug: open-lawvu-contractuser-api
- collection_type: open
  name: LawVu Account Auth Emails API
  slug: open-lawvu-emails-api
- collection_type: open
  name: LawVu Account Auth Features API
  slug: open-lawvu-features-api
- collection_type: open
  name: LawVu Account Auth Fields API
  slug: open-lawvu-fields-api
- collection_type: open
  name: LawVu Account Auth Files API
  slug: open-lawvu-files-api
- collection_type: open
  name: LawVu Account Auth Folders API
  slug: open-lawvu-folders-api
- collection_type: open
  name: LawVu Account Auth Invoices API
  slug: open-lawvu-invoices-api
- collection_type: open
  name: LawVu Account Auth LookupFields API
  slug: open-lawvu-lookupfields-api
- collection_type: open
  name: LawVu Account Auth MatterCategories API
  slug: open-lawvu-mattercategories-api
- collection_type: open
  name: LawVu Account Auth MatterFiles API
  slug: open-lawvu-matterfiles-api
- collection_type: open
  name: LawVu Account Auth Matters API
  slug: open-lawvu-matters-api
- collection_type: open
  name: LawVu Account Auth MattersInvoices API
  slug: open-lawvu-mattersinvoices-api
- collection_type: open
  name: LawVu Account Auth MatterStatusMessage API
  slug: open-lawvu-matterstatusmessage-api
- collection_type: open
  name: LawVu Account Auth MatterTasks API
  slug: open-lawvu-mattertasks-api
- collection_type: open
  name: LawVu Account Auth MatterTaskTemplates API
  slug: open-lawvu-mattertasktemplates-api
- collection_type: open
  name: LawVu Account Auth Organisations API
  slug: open-lawvu-organisations-api
- collection_type: open
  name: LawVu Account Auth Recents API
  slug: open-lawvu-recents-api
- collection_type: open
  name: LawVu Account Auth Teams API
  slug: open-lawvu-teams-api
- collection_type: open
  name: LawVu Account Auth Users API
  slug: open-lawvu-users-api
- collection_type: open
  name: LawVu Account Auth WebhookSubscriptions API
  slug: open-lawvu-webhooksubscriptions-api
common:
- group: operate
  href: https://artifacts.apis.io/lawvu/rate-limits/lawvu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lawvu-rate-limits.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://lawvu.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.lawvu.com/
- group: commercial
  href: https://artifacts.apis.io/lawvu/finops/lawvu-finops.yml
  title: ''
  type: FinOps
  url: finops/lawvu-finops.yml
- group: design
  href: https://artifacts.apis.io/lawvu/rules/lawvu-rules.yml
  title: ''
  type: Spectral
  url: rules/lawvu-rules.yml
- group: design
  href: https://artifacts.apis.io/lawvu/json-ld/lawvu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lawvu-context.jsonld
- group: design
  href: https://artifacts.apis.io/lawvu/vocabulary/lawvu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lawvu-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/lawvu/a2a/lawvu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lawvu-a2a.yml
- group: other
  href: https://artifacts.apis.io/lawvu/hosts/lawvu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawvu-hosts.yml
- group: build
  href: https://artifacts.apis.io/lawvu/integrations/lawvu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lawvu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lawvu/vendors/lawvu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawvu-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lawvu.com/news/
- group: commercial
  href: https://artifacts.apis.io/lawvu/plans/lawvu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawvu-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lawvu/overview
- group: other
  href: https://artifacts.apis.io/lawvu/capabilities/lawvu-capability-edges.yml
  title: LawVu Business Capability Map
  type: CapabilityMap
  url: capabilities/lawvu-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lawvu/overlays/lawvu-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lawvu-account-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://lawvu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lawvu.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.lawvu.com/new-api/lawvuapi.openapi
- group: start
  title: ''
  type: SignUp
  url: https://developer.lawvu.com/the-lawvu-api/
- group: start
  title: ''
  type: Login
  url: https://go.lawvu.com/
- group: operate
  title: ''
  type: Support
  url: https://help.lawvu.com/en/
- group: company
  title: ''
  type: Blog
  url: https://lawvu.com/articles/
- group: commercial
  title: ''
  type: Pricing
  url: https://lawvu.com/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawvu.com/website-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawvu.com/trust-center/privacy/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LawVu
- group: auth
  href: https://artifacts.apis.io/lawvu/authentication/lawvu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lawvu-authentication.yml
- group: design
  href: https://artifacts.apis.io/lawvu/conventions/lawvu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lawvu-conventions.yml
- group: design
  href: https://artifacts.apis.io/lawvu/errors/lawvu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lawvu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lawvu/lifecycle/lawvu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lawvu-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://lawvu.com/lawvu-system-status/
- group: operate
  title: ''
  type: Deprecation
  url: https://api-docs.lawvu.com/docs/v2-endpoints-faq
- group: operate
  href: https://artifacts.apis.io/lawvu/changelog/lawvu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lawvu-changelog.yml
- group: design
  href: https://artifacts.apis.io/lawvu/asyncapi/lawvu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lawvu-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lawvu/mcp/lawvu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawvu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lawvu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/lawvu/sandbox/lawvu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lawvu-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lawvu/data-model/lawvu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lawvu-data-model.yml
- group: design
  href: https://artifacts.apis.io/lawvu/conformance/lawvu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawvu-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://lawvu.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/lawvu/security/lawvu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lawvu-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://lawvu.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lawvu/security/lawvu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lawvu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lawvu/security/lawvu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawvu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lawvu/well-known/lawvu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lawvu-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lawvu/well-known/lawvu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lawvu-security.txt
- group: agent
  href: https://artifacts.apis.io/lawvu/llms/lawvu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawvu-llms.txt
- group: agent
  href: https://artifacts.apis.io/lawvu/agentic-access/lawvu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lawvu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lawvu/terms/lawvu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lawvu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lawvu/privacy/lawvu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lawvu-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lawvu/deprecation/lawvu-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lawvu-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/lawvu/compliance/lawvu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lawvu-compliance.yml
- group: other
  href: https://artifacts.apis.io/lawvu/eligibility/lawvu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lawvu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lawvu/data-license/lawvu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lawvu-data-license.yml
created: '2026-07-17'
description: LawVu is a New Zealand-founded legal technology company whose LegalOS is a connected workspace for corporate in-house legal teams, bringing matter management, contract lifecycle management, legal request intake, spend management and e-billing, document management, reporting and embedded AI into a single platform. LawVu publishes a public REST developer platform — a v2 API covering matters, contracts, fields and files, and a set of legacy v1 product APIs covering accounts, users, organisations, email threads, invoices and webhook subscriptions — secured with OAuth 2.0 authorization code, documented with OpenAPI 3.0.1, returning RFC 9457 problem details, and filtered and paged with a subset of OData. It also ships a first-party MCP server for connecting AI assistants to the LegalOS, a Microsoft Power Platform connector, and a Workato connector. LawVu is backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: LawVu Finops
  primary_unit: ''
  service_category: ''
  slug: lawvu-finops
  template: true
image: https://lawvu.com/wp-content/uploads/2023/09/cropped-fav-icon-192x192.png
json_schemas:
- name: BillingRecipient
  property_count: 10
  slug: lawvu-billing-recipient
- name: Contract
  property_count: 12
  slug: lawvu-contract
- name: ContractTypeCollectionResponse
  property_count: 1
  slug: lawvu-contract-type-collection-response
- name: CreateContract
  property_count: 9
  slug: lawvu-create-contract
- name: CreateFieldOption
  property_count: 2
  slug: lawvu-create-field-option
- name: CreateFolder
  property_count: 3
  slug: lawvu-create-folder
- name: CreateMatter
  property_count: 8
  slug: lawvu-create-matter
- name: CreatedContract
  property_count: 1
  slug: lawvu-created-contract
- name: CreatedFieldOption
  property_count: 1
  slug: lawvu-created-field-option
- name: CreatedMatter
  property_count: 1
  slug: lawvu-created-matter
- name: FieldCollectionResponse
  property_count: 1
  slug: lawvu-field-collection-response
- name: FieldOptionCollectionResponse
  property_count: 1
  slug: lawvu-field-option-collection-response
- name: FieldOption
  property_count: 3
  slug: lawvu-field-option
- name: FileCollectionResponse
  property_count: 1
  slug: lawvu-file-collection-response
- name: File
  property_count: 12
  slug: lawvu-file
- name: InvoiceDataSourceResult
  property_count: 2
  slug: lawvu-invoice-data-source-result
- name: Matter
  property_count: 12
  slug: lawvu-matter
- name: MatterTypeCollectionResponse
  property_count: 1
  slug: lawvu-matter-type-collection-response
- name: OperationArray
  property_count: 0
  slug: lawvu-operation-array
- name: TeamCollectionResponse
  property_count: 1
  slug: lawvu-team-collection-response
- name: Team
  property_count: 5
  slug: lawvu-team
- name: UpdateContract
  property_count: 8
  slug: lawvu-update-contract
- name: UpdateFieldOption
  property_count: 2
  slug: lawvu-update-field-option
- name: UpdateFile
  property_count: 2
  slug: lawvu-update-file
- name: UpdateMatter
  property_count: 8
  slug: lawvu-update-matter
- name: UploadFileForm
  property_count: 4
  slug: lawvu-upload-file-form
- name: UploadedFile
  property_count: 1
  slug: lawvu-uploaded-file
- name: UserCollectionResponse
  property_count: 1
  slug: lawvu-user-collection-response
- name: User
  property_count: 13
  slug: lawvu-user
jsonld:
- class_count: 62
  name: Lawvu Context
  property_count: 92
  slug: lawvu-context
layout: provider
mcp_servers:
- description: Remote MCP server at lawvu.com.
  name: LawVu MCP Server
  slug: lawvu-mcp-yml
modified: '2026-07-19'
name: LawVu
nav: Providers
network: true
overview: 'LawVu publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Fields API, Files API, Invoices API, and 4 more. Tagged areas include Company, Legal, Legal Tech, Legal Operations, and Contract Lifecycle Management.


  The LawVu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LawVu''s developer surface includes getting-started guide, documentation, API reference, signup flow, support, engineering blog, pricing, and 48 more developer resources.'
plans:
- name: LawVu Plans Pricing
  plan_count: 3
  slug: lawvu-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: LawVu Rate Limits
  slug: lawvu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LawVu API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 6
  slug: lawvu-rules
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.91
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 77.9
    developer_ergonomics: 58.6
    discoverability: 81.7
    operational_transparency: 85.7
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lawvu/lawvu-2026-07-25T224645.png
security:
- kind: authentication
  name: LawVu Authentication
  slug: lawvu-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: LawVu Domain Security
  slug: lawvu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LawVu Vulnerability Disclosure
  slug: lawvu-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LawVu Trust Center
  slug: lawvu-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: move-a-lawvu-contract-through-its-lifecycle
  slug: lawvu-contract-lifecycle
  url: https://artifacts.apis.io/lawvu/skills/lawvu-contract-lifecycle.md
- name: create-and-track-a-lawvu-matter
  slug: lawvu-create-and-track-matter
  url: https://artifacts.apis.io/lawvu/skills/lawvu-create-and-track-matter.md
- name: manage-lawvu-custom-fields-and-their-options
  slug: lawvu-manage-fields-and-options
  url: https://artifacts.apis.io/lawvu/skills/lawvu-manage-fields-and-options.md
- name: subscribe-to-lawvu-events
  slug: lawvu-subscribe-to-events
  url: https://artifacts.apis.io/lawvu/skills/lawvu-subscribe-to-events.md
slug: lawvu
tags:
- Company
- Legal
- Legal Tech
- Legal Operations
- Contract Lifecycle Management
- Matter Management
- Document Management
- Spend Management
- Software-as-a-Service
- Workflows
website: https://lawvu.com/
---
