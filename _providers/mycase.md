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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MyCase Agentic Access
  operation_count: 8
  slug: mycase-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: MyCase Webhooks deliver event notifications when records change in the MyCase platform (for example case, event, task, and document lifecycle events). Webhook subscriptions are documented alongside th
  name: MyCase Webhooks
  slug: webhooks
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: Configured case stages for the firm.
  name: MyCase Case Stages API
  phrasing_intents:
  - id: getCaseStages
    intent: List case stages
    question: What case stages are available to my firm?
  phrasing_ops: 1
  slug: mycase-case-stages-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: Cases (matters) for the firm, and case-scoped sub-resources.
  name: MyCase Cases API
  phrasing_intents:
  - id: getCasesForClient
    intent: List a client's cases
    question: What cases are open for a client?
  phrasing_ops: 1
  slug: mycase-cases-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: Companies visible to the authorized user.
  name: MyCase Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List the firm's companies
    question: Which firm companies can I see?
  phrasing_ops: 1
  slug: mycase-companies-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: People and client relationships associated with cases.
  name: MyCase Contacts API
  phrasing_intents:
  - id: createClientRelationshipForCase
    intent: Add a client to a case
    question: How do I add a client to a case?
  phrasing_ops: 1
  slug: mycase-contacts-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: Documents and document folders associated with a case.
  name: MyCase Documents API
  phrasing_intents:
  - id: createDocumentForCase
    intent: Upload a document to a case
    question: How do I upload a file to a case?
  - id: getCaseDocumentsFolder
    intent: Get a case's documents folder
    question: Where are the documents for a case stored?
  phrasing_ops: 2
  slug: mycase-documents-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: Calendar events on the firm calendar.
  name: MyCase Events API
  phrasing_intents:
  - id: updateEvent
    intent: Update a calendar event
    question: How do I move a hearing to a new time?
  phrasing_ops: 1
  slug: mycase-events-api
- baseURL: https://api.mycase.com
  baseurl_source: spec
  description: The authorized firm of the current API user.
  name: MyCase Firm API
  phrasing_intents:
  - id: getFirm
    intent: Get the firm of the current user
    question: Which firm does the current API user belong to?
  phrasing_ops: 1
  slug: mycase-firm-api
artifact_total: 34
collections:
- collection_type: open
  name: MyCase Open Case Stages API
  slug: open-mycase-case-stages-api
- collection_type: open
  name: MyCase Open Case Stages Cases API
  slug: open-mycase-cases-api
- collection_type: open
  name: MyCase Open Case Stages Companies API
  slug: open-mycase-companies-api
- collection_type: open
  name: MyCase Open Case Stages Contacts API
  slug: open-mycase-contacts-api
- collection_type: open
  name: MyCase Open Case Stages Documents API
  slug: open-mycase-documents-api
- collection_type: open
  name: MyCase Open Case Stages Events API
  slug: open-mycase-events-api
- collection_type: open
  name: MyCase Open Case Stages Firm API
  slug: open-mycase-firm-api
- collection_type: open
  name: MyCase Open API
  slug: open-mycase-open-api
common:
- group: auth
  title: ''
  type: Security
  url: https://www.mycase.com/features/security/
- group: start
  title: ''
  type: Login
  url: https://www.mycase.com/login/
- group: commercial
  href: https://artifacts.apis.io/mycase/plans/mycase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mycase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mycase/vocabulary/mycase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mycase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mycase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mycase/data-model/mycase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mycase-data-model.yml
- group: design
  href: https://artifacts.apis.io/mycase/errors/mycase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mycase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mycase/conformance/mycase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mycase-conformance.yml
- group: other
  href: https://artifacts.apis.io/mycase/overlays/mycase-case-stages-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycase-case-stages-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mycase/llms/mycase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycase-llms.txt
- group: auth
  href: https://artifacts.apis.io/mycase/well-known/mycase-supportcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mycase-supportcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/mycase/well-known/mycase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mycase-well-known.yml
- group: other
  href: https://artifacts.apis.io/mycase/hosts/mycase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mycase-hosts.yml
- group: build
  href: https://artifacts.apis.io/mycase/integrations/mycase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mycase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mycase/vendors/mycase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mycase-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.8am.com/quickstart/quickstart
- group: other
  href: https://artifacts.apis.io/mycase/capabilities/mycase-capability-edges.yml
  title: MyCase Business Capability Map
  type: CapabilityMap
  url: capabilities/mycase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mycase/agentic-access/mycase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mycase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mycase/security/mycase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mycase/authentication/mycase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mycase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mycase.com/
- group: other
  title: ''
  type: Parent Company
  url: https://www.8am.com/
- group: other
  title: ''
  type: AffiniPay
  url: https://www.affinipay.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mycase.com/pricing/
- group: start
  title: ''
  type: Portal
  url: https://mycaseapi.stoplight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mycaseapi.stoplight.io/docs/mycase-api-documentation/k5xpc4jyhkom7-getting-started
- group: docs
  title: ''
  type: Reference
  url: https://mycaseapi.stoplight.io/
- group: operate
  title: ''
  type: Support
  url: https://supportcenter.mycase.com/
- group: operate
  title: ''
  type: Support Article
  url: https://supportcenter.mycase.com/en/articles/9370198-open-api
- group: other
  title: ''
  type: Certified Consultants
  url: https://www.mycase.com/consultants/
- group: company
  title: ''
  type: Blog
  url: https://www.mycase.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.mycase.com/news/
- group: learn
  title: ''
  type: Webinars
  url: https://www.mycase.com/webinars/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.mycase.com/case-studies/
- group: build
  title: ''
  type: Integrations
  url: https://www.mycase.com/integrations/
- group: other
  title: ''
  type: Mobile
  url: https://www.mycase.com/features/mobile-app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mycase.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.8am.com/careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mycase
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mycaseinc
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/mycaseinc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/MyCaseInc
- group: design
  href: https://artifacts.apis.io/mycase/json-ld/mycase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mycase-context.jsonld
- group: design
  href: https://artifacts.apis.io/mycase/rules/mycase-rules.yml
  title: ''
  type: Spectral
  url: rules/mycase-rules.yml
coverage:
  checked: '2026-12-10'
  detail: Stoplight documentation is rendered via JavaScript and no machine‑readable OpenAPI file is publicly accessible.
  evidence:
  - status: 200
    url: https://mycaseapi.stoplight.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: MyCase is a cloud-based legal practice and case management platform used by more than 18,000 law firms for matter management, contacts and companies, calendaring, events, tasks, documents, time tracking, billing and invoicing, payments via LawPay, lead intake, eSignature, and client communications through a secure portal. MyCase was acquired by AffiniPay (now 8am, LLC — which also owns LawPay, CasePeer, and Docketwise) in 2022. In late 2023 MyCase released a public Open API available exclusively on its Advanced tier, with documentation hosted at mycaseapi.stoplight.io. The Open API exposes the firm, cases, contacts, companies, case stages, events, tasks, documents, client relationships, and webhook subscriptions, and is positioned as the integration surface for third-party software vendors building on MyCase.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mycase.png
json_schemas:
- name: Case
  property_count: 7
  slug: mycase-case
- name: CaseStage
  property_count: 3
  slug: mycase-case-stage
- name: ClientRelationshipInput
  property_count: 2
  slug: mycase-client-relationship-input
- name: ClientRelationship
  property_count: 4
  slug: mycase-client-relationship
- name: Company
  property_count: 4
  slug: mycase-company
- name: DocumentInput
  property_count: 3
  slug: mycase-document-input
- name: Document
  property_count: 7
  slug: mycase-document
- name: DocumentsFolder
  property_count: 5
  slug: mycase-documents-folder
- name: EventInput
  property_count: 6
  slug: mycase-event-input
- name: Event
  property_count: 7
  slug: mycase-event
- name: Firm
  property_count: 3
  slug: mycase-firm
jsonld:
- class_count: 0
  name: Mycase Context
  property_count: 8
  slug: mycase-context
layout: provider
modified: '2026-05-25'
name: MyCase
nav: Providers
network: true
overview: 'MyCase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Case Stages API, Cases API, Companies API, and 5 more. Tagged areas include Billing, Calendaring, Case Management, Client Portal, and Document Management.


  The MyCase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyCase''s developer surface includes getting-started guide, authentication, pricing, developer portal, documentation, support, engineering blog, and 37 more developer resources.'
plans:
- name: MyCase Plans Pricing
  plan_count: 2
  slug: mycase-plans-pricing
random_paper: 2
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: MyCase API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: mycase-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.87
  coverage:
    artifact_dirs: 30
    catalog_earned: 59.0
    catalog_earned_first_party: 8.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 19.7
    contract_quality: 65.0
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 4.8
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mycase/mycase-2026-08-17T083502.png
security:
- kind: authentication
  name: MyCase Authentication
  slug: mycase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MyCase Domain Security
  slug: mycase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mycase-create-document-and-view-folder
  slug: mycase-create-document-and-view-folder
  url: https://artifacts.apis.io/mycase/skills/mycase-create-document-and-view-folder.md
slug: mycase
tags:
- Billing
- Calendaring
- Case Management
- Client Portal
- Document Management
- Invoicing
- Law Firms
- Legal
- Legal Practice Management
- Legal Tech
- Matter Management
- OAuth
- Payments
- Practice Management
- Time Tracking
- Webhook
- Authentication
website: https://www.mycase.com/
---
