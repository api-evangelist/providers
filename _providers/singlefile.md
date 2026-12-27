---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: SingleFile Agentic Access
  operation_count: 50
  slug: singlefile-agentic-access
  summary_line: 50 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Formation and compliance documents
  name: SingleFile Documents API
  phrasing_intents:
  - id: documents_read
    intent: Get a formation document
    question: How do I fetch a company formation document by its ID?
  phrasing_ops: 1
  slug: singlefile-documents-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Business entities — create, list, read, update, and their contacts, documents, jurisdictions, orders and tasks
  name: SingleFile Entities API
  phrasing_intents:
  - id: entities_contacts_create_create
    intent: Add contacts to an entity
    question: How do I set a primary contact on an entity?
  - id: entities_contacts_list
    intent: List an entity's contacts
    question: Who are the contacts on a business entity?
  - id: entities_contacts_partial_update
    intent: Update fields of an entity contact
    question: Can I change just the phone number of an entity contact?
  - id: entities_contacts_read
    intent: Get one contact on an entity
    question: What details are stored for a single contact on an entity?
  - id: entities_contacts_update
    intent: Update an entity contact
    question: How do I change an existing contact's details for an entity?
  - id: entities_create_create
    intent: Create a new entity
    question: How do I create a new business entity?
  - id: entities_documents_list
    intent: List an entity's documents
    question: What documents are on file for a business entity?
  - id: entities_documents_upload_create
    intent: Upload a document to an entity
    question: How do I upload a document to an entity?
  phrasing_ops: 16
  slug: singlefile-entities-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Entity jurisdictions and DBAs across US states
  name: SingleFile Jurisdictions API
  phrasing_intents:
  - id: jurisdictions_dbas_create
    intent: Add a DBA to a jurisdiction
    question: How do I file a new trade name in a state?
  - id: jurisdictions_dbas_delete
    intent: Remove a DBA from a jurisdiction
    question: Can I remove a trade name from a jurisdiction?
  - id: jurisdictions_dbas_list
    intent: List DBAs for a jurisdiction
    question: What DBAs are registered in a given jurisdiction?
  - id: jurisdictions_dbas_partial_update
    intent: Update a DBA in a jurisdiction
    question: Can I change the details of a trade name in a state?
  - id: jurisdictions_partial_update
    intent: Edit a jurisdiction's details
    question: Can I change just one field of a jurisdiction?
  - id: jurisdictions_read
    intent: Get a jurisdiction's details
    question: What are the details of a jurisdiction?
  - id: jurisdictions_update
    intent: Replace a jurisdiction's details
    question: Can I overwrite a jurisdiction's record with a full update?
  phrasing_ops: 7
  slug: singlefile-jurisdictions-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Filing orders — create, place, update, and document-request driven order creation
  name: SingleFile Orders API
  phrasing_intents:
  - id: create_order
    intent: Create a filing order
    question: How do I file a new business entity with a registered agent?
  - id: create_order_from_document_request
    intent: Create an order from a document request
    question: How do I turn a completed document request into a filed order?
  - id: get_order_document_request
    intent: Review a document request for an order
    question: What documents does the client need to provide before filing?
  - id: update_order_document_request
    intent: Update a document request
    question: How do I change the documents a client must submit for an order?
  - id: get_order
    intent: Get an order
    question: What is the status of a filing order I created?
  - id: orders_partial_update
    intent: Edit some fields on an order
    question: Can I change just the status of an order without resending everything?
  - id: place_order
    intent: Place an order
    question: How do I submit a filing order for processing?
  - id: update_order
    intent: Replace an order record
    question: How do I overwrite every field of an existing order record?
  phrasing_ops: 8
  slug: singlefile-orders-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Organizations that own entities — CRUD plus contacts, documents, entities, orders and tasks
  name: SingleFile Organizations API
  phrasing_intents:
  - id: organizations_contacts_create_create
    intent: Add a contact to an organization
    question: How do I add a primary contact to an organization?
  - id: organizations_contacts_list
    intent: List an organization's contacts
    question: Who are the contacts on an organization?
  - id: organizations_contacts_partial_update
    intent: Update fields of an organization contact
    question: Can I change just the email on an organization contact?
  - id: organizations_contacts_read
    intent: Get one organization contact
    question: What details are stored for a single contact on an organization?
  - id: organizations_contacts_update
    intent: Replace an organization contact
    question: How do I overwrite all fields of an organization contact?
  - id: organizations_create_create
    intent: Create an organization
    question: How do I create a new organization?
  - id: organizations_documents_list
    intent: List an organization's documents
    question: What documents are on file for an organization?
  - id: organizations_documents_upload_create
    intent: Upload a document to an organization
    question: How do I upload a new document to an organization?
  phrasing_ops: 14
  slug: singlefile-organizations-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: JSON schemas for order payloads by entity_type, filing_type and jurisdiction
  name: SingleFile Schemas API
  phrasing_intents:
  - id: schemas_list_list
    intent: List JSON schema URLs for order payloads
    question: Which entity types, filing types and jurisdictions have JSON schemas for order payloads?
  - id: schemas_read
    intent: Get a JSON schema for an order payload
    question: What does the JSON schema look like for an order payload in a state?
  phrasing_ops: 2
  slug: singlefile-schemas-api
- baseURL: https://api.demo.singlefile.ai/external-api/v1
  baseurl_source: declared
  description: Compliance tasks and deadlines
  name: SingleFile Tasks API
  phrasing_intents:
  - id: tasks_list_list
    intent: List compliance tasks
    question: What compliance tasks do I have to complete?
  - id: tasks_read
    intent: Get a compliance task
    question: What are the details of one compliance task?
  phrasing_ops: 2
  slug: singlefile-tasks-api
artifact_total: 26
asyncapis:
- description: Webhook event surface for SingleFile. Endpoints are configured in Profile Settings > Webhook Settings; deliveries are HTTPS-only and retried with exponential backoff on 5xx.
  name: SingleFile Webhooks
  slug: singlefile-webhooks-asyncapi
collections:
- collection_type: open
  name: SingleFile External API Documentation documents API
  slug: open-singlefile-documents-api
- collection_type: open
  name: SingleFile External API Documentation documents entities API
  slug: open-singlefile-entities-api
- collection_type: open
  name: SingleFile External API Documentation documents jurisdictions API
  slug: open-singlefile-jurisdictions-api
- collection_type: open
  name: SingleFile External API Documentation documents orders API
  slug: open-singlefile-orders-api
- collection_type: open
  name: SingleFile External API Documentation documents organizations API
  slug: open-singlefile-organizations-api
- collection_type: open
  name: SingleFile External API Documentation documents schemas API
  slug: open-singlefile-schemas-api
- collection_type: open
  name: SingleFile External API Documentation documents tasks API
  slug: open-singlefile-tasks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.singlefile.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/singlefile/capabilities/singlefile-capability-edges.yml
  title: SingleFile Business Capability Map
  type: CapabilityMap
  url: capabilities/singlefile-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/singlefile/security/singlefile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/singlefile-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/singlefile/security/singlefile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singlefile-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/singlefile/agentic-access/singlefile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/singlefile-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/singlefile/scopes/singlefile-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/singlefile-scopes.yml
- group: auth
  href: https://artifacts.apis.io/singlefile/authentication/singlefile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singlefile-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.singlefile.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.singlefile.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.singlefile.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.singlefile.ai/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.singlefile.ai/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.singlefile.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.singlefile.ai/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.singlefile.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singlefile.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singlefile.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.singlefile.ai/faqs/
- group: agent
  href: https://artifacts.apis.io/singlefile/llms/singlefile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singlefile-llms.txt
- group: agent
  href: https://artifacts.apis.io/singlefile/mcp/singlefile-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/singlefile-mcp.yml
- group: other
  href: https://artifacts.apis.io/singlefile/overlays/singlefile-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/singlefile-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/singlefile/conformance/singlefile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/singlefile-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.singlefile.ai/
- group: design
  href: https://artifacts.apis.io/singlefile/errors/singlefile-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/singlefile-error-codes.yml
- group: design
  href: https://artifacts.apis.io/singlefile/lifecycle/singlefile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/singlefile-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/singlefile/sandbox/singlefile-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/singlefile-sandbox.yml
- group: design
  href: https://artifacts.apis.io/singlefile/conventions/singlefile-conventions.yml
  title: ''
  type: Conventions
  url: conventions/singlefile-conventions.yml
- group: design
  href: https://artifacts.apis.io/singlefile/data-model/singlefile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/singlefile-data-model.yml
- group: operate
  href: https://artifacts.apis.io/singlefile/rate-limits/singlefile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/singlefile-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/singlefile/asyncapi/singlefile-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/singlefile-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/singlefile/asyncapi/singlefile-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/singlefile-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/singlefile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/singlefile/terms/singlefile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/singlefile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/singlefile/privacy/singlefile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/singlefile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/singlefile/compliance/singlefile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/singlefile-compliance.yml
- group: other
  href: https://artifacts.apis.io/singlefile/eligibility/singlefile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/singlefile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/singlefile/ai-preferences/singlefile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/singlefile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/singlefile/data-license/singlefile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/singlefile-data-license.yml
created: '2026-07-17'
description: SingleFile is an AI-powered entity management and corporate compliance platform for corporations, law firms, and investment organizations. It automates business entity formation, EIN filing, annual report filing, registered agent services, UCC filings, and Corporate Transparency Act (BOI/FinCEN) reporting across all 52 US jurisdictions. The SingleFile External API (v1) exposes organizations, entities, contacts, jurisdictions, documents, orders, tasks, and filing schemas over a REST/JSON interface secured with OAuth 2.0 client credentials, with webhooks for real-time order, document, entity, jurisdiction, and task events. SingleFile is SOC 2 Type II certified.
image: https://www.singlefile.ai/favicon.ico
layout: provider
modified: '2026-10-06'
name: SingleFile
nav: Providers
network: true
overview: 'SingleFile publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Documents API, Entities API, Jurisdictions API, and 4 more. Tagged areas include Company, Compliance, Legal, Entity Management, and Corporate Compliance.


  The SingleFile catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SingleFile''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 31 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 3
  name: SingleFile Rate Limits
  slug: singlefile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SingleFile API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 2
  slug: singlefile-rules
scopes:
- name: SingleFile Scopes
  scope_count: 2
  slug: singlefile-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.09
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/singlefile/singlefile-2026-08-17T081903.png
security:
- kind: authentication
  name: SingleFile Authentication
  slug: singlefile-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SingleFile Domain Security
  slug: singlefile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SingleFile Trust Center
  slug: singlefile-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: File an annual report with SingleFile
  slug: singlefile-annual-report-filing
  url: https://artifacts.apis.io/singlefile/skills/singlefile-annual-report-filing.md
- name: Form a business entity with SingleFile
  slug: singlefile-business-entity-formation
  url: https://artifacts.apis.io/singlefile/skills/singlefile-business-entity-formation.md
- name: Manage entity documents with SingleFile
  slug: singlefile-document-management
  url: https://artifacts.apis.io/singlefile/skills/singlefile-document-management.md
- name: File for an EIN with SingleFile
  slug: singlefile-ein-filing
  url: https://artifacts.apis.io/singlefile/skills/singlefile-ein-filing.md
slug: singlefile
tags:
- Company
- Compliance
- Legal
- Entity Management
- Corporate Compliance
- Registered Agent
- Business Filings
- Regulatory
- Webhook
- OAuth
- Authentication
website: https://www.singlefile.ai
---
