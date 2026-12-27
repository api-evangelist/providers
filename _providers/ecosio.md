---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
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
    agent_skills: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ecosio Agentic Access
  operation_count: 32
  slug: ecosio-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 5
apis:
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: Methods for retrieving approval request statuses
  name: ecosio Approval Request Status API
  phrasing_intents:
  - id: getStatus
    intent: Check a management approval request
    question: Has my management approval request been approved?
  phrasing_ops: 1
  slug: ecosio-approval-request-status-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The Archive messages API from ecosio — 3 operation(s) for archive messages.
  name: ecosio Archive messages API
  phrasing_intents:
  - id: create-archive
    intent: Archive EDI messages matching a pattern
    question: How do I archive all EDI messages sent to the Integration Hub?
  - id: getApiV1ArchivesByArchiveId
    intent: Check an archive request's status
    question: Has my archive request finished processing?
  - id: getApiV1DownloadsByArchiveId
    intent: Download an archived archive
    question: How do I download the archived files once the archive request is done?
  phrasing_ops: 3
  slug: ecosio-archive-messages-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The Check user credentials API from ecosio — 1 operation(s) for check user credentials.
  name: ecosio Check user credentials API
  phrasing_intents:
  - id: securityCredentials
    intent: Check user credentials
    question: Are my user ID, user key and app key valid?
  phrasing_ops: 1
  slug: ecosio-check-user-credentials-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: Methods for managing companies
  name: ecosio Companies API
  phrasing_intents:
  - id: getCompany
    intent: Get a management company
    question: How do I look up a management company by its ID?
  - id: updateCompany
    intent: Rename or reassign a management company
    question: How do I rename a management company?
  - id: findCompanies
    intent: List management companies
    question: Which management companies exist in the platform?
  - id: createCompany
    intent: Create a management company
    question: How do I add a new management company?
  phrasing_ops: 4
  slug: ecosio-companies-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: Methods for managing messaging connectors
  name: ecosio Connectors API
  phrasing_intents:
  - id: getConnector
    intent: Get a connector
    question: How do I look up a connector by its ID?
  - id: updateConnector
    intent: Update a connector
    question: How do I change the settings of an existing connector?
  - id: replaceCompanies
    intent: Replace a connector's companies
    question: How do I set exactly which companies a connector is linked to?
  - id: findConnectors
    intent: List connectors
    question: Which connectors exist in my account?
  - id: createConnector
    intent: Create a connector
    question: How do I create a new connector?
  - id: regenerateCredentials
    intent: Regenerate a connector's credentials
    question: How do I rotate a connector's credentials?
  phrasing_ops: 6
  slug: ecosio-connectors-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The Deliver messages to the Hub API from ecosio — 3 operation(s) for deliver messages to the hub.
  name: ecosio Deliver messages to the Hub API
  phrasing_intents:
  - id: deliverMessage
    intent: Send a structured message to the Integration Hub
    question: How do I send an invoice or other structured document from my ERP to ecosio?
  - id: getStatusOfDeliveredMessage
    intent: Check the status of a delivered message
    question: Has my delivered message been processed by the Integration Hub?
  - id: getAcknowledgement
    intent: Get the government acknowledgment for an e-invoice
    question: Did the government accept the e-invoice I sent, and where is the acknowledgment?
  phrasing_ops: 3
  slug: ecosio-deliver-messages-to-the-hub-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The Fetch messages from the Hub API from ecosio — 3 operation(s) for fetch messages from the hub.
  name: ecosio Fetch messages from the Hub API
  phrasing_intents:
  - id: getMessageList
    intent: List messages received from the Integration Hub
    question: Which messages has the Integration Hub received that I haven't fetched yet?
  - id: getReceivedMessage
    intent: Get one message from the Integration Hub
    question: How do I read the content of a message the Integration Hub received?
  - id: callback
    intent: Acknowledge a fetched message
    question: How do I tell the Integration Hub my message was processed successfully?
  phrasing_ops: 3
  slug: ecosio-fetch-messages-from-the-hub-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The message-controller API from ecosio — 4 operation(s) for message-controller.
  name: ecosio Message Controller API
  phrasing_intents:
  - id: getMessageList
    intent: List messages ready for retrieval
    question: Which messages are waiting for me to download on Vertex?
  - id: sendMessage
    intent: Send a message to the message queue
    question: How do I send a message to the Vertex message queue?
  - id: getMessage
    intent: Retrieve a message's body or status
    question: What is the status of a message I received?
  - id: confirm
    intent: Confirm a message was processed
    question: How do I confirm a message was processed successfully?
  - id: getDocuments
    intent: Download a message's invoice and receipt ZIP
    question: Where do I download the original invoice and receipt for a message?
  phrasing_ops: 5
  slug: ecosio-message-controller-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: The Request the documents for an e-invoice API from ecosio — 1 operation(s) for request the documents for an e-invoice.
  name: ecosio Request the documents for an e-invoice API
  phrasing_intents:
  - id: getApiV1DocumentsByMessageId
    intent: Download documents for an e-invoice
    question: Where do I get the original invoice and acknowledgment for an e-invoice?
  phrasing_ops: 1
  slug: ecosio-request-the-documents-for-an-e-invoice-api
- baseURL: https://api.test.ecosio-hub.com
  baseurl_source: declared
  description: Methods for managing scenarios
  name: ecosio Scenarios API
  phrasing_intents:
  - id: getScenarioById
    intent: Get an applied scenario
    question: What does a scenario I already applied contain?
  - id: updateScenario
    intent: Update an applied scenario
    question: Can I change an applied scenario after it's been set up?
  - id: listAppliedScenarios
    intent: List scenarios applied to a company
    question: Which scenarios are applied to a company?
  - id: createScenario
    intent: Apply a scenario to a company
    question: How do I apply a scenario to a company?
  - id: listAvailableScenarios
    intent: List scenarios available to apply
    question: Which scenarios can I apply to my companies?
  phrasing_ops: 5
  slug: ecosio-scenarios-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/ecosio/capabilities/ecosio-capability-edges.yml
  title: ecosio Business Capability Map
  type: CapabilityMap
  url: capabilities/ecosio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecosio/agentic-access/ecosio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecosio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ecosio/rate-limits/ecosio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecosio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ecosio/rules/ecosio-rules.yml
  title: ''
  type: Spectral
  url: rules/ecosio-rules.yml
- group: design
  href: https://artifacts.apis.io/ecosio/json-ld/ecosio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecosio-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecosio/vocabulary/ecosio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecosio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecosio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecosio/data-model/ecosio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecosio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ecosio/changelog/ecosio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ecosio-changelog.yml
- group: design
  href: https://artifacts.apis.io/ecosio/conventions/ecosio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ecosio-conventions.yml
- group: start
  href: https://artifacts.apis.io/ecosio/sandbox/ecosio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ecosio-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://ecosio.com/en/data-protection/
- group: operate
  href: https://artifacts.apis.io/ecosio/lifecycle/ecosio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ecosio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ecosio/lifecycle/ecosio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ecosio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ecosio/errors/ecosio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecosio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecosio/conformance/ecosio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecosio-conformance.yml
- group: other
  href: https://artifacts.apis.io/ecosio/overlays/ecosio-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecosio-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ecosio/llms/ecosio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecosio-llms.txt
- group: auth
  href: https://artifacts.apis.io/ecosio/well-known/ecosio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ecosio-security.txt
- group: agent
  href: https://artifacts.apis.io/ecosio/well-known/ecosio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecosio-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecosio/hosts/ecosio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecosio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecosio/vendors/ecosio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecosio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecosio/authentication/ecosio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecosio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ecosio.com
- group: auth
  href: https://artifacts.apis.io/ecosio/security/ecosio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ecosio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ecosio/security/ecosio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecosio-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://connect.ecosio.com/docs/welcome-to-ecosio-connect
- group: docs
  title: ''
  type: APIReference
  url: https://connect.ecosio.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://connect.ecosio.com/reference/getting-started-with-our-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://connect.ecosio.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://ecosio-status.com/
- group: company
  title: ''
  type: Blog
  url: https://ecosio.com/en/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecosio.com/en/data-protection/
- group: auth
  title: ''
  type: TrustCenter
  url: https://ecosio.com/en/security-trust-center/
- group: operate
  title: ''
  type: Contact
  url: https://ecosio.com/en/get-in-touch/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ecosio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecosiohq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ecosio
- group: other
  href: https://artifacts.apis.io/ecosio/privacy/ecosio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecosio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecosio/compliance/ecosio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ecosio-compliance.yml
created: '2026-10-18'
description: 'ecosio (ecosio GmbH) provides automated B2B and B2G data exchange: managed EDI as a service, global e-invoicing and VAT compliance (Peppol and country clearance platforms), and supplier activation, delivered through its ecosio connect platform. Developers integrate via ecosio''s Messaging APIs and Management API documented at connect.ecosio.com. ecosio announced on its own blog that ecosio GmbH has been acquired by Vertex, the tax technology company.'
finops:
- has_sources: true
  method: derived
  name: ecosio Finops
  primary_unit: ''
  service_category: ''
  slug: ecosio-finops
  template: true
image: https://files.readme.io/bfa94a4c039edc706879ab499b2c7da9ce42e70cd258c8cc6c2c9c173317764f-0_Ecosio.svg
json_schemas:
- name: ApprovalStatusResponse
  property_count: 5
  slug: ecosio-approval-status-response
- name: CompanyRetrievalResponse
  property_count: 9
  slug: ecosio-company-retrieval-response
- name: ConfirmRequest
  property_count: 3
  slug: ecosio-confirm-request
- name: ConnectorRetrievalResponse
  property_count: 10
  slug: ecosio-connector-retrieval-response
- name: DeliveryRequest
  property_count: 1
  slug: ecosio-delivery-request
- name: MessageDetailsResponse
  property_count: 5
  slug: ecosio-message-details-response
- name: MessageListResponse
  property_count: 2
  slug: ecosio-message-list-response
- name: MessageRawResponse
  property_count: 2
  slug: ecosio-message-raw-response
- name: RomaniaEInvoiceCreateRequest
  property_count: 8
  slug: ecosio-romania-einvoice-create-request
- name: RomaniaEInvoiceUpdateRequest
  property_count: 8
  slug: ecosio-romania-einvoice-update-request
- name: ScenarioResponse
  property_count: 8
  slug: ecosio-scenario-response
- name: StatusResponse
  property_count: 5
  slug: ecosio-status-response
jsonld:
- class_count: 60
  name: Ecosio Context
  property_count: 91
  slug: ecosio-context
layout: provider
modified: '2026-10-18'
name: ecosio
nav: Providers
network: true
overview: 'ecosio publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Approval Request Status API, Archive messages API, Check user credentials API, and 7 more. Tagged areas include Company, EDI, E-Invoicing, B2B Integration, and VAT Compliance.


  The ecosio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ecosio''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: ecosio Plans Pricing
  plan_count: 0
  slug: ecosio-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: ecosio Rate Limits
  slug: ecosio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: ecosio API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: ecosio-rules
scopes:
- name: ecosio Scopes
  scope_count: 0
  slug: ecosio-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.27
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 41.3
    discoverability: 78.6
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 10.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecosio/ecosio-2026-11-03T131304.png
security:
- kind: authentication
  name: ecosio Authentication
  slug: ecosio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ecosio Domain Security
  slug: ecosio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ecosio Vulnerability Disclosure
  slug: ecosio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: ecosio-archive-messages
  slug: ecosio-archive-messages
  url: https://artifacts.apis.io/ecosio/skills/ecosio-archive-messages.md
- name: ecosio-deliver-message
  slug: ecosio-deliver-message
  url: https://artifacts.apis.io/ecosio/skills/ecosio-deliver-message.md
- name: ecosio-fetch-messages
  slug: ecosio-fetch-messages
  url: https://artifacts.apis.io/ecosio/skills/ecosio-fetch-messages.md
- name: ecosio-manage-connectors
  slug: ecosio-manage-connectors
  url: https://artifacts.apis.io/ecosio/skills/ecosio-manage-connectors.md
- name: ecosio-onboard-company
  slug: ecosio-onboard-company
  url: https://artifacts.apis.io/ecosio/skills/ecosio-onboard-company.md
- name: ecosio-vertex-receive-messages
  slug: ecosio-vertex-receive-messages
  url: https://artifacts.apis.io/ecosio/skills/ecosio-vertex-receive-messages.md
slug: ecosio
tags:
- Company
- EDI
- E-Invoicing
- B2B Integration
- VAT Compliance
- Peppol
- Supply Chain
- Messaging
website: https://ecosio.com
---
