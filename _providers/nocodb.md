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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: NocoDB Agentic Access
  operation_count: 32
  slug: nocodb-agentic-access
  summary_line: 32 operations · 21 acting
api_count: 2
apis:
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: File attachment operations
  name: NocoDB Attachments API
  phrasing_intents:
  - id: table-attachment-upload
    intent: Upload a file to a table
    question: How do I attach a file to a record in a NocoDB table?
  phrasing_ops: 1
  slug: nocodb-attachments-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Authentication and token management
  name: NocoDB Auth API
  phrasing_intents:
  - id: auth-user-signin
    intent: Sign in and get an auth token
    question: How do I authenticate a user with email and password to get an auth token?
  - id: auth-token-list
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: auth-token-create
    intent: Create an API token
    question: How do I generate a new API token for my user?
  - id: auth-token-delete
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 4
  slug: nocodb-auth-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Base (database) management operations
  name: NocoDB Bases API
  phrasing_intents:
  - id: base-list
    intent: List my NocoDB bases
    question: Which databases and workspaces can I access?
  - id: base-create
    intent: Create a new base
    question: How do I create a new database?
  - id: base-read
    intent: Get a base's details
    question: What are the details of one base?
  - id: base-update
    intent: Rename a base
    question: How do I rename an existing base?
  - id: base-delete
    intent: Delete a base and its data
    question: How do I delete a base and all its data?
  phrasing_ops: 5
  slug: nocodb-bases-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Field/column management operations
  name: NocoDB Fields API
  phrasing_intents:
  - id: field-list
    intent: List the fields of a table
    question: What columns exist in a particular table?
  - id: field-create
    intent: Add a column to a table
    question: How do I add a new column to a table?
  - id: field-update
    intent: Update a column's configuration
    question: Can I rename an existing column or change its type?
  - id: field-delete
    intent: Delete a column from a table
    question: How do I remove a column from a table?
  phrasing_ops: 4
  slug: nocodb-fields-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Webhook management operations
  name: NocoDB Hooks API
  phrasing_intents:
  - id: hook-list
    intent: List a table's webhooks
    question: Which webhooks are configured on a table?
  - id: hook-create
    intent: Create a webhook on a table
    question: How do I send a notification to a URL every time a record is created on a table?
  phrasing_ops: 2
  slug: nocodb-hooks-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Link relationship operations between records
  name: NocoDB Links API
  phrasing_intents:
  - id: table-row-links-list
    intent: List records linked to a field
    question: Which records are linked to a field on a record?
  - id: table-row-links-add
    intent: Link records to a field
    question: How do I link other records to a field on a record?
  - id: table-row-links-remove
    intent: Unlink records from a field
    question: How do I unlink records from a field?
  phrasing_ops: 3
  slug: nocodb-links-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: CRUD operations on table rows/records
  name: NocoDB Records API
  phrasing_intents:
  - id: table-row-list
    intent: List rows in a table
    question: How do I list all rows in a NocoDB table?
  - id: table-row-create
    intent: Insert a row into a table
    question: How do I insert a new row into a NocoDB table?
  - id: table-row-update
    intent: Bulk update rows in a table
    question: How do I update many rows in a table in one request?
  - id: table-row-delete
    intent: Bulk delete rows from a table
    question: How do I delete many rows from a table at once?
  - id: table-row-read
    intent: Read a single row by primary key
    question: How do I fetch one row from a table by its primary key?
  - id: table-row-update-single
    intent: Update a single row by primary key
    question: How do I update one row in a table by its primary key?
  - id: table-row-delete-single
    intent: Delete a record
    question: Can I delete one row by its primary key?
  phrasing_ops: 7
  slug: nocodb-records-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: Table management operations
  name: NocoDB Tables API
  phrasing_intents:
  - id: table-list
    intent: List the tables in a base
    question: Which tables exist in my NocoDB base?
  - id: table-create
    intent: Create a table in a base
    question: How do I add a new table to a base?
  - id: table-read
    intent: Get a table's fields and views
    question: What columns and views does a table have?
  - id: table-update
    intent: Rename a table or change its columns
    question: How do I rename a table?
  - id: table-delete
    intent: Delete a table and its records
    question: How do I delete a table along with all its records?
  phrasing_ops: 5
  slug: nocodb-tables-api
- baseURL: https://app.nocodb.com/api/v3
  baseurl_source: declared
  description: View management operations
  name: NocoDB Views API
  phrasing_intents:
  - id: view-list
    intent: List views of a table
    question: What views exist on a particular table?
  phrasing_ops: 1
  slug: nocodb-views-api
artifact_total: 40
collections:
- collection_type: postman
  name: NocoDB Data Attachments API
  slug: postman-nocodb-attachments-api
- collection_type: postman
  name: NocoDB Data Attachments Auth API
  slug: postman-nocodb-auth-api
- collection_type: postman
  name: NocoDB Data Attachments Bases API
  slug: postman-nocodb-bases-api
- collection_type: postman
  name: NocoDB Data Attachments Fields API
  slug: postman-nocodb-fields-api
- collection_type: postman
  name: NocoDB Data Attachments Hooks API
  slug: postman-nocodb-hooks-api
- collection_type: postman
  name: NocoDB Data Attachments Links API
  slug: postman-nocodb-links-api
- collection_type: postman
  name: NocoDB Data Attachments Records API
  slug: postman-nocodb-records-api
- collection_type: postman
  name: NocoDB Data Attachments Tables API
  slug: postman-nocodb-tables-api
- collection_type: postman
  name: NocoDB Data Attachments Views API
  slug: postman-nocodb-views-api
- collection_type: open
  name: NocoDB Data Attachments API
  slug: open-nocodb-attachments-api
- collection_type: open
  name: NocoDB Data Attachments Auth API
  slug: open-nocodb-auth-api
- collection_type: open
  name: NocoDB Data Attachments Bases API
  slug: open-nocodb-bases-api
- collection_type: open
  name: NocoDB Data Attachments Fields API
  slug: open-nocodb-fields-api
- collection_type: open
  name: NocoDB Data Attachments Hooks API
  slug: open-nocodb-hooks-api
- collection_type: open
  name: NocoDB Data Attachments Links API
  slug: open-nocodb-links-api
- collection_type: open
  name: NocoDB Data Attachments Records API
  slug: open-nocodb-records-api
- collection_type: open
  name: NocoDB Data Attachments Tables API
  slug: open-nocodb-tables-api
- collection_type: open
  name: NocoDB Data Attachments Views API
  slug: open-nocodb-views-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nocodb/overview
- group: agent
  href: https://artifacts.apis.io/nocodb/agentic-access/nocodb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nocodb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nocodb/security/nocodb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nocodb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nocodb/authentication/nocodb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nocodb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nocodb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nocodb.com/docs/product-docs/developer-resources/rest-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nocodb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nocodb
- group: company
  title: ''
  type: Blog
  url: https://nocodb.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nocodb.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nocodb.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://nocodb.com/changelog
- group: other
  title: ''
  type: X
  url: https://x.com/nocodb
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/nocodb-sdk
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/plans/nocodb-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/rate-limits/nocodb-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/finops/nocodb-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/vocabulary/nocodb-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/json-ld/nocodb-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/json-schema/nocodb-record-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/json-schema/nocodb-table-schema.json
- group: company
  title: ''
  type: Blog
  url: https://raw.githubusercontent.com/api-evangelist/nocodb/refs/heads/main/blogs/blogs.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nocodb/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nocodb/assistant-skills
created: '2026-06-12'
description: NocoDB is an open-source, self-hostable alternative to Airtable that turns any relational database — MySQL, PostgreSQL, Microsoft SQL Server, or SQLite — into a collaborative smart spreadsheet. It exposes a versioned REST API (v2 and v3) with separate Data APIs for record CRUD operations and Meta APIs for managing workspaces, bases, tables, fields, views, and attachments. Authentication is handled via API tokens or session auth tokens, with Swagger UI bundled into every instance for live exploration. NocoDB is available as a free community self-hosted deployment or as a managed cloud service with tiered plans ranging from Free to Enterprise.
examples:
- key_count: 4
  name: NocoDB Create Record Example
  slug: nocodb-create-record-example
- key_count: 4
  name: NocoDB List Records Example
  slug: nocodb-list-records-example
finops:
- has_sources: true
  method: derived
  name: NocoDB Finops
  primary_unit: seat
  service_category: ''
  slug: nocodb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nocodb.png
json_schemas:
- name: NocoDB Record
  property_count: 3
  slug: nocodb-record
- name: NocoDB Table
  property_count: 9
  slug: nocodb-table
jsonld:
- class_count: 9
  name: Nocodb Context
  property_count: 33
  slug: nocodb-context
layout: provider
modified: '2026-06-12'
name: NocoDB
nav: Providers
network: true
overview: 'NocoDB publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Attachments API, Auth API, Bases API, and 6 more. Tagged areas include Database, No-Code, Low-Code, Airtable Alternative, and Open Source.


  The NocoDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NocoDB''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 19 more developer resources.'
plans:
- name: NocoDB Plans Pricing
  plan_count: 15
  slug: nocodb-plans-pricing
- name: NocoDB Price Estimates
  plan_count: 0
  slug: nocodb-price-estimates
random_paper: 29
rate_limits:
- limit_count: 2
  name: NocoDB Rate Limits
  slug: nocodb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NocoDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nocodb-jsonschema-spectral-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.3
    catalog_earned_first_party: 12.0
    catalog_gap: 46.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 69.4
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nocodb/nocodb-2026-06-20T190347.png
security:
- kind: authentication
  name: NocoDB Authentication
  slug: nocodb-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NocoDB Domain Security
  slug: nocodb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nocodb
tags:
- Database
- No-Code
- Low-Code
- Airtable Alternative
- Open Source
- Spreadsheets
- REST API
- Self-Hosted
website: https://nocodb.com/
---
