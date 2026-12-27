---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Actions API from WorkSpan — 2 operation(s) for actions.
  name: WorkSpan Actions API
  phrasing_intents:
  - id: getMarketplaceActionById
    intent: Check a marketplace action's status
    question: Has my AWS offer withdrawal action finished yet?
  - id: createMarketplaceAction
    intent: Withdraw a marketplace offer
    question: Can I withdraw an AWS, Azure or GCP marketplace offer through WorkSpan?
  phrasing_ops: 2
  slug: workspan-actions-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Audit API from WorkSpan — 1 operation(s) for audit.
  name: WorkSpan Audit API
  phrasing_intents:
  - id: audit_object
    intent: Supply audit information for a WorkSpan object
    question: How do I add audit information to a WorkSpan object?
  phrasing_ops: 1
  slug: workspan-audit-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Authorize API from WorkSpan — 1 operation(s) for authorize.
  name: WorkSpan Authorize API
  phrasing_intents:
  - id: get-authorize
    intent: Get an authorization code for the client credentials grant
    question: How do I get an authorization code for my client credentials grant?
  phrasing_ops: 1
  slug: workspan-authorize-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Bulkload Opportunity API from WorkSpan — 1 operation(s) for bulkload opportunity.
  name: WorkSpan Bulkload Opportunity API
  phrasing_intents:
  - id: bulkload_opportunities
    intent: Bulk load opportunities into WorkSpan
    question: How do I load a batch of opportunities into WorkSpan?
  phrasing_ops: 1
  slug: workspan-bulkload-opportunity-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Chart Data API from WorkSpan — 1 operation(s) for chart data.
  name: WorkSpan Chart Data API
  phrasing_intents:
  - id: getChartData
    intent: Get real-time chart data for a report
    question: Can I pull live chart data for a report?
  phrasing_ops: 1
  slug: workspan-chart-data-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Chart Metadata API from WorkSpan — 1 operation(s) for chart metadata.
  name: WorkSpan Chart Metadata API
  phrasing_intents:
  - id: getChartMetaData
    intent: Get real-time chart metadata for a report
    question: What chart metadata does a report currently have?
  phrasing_ops: 1
  slug: workspan-chart-metadata-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Check Attribute API from WorkSpan — 1 operation(s) for check attribute.
  name: WorkSpan Check Attribute API
  phrasing_intents:
  - id: check-attribute
    intent: Check a user's attribute values
    question: How do I verify the values of a user's attributes?
  phrasing_ops: 1
  slug: workspan-check-attribute-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Cosell API from WorkSpan — 5 operation(s) for cosell.
  name: WorkSpan Cosell API
  phrasing_intents:
  - id: co-sell-action
    intent: Send a co-sell action
    question: How do I send a co-sell action to a partner?
  - id: co-sell-count-aws-partner
    intent: Count co-sell AWS partners
    question: How many AWS partners are enrolled in co-sell?
  - id: co-sell-list-aws-partner
    intent: List co-sell AWS partners
    question: Which AWS partners are enrolled in co-sell?
  - id: cosell-opportunity-crm-validate
    intent: Validate a co-sell opportunity against CRM
    question: How do I check that a co-sell opportunity matches the CRM record?
  - id: test-dummy-api
    intent: Test the co-sell demo endpoint
    question: Is there a dummy endpoint for testing co-sell actions?
  phrasing_ops: 5
  slug: workspan-cosell-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Crm Inbound API from WorkSpan — 1 operation(s) for crm inbound.
  name: WorkSpan Crm Inbound API
  phrasing_intents:
  - id: inbound
    intent: Load CRM data into WorkSpan
    question: How do I send customer data from my CRM into WorkSpan?
  phrasing_ops: 1
  slug: workspan-crm-inbound-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Crm Inbound V2 API from WorkSpan — 1 operation(s) for crm inbound v2.
  name: WorkSpan Crm Inbound V2 API
  phrasing_intents:
  - id: inbound_v2
    intent: Load an AWS Marketplace authorization into WorkSpan
    question: How do I load an AWS Marketplace authorization into WorkSpan from my CRM integration?
  phrasing_ops: 1
  slug: workspan-crm-inbound-v2-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Data API from WorkSpan — 1 operation(s) for data.
  name: WorkSpan Data API
  phrasing_intents:
  - id: getReportData
    intent: Get real-time report data
    question: Can I pull live data for a report without preparing it first?
  phrasing_ops: 1
  slug: workspan-data-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Data Schema API from WorkSpan — 1 operation(s) for data schema.
  name: WorkSpan Data Schema API
  phrasing_intents:
  - id: getReportDataSchema
    intent: Get the data schema of a report
    question: What columns and data types does a report's data have?
  phrasing_ops: 1
  slug: workspan-data-schema-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Export Report API from WorkSpan — 1 operation(s) for export report.
  name: WorkSpan Export Report API
  phrasing_intents:
  - id: marketplace_report_export
    intent: Export marketplace report data
    question: Can I get real-time report data for AWS, Azure or Google Cloud marketplace usage?
  phrasing_ops: 1
  slug: workspan-export-report-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The External Id API from WorkSpan — 1 operation(s) for external id.
  name: WorkSpan External Id API
  phrasing_intents:
  - id: update_external_id
    intent: Connect an external ID to a WorkSpan object
    question: How do I link an external ID to a WorkSpan object?
  - id: get_external_id
    intent: Look up an external ID for a WorkSpan object
    question: What external ID is assigned to a WorkSpan object?
  phrasing_ops: 2
  slug: workspan-external-id-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The List API from WorkSpan — 1 operation(s) for list.
  name: WorkSpan List API
  phrasing_intents:
  - id: getReports
    intent: List exportable reports
    question: Which reports can I export?
  phrasing_ops: 1
  slug: workspan-list-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Lists API from WorkSpan — 1 operation(s) for lists.
  name: WorkSpan Lists API
  phrasing_intents:
  - id: get-lists-aws_solutions-items
    intent: List AWS Solutions
    question: What AWS solutions are available for my company?
  phrasing_ops: 1
  slug: workspan-lists-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Metadata API from WorkSpan — 6 operation(s) for metadata.
  name: WorkSpan Metadata API
  phrasing_intents:
  - id: co-sell-picklist
    intent: Get co-sell picklist values
    question: What values can I pick for co-sell fields for a partner?
  - id: GetEventList
    intent: List event types
    question: Which event types can I subscribe to?
  - id: GetIntegrationList
    intent: List integrations
    question: Which integrations are available?
  - id: GetEventSchema
    intent: Get an event's schema
    question: What fields does a given event type contain?
  - id: GetObjectEventSchema
    intent: Get an object event's schema
    question: What fields does an object event integration contain?
  - id: getReportMetadata
    intent: Get a report's metadata
    question: What metadata is stored for a report?
  phrasing_ops: 6
  slug: workspan-metadata-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Status API from WorkSpan — 1 operation(s) for status.
  name: WorkSpan Status API
  phrasing_intents:
  - id: status
    intent: Check an integration execution's status
    question: Has my integration execution finished?
  phrasing_ops: 1
  slug: workspan-status-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Subscriber API from WorkSpan — 2 operation(s) for subscriber.
  name: WorkSpan Subscriber API
  phrasing_intents:
  - id: DeleteSubscriber
    intent: Unregister a webhook subscriber
    question: How do I stop receiving webhook notifications by unregistering a subscriber?
  - id: ReadSubscriber
    intent: Get a webhook subscriber
    question: What details are stored for a webhook subscriber?
  - id: ListSubscribers
    intent: List webhook subscribers
    question: Which webhooks are currently registered?
  - id: WebhookRegistration
    intent: Subscribe to object update notifications
    question: How do I start receiving webhook notifications when objects change?
  phrasing_ops: 4
  slug: workspan-subscriber-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Token API from WorkSpan — 1 operation(s) for token.
  name: WorkSpan Token API
  phrasing_intents:
  - id: delete-token
    intent: Invalidate an access token
    question: How do I revoke an access token I no longer need?
  - id: post-token
    intent: Request an access token
    question: How do I get an access token for the WorkSpan API?
  phrasing_ops: 2
  slug: workspan-token-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Upload Partner Account API from WorkSpan — 1 operation(s) for upload partner account.
  name: WorkSpan Upload Partner Account API
  phrasing_intents:
  - id: uploadPartnerAccount
    intent: Bulk load partner accounts
    question: How do I load a batch of partner accounts into WorkSpan?
  phrasing_ops: 1
  slug: workspan-upload-partner-account-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Usage API from WorkSpan — 1 operation(s) for usage.
  name: WorkSpan Usage API
  phrasing_intents:
  - id: getMarketplaceUsageStatus
    intent: Check a marketplace usage upload
    question: Has my marketplace usage upload finished?
  phrasing_ops: 1
  slug: workspan-usage-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Usage Upload API from WorkSpan — 1 operation(s) for usage upload.
  name: WorkSpan Usage Upload API
  phrasing_intents:
  - id: uploadMarketplaceUsage
    intent: Upload marketplace usage data
    question: How do I send usage data for an AWS, Azure or Google Cloud marketplace integration?
  phrasing_ops: 1
  slug: workspan-usage-upload-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Users API from WorkSpan — 2 operation(s) for users.
  name: WorkSpan Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user if no duplicate email exists
    question: How do I add a new user to WorkSpan?
  - id: searchViaGet
    intent: Find users matching a filter
    question: How do I find a user by email address?
  - id: getUser
    intent: Get a user by id
    question: How do I look up a user's details from their id?
  - id: updateUser
    intent: Update or suspend a user
    question: How do I suspend an existing user?
  phrasing_ops: 4
  slug: workspan-users-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The View API from WorkSpan — 4 operation(s) for view.
  name: WorkSpan View API
  phrasing_intents:
  - id: getReportViewData
    intent: Get paginated data from a report view
    question: How do I page through the data of a report view I already created?
  - id: getReportViewMetadata
    intent: Get metadata of a report view
    question: What metadata is stored for a report view?
  - id: checkReportViewStatus
    intent: Check the status of a report view
    question: Has my report view finished being created?
  - id: prepareExport
    intent: Create a report view for data consistency
    question: How do I export a large report with guaranteed data consistency?
  phrasing_ops: 4
  slug: workspan-view-api
- baseURL: https://api-sandbox.workspan.com/oauth
  baseurl_source: declared
  description: The Bulk Load API from WorkSpan — 2 operation(s) for bulk load.
  name: WorkSpan Bulk Load API
  phrasing_intents:
  - id: bulkload
    intent: Bulk load objects into WorkSpan
    question: How do I bulk load account data into WorkSpan from a file?
  - id: upload_url
    intent: Get a signed URL for a bulk load file
    question: Where do I upload a bulk load file before sending it to WorkSpan?
  phrasing_ops: 2
  slug: workspan-bulk-load-api
artifact_total: 60
asyncapis:
- description: ''
  name: Workspan Webhooks
  slug: workspan-webhooks
collections:
- collection_type: open
  name: Authentication Actions API
  slug: open-workspan-actions-api
- collection_type: open
  name: Authentication Actions Audit API
  slug: open-workspan-audit-api
- collection_type: open
  name: Authentication Actions Authorize API
  slug: open-workspan-authorize-api
- collection_type: open
  name: Authentication Actions Bulkload API
  slug: open-workspan-bulkload-api
- collection_type: open
  name: Authentication Actions Bulkload Opportunity API
  slug: open-workspan-bulkload-opportunity-api
- collection_type: open
  name: Authentication Actions Chart Data API
  slug: open-workspan-chart-data-api
- collection_type: open
  name: Authentication Actions Chart Metadata API
  slug: open-workspan-chart-metadata-api
- collection_type: open
  name: Authentication Actions Check Attribute API
  slug: open-workspan-check-attribute-api
- collection_type: open
  name: Authentication Actions Cosell API
  slug: open-workspan-cosell-api
- collection_type: open
  name: Authentication Actions Crm Inbound API
  slug: open-workspan-crm-inbound-api
- collection_type: open
  name: Authentication Actions Crm Inbound V2 API
  slug: open-workspan-crm-inbound-v2-api
- collection_type: open
  name: Authentication Actions Data API
  slug: open-workspan-data-api
- collection_type: open
  name: Authentication Actions Data Schema API
  slug: open-workspan-data-schema-api
- collection_type: open
  name: Authentication Actions Export Report API
  slug: open-workspan-export-report-api
- collection_type: open
  name: Authentication Actions External Id API
  slug: open-workspan-external-id-api
- collection_type: open
  name: Authentication Actions List API
  slug: open-workspan-list-api
- collection_type: open
  name: Authentication Actions Lists API
  slug: open-workspan-lists-api
- collection_type: open
  name: Authentication Actions Metadata API
  slug: open-workspan-metadata-api
- collection_type: open
  name: Authentication Actions Status API
  slug: open-workspan-status-api
- collection_type: open
  name: Authentication Actions Subscriber API
  slug: open-workspan-subscriber-api
- collection_type: open
  name: Authentication Actions Token API
  slug: open-workspan-token-api
- collection_type: open
  name: Authentication Actions Upload Partner Account API
  slug: open-workspan-upload-partner-account-api
- collection_type: open
  name: Authentication Actions Usage API
  slug: open-workspan-usage-api
- collection_type: open
  name: Authentication Actions Usage Upload API
  slug: open-workspan-usage-upload-api
- collection_type: open
  name: Authentication Actions Users API
  slug: open-workspan-users-api
- collection_type: open
  name: Authentication Actions View API
  slug: open-workspan-view-api
common:
- group: other
  href: https://artifacts.apis.io/workspan/capabilities/workspan-capability-edges.yml
  title: WorkSpan Business Capability Map
  type: CapabilityMap
  url: capabilities/workspan-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/workspan/overlays/workspan-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workspan-authentication-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.workspan.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.workspan.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.workspan.com/apis
- group: docs
  title: ''
  type: Documentation
  url: https://support.workspan.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://support.workspan.com/hc/en-us/categories/360001518393-Getting-Started-with-WorkSpan
- group: operate
  title: ''
  type: Support
  url: https://support.workspan.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.workspan.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://developer.workspan.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.workspan.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workspan.com/legal/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workspan.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workspaninc
- group: operate
  title: ''
  type: ContactUs
  url: https://www.workspan.com/company/contact
- group: auth
  href: https://artifacts.apis.io/workspan/authentication/workspan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workspan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workspan/security/workspan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workspan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workspan/security/workspan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workspan-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workspan.com/platform/security
- group: design
  href: https://artifacts.apis.io/workspan/conformance/workspan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workspan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workspan/well-known/workspan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workspan-well-known.yml
- group: agent
  href: https://artifacts.apis.io/workspan/mcp/workspan-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workspan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workspan/llms/workspan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workspan-llms.txt
- group: design
  href: https://artifacts.apis.io/workspan/errors/workspan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workspan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workspan/lifecycle/workspan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workspan-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/workspan/sandbox/workspan-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workspan-sandbox.yml
- group: design
  href: https://artifacts.apis.io/workspan/conventions/workspan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workspan-conventions.yml
- group: design
  href: https://artifacts.apis.io/workspan/data-model/workspan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workspan-data-model.yml
- group: design
  href: https://artifacts.apis.io/workspan/asyncapi/workspan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workspan-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/workspan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/workspan/compliance/workspan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workspan-compliance.yml
created: '2026-07-17'
description: WorkSpan is an ecosystem business management platform that helps companies run co-sell, marketplace, and channel partnerships with cloud hyperscalers such as AWS, Microsoft, and Google Cloud. Its public APIs, published on an Azure API Management developer portal, cover OAuth 2.0 authentication, co-sell actions and CRM opportunity validation, bulk data loading, webhook event subscriptions, cloud marketplace offers and usage reporting, report data access, and SCIM 2.0 user provisioning.
image: https://cdn.prod.website-files.com/6865a78843894cb2dbe5e6ad/69ce55e179374acfada1040a_workspan%20symbol.svg
layout: provider
modified: '2026-07-21'
name: WorkSpan
nav: Providers
network: true
overview: 'WorkSpan publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Actions API, Audit API, Authorize API, and 23 more. Tagged areas include Co-Sell, Partnerships, Ecosystem, Cloud Marketplaces, and Sales.


  The WorkSpan catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WorkSpan''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, signup flow, authentication, and 24 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: WorkSpan API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 9
  slug: workspan-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.53
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/workspan/workspan-2026-08-17T082946.png
security:
- kind: authentication
  name: WorkSpan Authentication
  slug: workspan-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: WorkSpan Domain Security
  slug: workspan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: WorkSpan Trust Center
  slug: workspan-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Authenticate and bulk load objects into WorkSpan
  slug: workspan-authenticate-and-bulk-load
  url: https://artifacts.apis.io/workspan/skills/workspan-authenticate-and-bulk-load.md
- name: Run a co-sell motion with a hyperscaler partner
  slug: workspan-co-sell-hyperscaler
  url: https://artifacts.apis.io/workspan/skills/workspan-co-sell-hyperscaler.md
- name: Subscribe to WorkSpan events via webhooks
  slug: workspan-register-webhooks
  url: https://artifacts.apis.io/workspan/skills/workspan-register-webhooks.md
slug: workspan
tags:
- Co-Sell
- Partnerships
- Ecosystem
- Cloud Marketplaces
- Sales
- B2B
- Software-as-a-Service
website: https://www.workspan.com/
---
