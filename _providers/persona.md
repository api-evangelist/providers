---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Persona Agentic Access
  operation_count: 47
  slug: persona-agentic-access
  summary_line: 47 operations · 22 acting
api_count: 8
apis:
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Manage end-user account records that group identity data and inquiries.
  name: Persona Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List all accounts
    question: Which accounts exist in my organization?
  - id: createAccount
    intent: Create an account
    question: How do I create a new account record?
  - id: retrieveAccount
    intent: Get an account
    question: What is the status of a specific account?
  - id: updateAccount
    intent: Update an account
    question: Can I edit fields on an existing account?
  - id: redactAccount
    intent: Redact an account's personal data
    question: How do I remove personal information stored on an account?
  - id: addAccountTag
    intent: Tag an account
    question: Can I tag an account for filtering?
  - id: removeAccountTag
    intent: Untag an account
    question: How do I remove a tag from an account?
  - id: listAccountRelations
    intent: List an account's relations
    question: Which relations are linked to an account?
  phrasing_ops: 10
  slug: persona-accounts-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Create, manage, and review identity verification inquiries.
  name: Persona Inquiries API
  phrasing_intents:
  - id: listInquiries
    intent: List identity verification inquiries
    question: Which KYC inquiries have I created?
  - id: createInquiry
    intent: Start a new verification inquiry
    question: How do I begin a KYC inquiry for a new user?
  - id: retrieveInquiry
    intent: Get one verification inquiry
    question: What are the details of a specific inquiry?
  - id: updateInquiry
    intent: Update a verification inquiry
    question: Can I change the details of an existing inquiry?
  - id: redactInquiry
    intent: Redact an inquiry's personal data
    question: How do I remove personal data from an inquiry?
  - id: approveInquiry
    intent: Approve a verification inquiry
    question: How do I approve a KYC inquiry?
  - id: declineInquiry
    intent: Decline a verification inquiry
    question: How do I reject a KYC inquiry?
  - id: expireInquiry
    intent: Expire a verification inquiry
    question: How do I expire an inquiry that's taking too long?
  phrasing_ops: 8
  slug: persona-inquiries-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Manage allowlists, blocklists, and other reference lists.
  name: Persona Lists API
  phrasing_intents:
  - id: listLists
    intent: List all verification lists
    question: What lists of people or documents have I created for verification?
  - id: createList
    intent: Create a verification list
    question: How do I create a new list to hold people or documents for verification?
  phrasing_ops: 2
  slug: persona-lists-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Run database-driven reports such as watchlist or adverse media checks.
  name: Persona Reports API
  phrasing_intents:
  - id: listReports
    intent: List verification reports
    question: Which verification reports have been created?
  - id: createReport
    intent: Create a verification report
    question: How do I generate a report for a user's verification?
  - id: retrieveReport
    intent: Retrieve a verification report
    question: What's in a specific verification report?
  phrasing_ops: 3
  slug: persona-reports-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Track monitored transactions tied to an account.
  name: Persona Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List all verification transactions
    question: Which verification transactions have been processed?
  - id: createTransaction
    intent: Start a new verification transaction
    question: How do I begin a new verification transaction?
  phrasing_ops: 2
  slug: persona-transactions-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Retrieve and manage individual verification checks within an inquiry.
  name: Persona Verifications API
  phrasing_intents:
  - id: retrieveVerification
    intent: Get a verification step
    question: What is the status of a specific verification step?
  phrasing_ops: 1
  slug: persona-verifications-api
- baseURL: https://withpersona.com/api/v1
  baseurl_source: declared
  description: Manage webhook subscriptions for asynchronous event delivery.
  name: Persona Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when a verification completes?
  phrasing_ops: 2
  slug: persona-webhooks-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Grouped Persona objects for manual review.
  name: Persona Cases API
  phrasing_intents:
  - id: listAllCases
    intent: List all cases
    question: Which cases are open in my account?
  - id: createCase
    intent: Create a case
    question: How do I open a new case for a customer?
  - id: retrieveCase
    intent: Get a case
    question: What are the details of a specific case?
  - id: updateCase
    intent: Update a case
    question: How do I change a case's status or notes?
  - id: assignCase
    intent: Assign a case to a user
    question: How do I assign a case to an agent?
  phrasing_ops: 5
  slug: persona-cases-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Device-intelligence records.
  name: Persona Devices API
  phrasing_intents:
  - id: listAllDevices
    intent: List all devices
    question: Which devices are registered in my Persona account?
  - id: retrieveDevice
    intent: Get a device
    question: How do I look up one device by its ID?
  phrasing_ops: 2
  slug: persona-devices-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Files collected during verification.
  name: Persona Documents API
  phrasing_intents:
  - id: retrieveDocument
    intent: Get a collected verification document
    question: Can I fetch a government ID document collected during verification?
  phrasing_ops: 1
  slug: persona-documents-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Immutable record of everything that happens in an account.
  name: Persona Events API
  phrasing_intents:
  - id: listAllEvents
    intent: List all events in the account
    question: What has happened across my account recently?
  - id: retrieveEvent
    intent: Get one event
    question: What happened in a specific event?
  phrasing_ops: 2
  slug: persona-events-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Bulk-load data into Persona lists.
  name: Persona Importers API
  phrasing_intents:
  - id: listAllImporters
    intent: List data importers
    question: Which data importers are set up in Persona?
  - id: retrieveImporter
    intent: Get a data importer
    question: What is configured on one data importer?
  phrasing_ops: 2
  slug: persona-importers-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Individual sessions within an Inquiry.
  name: Persona Inquiry Sessions API
  phrasing_intents:
  - id: listAllInquirySessions
    intent: List inquiry sessions
    question: Which inquiry sessions have been created?
  - id: createInquirySession
    intent: Start an inquiry session
    question: How do I start an inquiry session for a user?
  - id: retrieveInquirySession
    intent: Get an inquiry session
    question: What is the status of a specific inquiry session?
  - id: expireInquirySession
    intent: Expire an inquiry session
    question: How do I end an inquiry session early?
  phrasing_ops: 4
  slug: persona-inquiry-sessions-api
- baseURL: https://api.withpersona.com/api/v1
  baseurl_source: contract
  description: Automation runs triggered by verification results or events.
  name: Persona Workflows API
  phrasing_intents:
  - id: listAllWorkflowRuns
    intent: List workflow runs
    question: Which workflow runs have been run on my account?
  - id: createWorkflowRun
    intent: Start a workflow run
    question: How do I kick off a new workflow run?
  - id: retrieveWorkflowRun
    intent: Get a workflow run
    question: What is the status of one workflow run?
  phrasing_ops: 3
  slug: persona-workflows-api
artifact_total: 41
asyncapis:
- description: ''
  name: Persona Webhooks
  slug: persona-webhooks
collections:
- collection_type: open
  name: Persona Accounts API
  slug: open-persona-accounts-api
- collection_type: open
  name: Persona Webhooks
  slug: open-persona-asyncapi
- collection_type: open
  name: Persona Accounts Inquiries API
  slug: open-persona-inquiries-api
- collection_type: open
  name: Persona Accounts Lists API
  slug: open-persona-lists-api
- collection_type: open
  name: Persona Accounts Reports API
  slug: open-persona-reports-api
- collection_type: open
  name: Persona Accounts Transactions API
  slug: open-persona-transactions-api
- collection_type: open
  name: Persona Accounts Verifications API
  slug: open-persona-verifications-api
- collection_type: open
  name: Persona Accounts Webhooks API
  slug: open-persona-webhooks-api
- collection_type: open
  name: Persona API
  slug: open-persona
- collection_type: open
  name: Persona API
  slug: open-withpersona
common:
- group: agent
  href: https://artifacts.apis.io/persona/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/persona/asyncapi/persona-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/persona-webhooks.yml
- group: build
  href: https://artifacts.apis.io/persona/mcp/persona-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/persona-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/persona/rules/persona-rules.yml
  title: ''
  type: Spectral
  url: rules/persona-rules.yml
- group: design
  href: https://artifacts.apis.io/persona/json-ld/persona-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/persona-context.jsonld
- group: design
  href: https://artifacts.apis.io/persona/vocabulary/persona-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/persona-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/persona/data-model/persona-data-model.yml
  title: ''
  type: DataModel
  url: data-model/persona-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://withpersona.com/
- group: auth
  href: https://artifacts.apis.io/persona/security/persona-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/persona-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/persona/conformance/persona-conformance.yml
  title: ''
  type: Conformance
  url: conformance/persona-conformance.yml
- group: other
  href: https://artifacts.apis.io/persona/overlays/persona-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/persona-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/persona/llms/persona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/persona-llms.txt
- group: agent
  href: https://artifacts.apis.io/persona/mcp/persona-local-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/persona-local-mcp.yml
- group: auth
  href: https://artifacts.apis.io/persona/well-known/persona-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/persona-security.txt
- group: auth
  href: https://artifacts.apis.io/persona/well-known/persona-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/persona-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/persona/well-known/persona-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/persona-api-security.txt
- group: agent
  href: https://artifacts.apis.io/persona/well-known/persona-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/persona-well-known.yml
- group: other
  href: https://artifacts.apis.io/persona/hosts/persona-hosts.yml
  title: ''
  type: Hosts
  url: hosts/persona-hosts.yml
- group: build
  href: https://artifacts.apis.io/persona/integrations/persona-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/persona-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/persona/vendors/persona-vendors.yml
  title: ''
  type: Vendors
  url: vendors/persona-vendors.yml
- group: build
  href: https://artifacts.apis.io/persona/packages/persona-packages.yml
  title: ''
  type: SDKs
  url: packages/persona-packages.yml
- group: build
  href: https://artifacts.apis.io/persona/packages/persona-packages.yml
  title: ''
  type: Packages
  url: packages/persona-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withpersona.com/2026-09-29/api-reference/getting-started/llms.txt
- group: commercial
  href: https://artifacts.apis.io/persona/plans/persona-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/persona-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/persona/rate-limits/persona-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/persona-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/persona/finops/persona-finops.yml
  title: ''
  type: FinOps
  url: finops/persona-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://withpersona.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/persona/capabilities/persona-capability-edges.yml
  title: Persona Business Capability Map
  type: CapabilityMap
  url: capabilities/persona-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/persona/agentic-access/persona-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/persona-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/persona/security/persona-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/persona-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/persona/security/persona-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/persona-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/persona/security/persona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persona-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/persona/authentication/persona-authentication.yml
  title: ''
  type: Authentication
  url: authentication/persona-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withpersona
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/persona-identities
- group: start
  title: ''
  type: Portal
  url: https://withpersona.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withpersona.com/
- group: start
  title: ''
  type: Signup
  url: https://withpersona.com/dashboard/sign-up
- group: start
  title: ''
  type: Login
  url: https://withpersona.com/dashboard/login
- group: commercial
  title: ''
  type: Pricing
  url: https://withpersona.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withpersona.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withpersona.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withpersona.com/
- group: company
  title: ''
  type: Blog
  url: https://withpersona.com/blog
- group: company
  title: ''
  type: Website
  url: https://withpersona.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.withpersona.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/persona/terms/persona-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/persona-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/persona/privacy/persona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/persona-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/persona/eligibility/persona-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/persona-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/persona/data-license/persona-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/persona-data-license.yml
created: '2026-03-16'
description: Persona provides identity verification and fraud prevention APIs, enabling businesses to securely confirm user identities through document verification, selfie checks, database verifications, and advanced risk assessments. Their platform supports a wide range of compliance requirements, offers customizable verification flows, and integrates with various data sources to deliver reliable, real‑time identity insights for fintech, banking, and other regulated industries.
finops:
- has_sources: true
  method: derived
  name: Persona Finops
  primary_unit: subscription
  service_category: ''
  slug: persona-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/persona.png
json_schemas:
- name: GenericList
  property_count: 2
  slug: persona-generic-list
- name: GenericResource
  property_count: 3
  slug: persona-generic-resource
jsonld:
- class_count: 3
  name: Persona Context
  property_count: 8
  slug: persona-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.withpersona.com over HTTP; 219 tools listed.
  name: Persona MCP Server
  slug: persona
modified: '2026-10-06'
name: Persona
nav: Providers
network: true
overview: 'Persona publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Inquiries API, Lists API, and 11 more. Tagged areas include Fraud Prevention, Identity Verification, KYC, Verification, and Compliance.


  The Persona catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Persona''s developer surface includes getting-started guide, authentication, developer portal, documentation, signup flow, pricing, engineering blog, and 43 more developer resources.'
plans:
- name: Persona Plans Pricing
  plan_count: 3
  slug: persona-plans-pricing
- name: Persona Price Estimates
  plan_count: 0
  slug: persona-price-estimates
random_paper: 0
rate_limits:
- limit_count: 5
  name: Persona Rate Limits
  slug: persona-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Persona API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: persona-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 49.4
    discoverability: 90.0
    operational_transparency: 40.5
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
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/persona/persona-2026-06-20T191619.png
security:
- kind: authentication
  name: Persona Authentication
  slug: persona-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Persona Domain Security
  slug: persona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Persona Vulnerability Disclosure
  slug: persona-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Persona Trust Center
  slug: persona-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: persona-create-and-assign-case
  slug: persona-create-and-assign-case
  url: https://artifacts.apis.io/persona/skills/persona-create-and-assign-case.md
- name: persona-create-and-retrieve-inquiry
  slug: persona-create-and-retrieve-inquiry
  url: https://artifacts.apis.io/persona/skills/persona-create-and-retrieve-inquiry.md
slug: persona
tags:
- Fraud Prevention
- Identity Verification
- KYC
- Verification
- Compliance
website: https://withpersona.com/
---
