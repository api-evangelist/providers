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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Codehooks Agentic Access
  operation_count: 15
  slug: codehooks-agentic-access
  summary_line: 15 operations · 11 acting
api_count: 1
apis:
- description: 'Asynchronous CRUD lifecycle hooks (onBeforeCreate, onAfterCreate, onBeforeRead, onAfterRead, onBeforeUpdate, onAfterUpdate, onBeforeDelete, onAfterDelete) and queue worker processing (onQueueJob) for '
  name: Codehooks Events (AsyncAPI)
  slug: codehooks-events
- baseURL: https://{projectId}.api.codehooks.io/{space}
  baseurl_source: declared
  description: CRUD operations on NoSQL collection documents
  name: Codehooks Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in a collection
    question: How do I find documents in a collection that match a query?
  - id: createDocument
    intent: Create a document in a collection
    question: How do I add a new document to a collection?
  - id: getDocument
    intent: Get a document by ID
    question: How do I fetch one document by its ID?
  - id: replaceDocument
    intent: Replace a document by ID
    question: How do I overwrite an entire document with new data?
  - id: updateDocument
    intent: Patch a single record
    question: How do I update one record by its id in a Codehooks collection?
  - id: deleteDocument
    intent: Delete a document by ID
    question: How do I delete one document from a collection?
  - id: updateDocumentsByQuery
    intent: Patch several records matching a query
    question: How do I update every record in a collection matching a query?
  - id: deleteDocumentsByQuery
    intent: Delete many documents matching a query
    question: How do I delete all documents in a collection that match a condition?
  phrasing_ops: 9
  slug: codehooks-documents-api
- baseURL: https://{projectId}.api.codehooks.io/{space}
  baseurl_source: declared
  description: Fast key-value storage with optional TTL for caching and lookups
  name: Codehooks Key-Value Store API
  phrasing_intents:
  - id: getKeyValue
    intent: Get a value by key
    question: How do I read a value back from the key-value store by its key?
  - id: setKeyValue
    intent: Store a value under a key
    question: How do I store a value in the key-value store with a time-to-live?
  - id: deleteKeyValue
    intent: Delete a key-value pair
    question: How do I remove a key-value pair from the store?
  - id: incrementKeyValue
    intent: Increment a numeric value
    question: How do I atomically increase a numeric value stored in the key-value store?
  - id: decrementKeyValue
    intent: Decrement a numeric value
    question: How do I atomically reduce a numeric value in the key-value store?
  phrasing_ops: 5
  slug: codehooks-key-value-store-api
- baseURL: https://{projectId}.api.codehooks.io/{space}
  baseurl_source: declared
  description: Asynchronous job queue for worker processing
  name: Codehooks Queue API
  phrasing_intents:
  - id: enqueueJob
    intent: Add a job to a queue topic
    question: How do I push a job onto a queue topic for async processing?
  phrasing_ops: 1
  slug: codehooks-queue-api
artifact_total: 23
asyncapis:
- description: Asynchronous event API for Codehooks serverless backend hooks and queue workers. Covers CRUD lifecycle hooks triggered on collection document operations and asynchronous queue worker processing for na
  name: Codehooks Events API
  slug: codehooks-events-asyncapi
collections:
- collection_type: open
  name: Codehooks Database REST API
  slug: open-codehooks-database-rest-api
- collection_type: open
  name: Codehooks Database REST Documents API
  slug: open-codehooks-documents-api
- collection_type: open
  name: Codehooks Database REST Documents Key-Value Store API
  slug: open-codehooks-key-value-store-api
- collection_type: open
  name: Codehooks Database REST Documents Queue API
  slug: open-codehooks-queue-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/codehooks/overview
- group: commercial
  href: https://artifacts.apis.io/codehooks/plans/codehooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codehooks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codehooks/rate-limits/codehooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codehooks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codehooks/finops/codehooks-finops.yml
  title: ''
  type: FinOps
  url: finops/codehooks-finops.yml
- group: agent
  href: https://artifacts.apis.io/codehooks/agentic-access/codehooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codehooks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codehooks/security/codehooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codehooks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codehooks/authentication/codehooks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codehooks-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codehooks-io
- group: company
  title: ''
  type: Website
  url: https://codehooks.io/
- group: docs
  title: ''
  type: Documentation
  url: https://codehooks.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://codehooks.io/docs/quickstart-cli
- group: company
  title: ''
  type: Blog
  url: https://codehooks.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://codehooks.io/#pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/RestDB
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/codehooks-js
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codehooks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codehooks.io/privacy
- group: design
  href: https://artifacts.apis.io/codehooks/json-ld/codehooks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codehooks-context.jsonld
- group: docs
  href: https://artifacts.apis.io/codehooks/json-schema/codehooks-document-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/codehooks-document-schema.json
- group: docs
  href: https://artifacts.apis.io/codehooks/json-schema/codehooks-key-value-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/codehooks-key-value-schema.json
- group: docs
  href: https://artifacts.apis.io/codehooks/json-schema/codehooks-queue-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/codehooks-queue-job-schema.json
- group: design
  href: https://artifacts.apis.io/codehooks/rules/codehooks-rules.yml
  title: ''
  type: Spectral
  url: rules/codehooks-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://codehooks.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/codehooks/terms/codehooks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codehooks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codehooks/privacy/codehooks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codehooks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codehooks/eligibility/codehooks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codehooks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codehooks/ai-preferences/codehooks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codehooks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codehooks/data-license/codehooks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codehooks-data-license.yml
created: '2025-02-08'
description: Codehooks is a JavaScript-native serverless backend platform that bundles a NoSQL document database, key-value store, persistent queues with workers, CRON jobs, blob storage, frontend hosting, and an automatic CRUD REST API in a single CLI-deployable runtime. Developers write small Node.js handler files and Codehooks generates a secure REST API, OpenAPI documentation, and event hooks (onBefore/onAfter Create/Read/Update/Delete) without managing servers. The platform targets agent-native and AI backend use cases where simple, fast, MongoDB-style data access and event-driven automation matter.
finops:
- has_sources: true
  method: derived
  name: Codehooks Finops
  primary_unit: subscription
  service_category: ''
  slug: codehooks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codehooks.png
json_schemas:
- name: Codehooks Document
  property_count: 3
  slug: codehooks-document
- name: Codehooks Key-Value Entry
  property_count: 3
  slug: codehooks-key-value
- name: Codehooks Queue Job
  property_count: 6
  slug: codehooks-queue-job
jsonld:
- class_count: 3
  name: Codehooks Context
  property_count: 12
  slug: codehooks-context
layout: provider
modified: '2026-05-19'
name: Codehooks
nav: Providers
network: true
overview: 'Codehooks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events (AsyncAPI), Documents API, Key-Value Store API, and 1 more. Tagged areas include Backend, Database, Event, Hooks, and JavaScript.


  The Codehooks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Codehooks'' developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, GitHub presence, and 22 more developer resources.'
plans:
- name: Codehooks Plans Pricing
  plan_count: 3
  slug: codehooks-plans-pricing
- name: Codehooks Price Estimates
  plan_count: 0
  slug: codehooks-price-estimates
random_paper: 39
rate_limits:
- limit_count: 5
  name: Codehooks Rate Limits
  slug: codehooks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Codehooks — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: codehooks-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Codehooks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: codehooks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Codehooks API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 3
  slug: codehooks-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 13.6
    contract_quality: 63.9
    developer_ergonomics: 36.0
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codehooks/codehooks-2026-06-20T174700.png
security:
- kind: authentication
  name: Codehooks Authentication
  slug: codehooks-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Codehooks Domain Security
  slug: codehooks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: codehooks
tags:
- Backend
- Database
- Event
- Hooks
- JavaScript
- NoSQL
- Queues
- Serverless
- Webhook
- Workers
- Workflows
website: https://codehooks.io/
---
