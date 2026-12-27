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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Artie Agentic Access
  operation_count: 93
  slug: artie-agentic-access
  summary_line: 93 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Column Hashing Salts API from Artie — 3 operation(s) for column hashing salts.
  name: Artie Column Hashing Salts API
  phrasing_intents:
  - id: column_hashing_salt_list
    intent: List column hashing salts
    question: Which column hashing salts does my company have?
  - id: column_hashing_salt_create
    intent: Create a column hashing salt
    question: How do I add a new salt for column hashing?
  - id: column_hashing_salt_delete
    intent: Delete a column hashing salt
    question: How do I remove a column hashing salt?
  - id: column_hashing_salt_detail
    intent: Get a column hashing salt
    question: What is the decrypted value of a column hashing salt?
  - id: column_hashing_salt_update
    intent: Update a column hashing salt
    question: Can I rename a column hashing salt?
  - id: column_hashing_salt_preview
    intent: Preview a column hashing salt
    question: How do I test a column hashing salt against a sample value?
  phrasing_ops: 6
  slug: artie-column-hashing-salts-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Connectors API from Artie — 14 operation(s) for connectors.
  name: Artie Connectors API
  phrasing_intents:
  - id: connector_list
    intent: List source and destination connectors
    question: Which source and destination connectors are configured for my company?
  - id: connector_create
    intent: Create a source or destination connector
    question: How do I create a new source connector for my data pipelines?
  - id: connector_delete
    intent: Delete a connector
    question: How do I permanently remove a connector and stop its pipelines?
  - id: connector_detail
    intent: Get a saved connector's configuration
    question: What type, label and shared config does a saved connector have?
  - id: connector_update
    intent: Update an existing connector
    question: How do I change the credentials or replication settings of a connector that is already running?
  - id: connector_fetch_databases
    intent: List databases on a saved connector
    question: Which databases are available on a saved connector?
  - id: connector_fetch_table_detail
    intent: Get metadata for a table on a saved connector
    question: What are the column types and primary key of a table on a saved connector?
  - id: connector_generate_shadow_script
    intent: Generate Oracle shadow table SQL
    question: How do I create shadow tables for Oracle change data capture?
  phrasing_ops: 22
  slug: artie-connectors-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Data Catalog API from Artie — 1 operation(s) for data catalog.
  name: Artie Data Catalog API
  phrasing_intents:
  - id: data_catalog_search
    intent: Search the data catalog
    question: How do I find data assets by name or description?
  phrasing_ops: 1
  slug: artie-data-catalog-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Encryption Keys API from Artie — 2 operation(s) for encryption keys.
  name: Artie Encryption Keys API
  phrasing_intents:
  - id: encryption_key_list
    intent: List encryption keys
    question: Which encryption keys does my company have?
  - id: encryption_key_create
    intent: Create an encryption key
    question: How do I add a new encryption key to Artie?
  - id: encryption_key_delete
    intent: Delete an encryption key
    question: How do I delete an encryption key?
  - id: encryption_key_detail
    intent: Get an encryption key's decrypted value
    question: Can I see the decrypted value of an encryption key?
  - id: encryption_key_update
    intent: Rename or redescribe an encryption key
    question: Can I rename an existing encryption key?
  phrasing_ops: 5
  slug: artie-encryption-keys-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Ingestion API Keys API from Artie — 2 operation(s) for ingestion api keys.
  name: Artie Ingestion API Keys API
  phrasing_intents:
  - id: ingestion_api_key_create
    intent: Create an ingestion API key
    question: How do I generate an API key for a source reader?
  - id: ingestion_api_key_delete
    intent: Delete an ingestion API key
    question: How do I revoke an ingestion API key?
  - id: ingestion_api_key_update
    intent: Rotate or rename an ingestion key
    question: Can I rotate an existing ingestion API key?
  phrasing_ops: 3
  slug: artie-ingestion-api-keys-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Pipelines API from Artie — 10 operation(s) for pipelines.
  name: Artie Pipelines API
  phrasing_intents:
  - id: pipeline_list
    intent: List data pipelines
    question: Which data pipelines does my company have set up?
  - id: pipeline_create
    intent: Create a pipeline on an existing source reader
    question: How do I attach a pipeline to a source reader that already has one?
  - id: pipeline_delete
    intent: Delete a pipeline
    question: How do I delete a pipeline by UUID?
  - id: pipeline_detail
    intent: Get a pipeline's configuration
    question: What tables, destination and source reader does a pipeline use?
  - id: pipeline_update
    intent: Replace a pipeline's configuration
    question: How do I fully replace a pipeline's configuration by UUID?
  - id: pipeline_trigger_automatic_schema_changes
    intent: Enqueue automatic schema changes
    question: How do I trigger automatic schema changes for a pipeline?
  - id: pipeline_backfill_tables
    intent: Backfill tables in a pipeline
    question: How do I backfill specific tables in a pipeline?
  - id: pipeline_cancel_backfill_tables
    intent: Cancel a pipeline's backfill
    question: How do I stop backfilling for certain tables?
  phrasing_ops: 17
  slug: artie-pipelines-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The PrivateLink Connections API from Artie — 2 operation(s) for privatelink connections.
  name: Artie PrivateLink Connections API
  phrasing_intents:
  - id: private_link_connection_create
    intent: Create a PrivateLink connection
    question: How do I connect my cloud VPC to Artie over a PrivateLink?
  - id: private_link_connection_delete
    intent: Delete a PrivateLink connection
    question: How do I permanently remove a PrivateLink connection?
  - id: private_link_connection_detail
    intent: Get a PrivateLink connection
    question: What is the status of my PrivateLink connection?
  - id: private_link_connection_update
    intent: Update a PrivateLink connection
    question: Can I rename an existing PrivateLink connection?
  phrasing_ops: 4
  slug: artie-privatelink-connections-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Source Readers API from Artie — 5 operation(s) for source readers.
  name: Artie Source Readers API
  phrasing_intents:
  - id: source_reader_list
    intent: List source readers
    question: Which source readers are configured for my company?
  - id: source_reader_create
    intent: Create a source reader
    question: How do I create a new source reader for a connector?
  - id: source_reader_delete
    intent: Delete a source reader
    question: How do I permanently delete a source reader?
  - id: source_reader_detail
    intent: Get a source reader
    question: What database and tables config does a source reader have?
  - id: source_reader_update
    intent: Update a source reader
    question: How do I change the tables config of an existing source reader?
  - id: source_reader_deploy
    intent: Deploy a shared source reader
    question: How do I deploy a shared source reader to the data plane?
  - id: source_reader_update_status
    intent: Pause or resume a shared source reader
    question: How do I pause a shared source reader?
  - id: source_reader_validate_unsaved
    intent: Validate a source reader config without saving
    question: Can I check a source reader config for errors before saving it?
  phrasing_ops: 8
  slug: artie-source-readers-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The SSH Tunnels API from Artie — 2 operation(s) for ssh tunnels.
  name: Artie SSH Tunnels API
  phrasing_intents:
  - id: ssh_tunnel_create
    intent: Create an SSH tunnel
    question: How do I set up a new SSH tunnel to a host?
  - id: ssh_tunnel_delete
    intent: Delete an SSH tunnel
    question: How do I permanently delete an SSH tunnel?
  - id: ssh_tunnel_detail
    intent: Get an SSH tunnel's details
    question: What host, port and username does an SSH tunnel use?
  - id: ssh_tunnel_update
    intent: Update an SSH tunnel
    question: How do I change the host or port of an existing SSH tunnel?
  phrasing_ops: 4
  slug: artie-ssh-tunnels-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Artie API API from Artie — 0 operation(s) for artie api.
  name: Artie API
  slug: artie-artie-api-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Company API from Artie — 1 operation(s) for company.
  name: Artie Company API
  phrasing_intents:
  - id: company_trigger_automatic_schema_changes
    intent: Enqueue automatic schema changes
    question: How do I trigger automatic schema changes for all running pipelines?
  phrasing_ops: 1
  slug: artie-company-api
- baseURL: https://api.artie.com
  baseurl_source: declared
  description: The Kafka Clusters API from Artie — 19 operation(s) for kafka clusters.
  name: Artie Kafka Clusters API
  phrasing_intents:
  - id: kafka_cluster_list
    intent: List Kafka clusters
    question: Which Kafka clusters does my company own?
  - id: kafka_cluster_detail
    intent: Get a Kafka cluster
    question: What are the details of one Kafka cluster?
  - id: kafka_admin_user_create
    intent: Create an admin Kafka user
    question: How do I create an admin-profile Kafka user for a cluster?
  - id: kafka_admin_user_delete
    intent: Delete an admin Kafka user
    question: How do I revoke an admin Kafka user's ACLs and credentials?
  - id: kafka_admin_user_credentials
    intent: Get an admin Kafka user's password
    question: Where do I get the password for an admin Kafka user?
  - id: kafka_consumer_group_list
    intent: List consumer groups
    question: Which consumer groups exist on my Kafka cluster?
  - id: kafka_consumer_group_detail
    intent: Get a consumer group's lag
    question: How far behind are the members of a consumer group?
  - id: kafka_cluster_metrics_graph
    intent: Get Kafka broker and topic metrics
    question: What CPU user and system metrics does my Kafka cluster show?
  phrasing_ops: 22
  slug: artie-kafka-clusters-api
artifact_total: 32
asyncapis:
- description: Webhook event surface for Artie, derived from the webhook payload schemas published in the Artie OpenAPI. Artie POSTs an Event Payload (PayloadsWebhookEnvelope / discriminated by the `event` field) to
  name: Artie Webhooks
  slug: artie-webhooks-asyncapi
collections:
- collection_type: open
  name: Artie Column Hashing Salts API
  slug: open-artie-column-hashing-salts-api
- collection_type: open
  name: Artie Column Hashing Salts Connectors API
  slug: open-artie-connectors-api
- collection_type: open
  name: Artie Column Hashing Salts Data Catalog API
  slug: open-artie-data-catalog-api
- collection_type: open
  name: Artie Column Hashing Salts Encryption Keys API
  slug: open-artie-encryption-keys-api
- collection_type: open
  name: Artie Column Hashing Salts Ingestion API Keys API
  slug: open-artie-ingestion-api-keys-api
- collection_type: open
  name: Artie Column Hashing Salts Pipelines API
  slug: open-artie-pipelines-api
- collection_type: open
  name: Artie Column Hashing Salts PrivateLink Connections API
  slug: open-artie-privatelink-connections-api
- collection_type: open
  name: Artie Column Hashing Salts Source Readers API
  slug: open-artie-source-readers-api
- collection_type: open
  name: Artie Column Hashing Salts SSH Tunnels API
  slug: open-artie-ssh-tunnels-api
common:
- group: commercial
  href: https://artifacts.apis.io/artie/plans/artie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artie-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/artie/capabilities/artie-capability-edges.yml
  title: Artie Business Capability Map
  type: CapabilityMap
  url: capabilities/artie-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/artie/overlays/artie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/artie-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/artie/security/artie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/artie/authentication/artie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artie-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.artie.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.artie.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.artie.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.artie.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.artie.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.artie.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.artie.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artie-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.artie.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.artie.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.artie.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artie.com/docs/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artie.com/docs/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.artie.com/
- group: agent
  href: https://artifacts.apis.io/artie/llms/artie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artie-llms.txt
- group: build
  href: https://artifacts.apis.io/artie/packages/artie-packages.yml
  title: ''
  type: Packages
  url: packages/artie-packages.yml
- group: build
  href: https://artifacts.apis.io/artie/cli/artie-cli.yml
  title: ''
  type: CLI
  url: cli/artie-cli.yml
- group: agent
  href: https://artifacts.apis.io/artie/mcp/artie-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/artie-mcp.yml
- group: design
  href: https://artifacts.apis.io/artie/conventions/artie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artie-conventions.yml
- group: design
  href: https://artifacts.apis.io/artie/errors/artie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artie/lifecycle/artie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artie-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/artie/changelog/artie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/artie-changelog.yml
- group: design
  href: https://artifacts.apis.io/artie/conformance/artie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artie-conformance.yml
- group: design
  href: https://artifacts.apis.io/artie/data-model/artie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artie-data-model.yml
- group: docs
  href: https://artifacts.apis.io/artie/asyncapi/artie-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/artie-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/artie/asyncapi/artie-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/artie-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/artie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/artie/agentic-access/artie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artie-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/artie/ai-catalog/artie-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/artie-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/artie/terms/artie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artie/privacy/artie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artie/compliance/artie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/artie-compliance.yml
- group: other
  href: https://artifacts.apis.io/artie/eligibility/artie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/artie/data-license/artie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artie-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/artie-labs/artie-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.artie.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://artie.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Artie is a real-time data replication platform that streams database changes to cloud data warehouses and lakehouses with sub-minute latency and exactly-once delivery. It captures change data (CDC) from sources such as PostgreSQL, MySQL, MongoDB, Oracle, and DynamoDB and continuously merges them into destinations including Snowflake, BigQuery, Databricks, Redshift, and Apache Iceberg, eliminating the need to build and operate Kafka or Debezium infrastructure. Artie handles advanced backfills, schema evolution, column-level encryption and hashing, data catalog search, PrivateLink/SSH connectivity, and observability, and exposes a REST API plus a webhook event stream so teams can programmatically manage pipelines, connectors, and source readers. Artie is venture-backed by Canaan Partners and General Catalyst.
finops:
- has_sources: true
  method: derived
  name: Artie Finops
  primary_unit: billable rows
  service_category: ''
  slug: artie-finops
  template: false
image: https://avatars.githubusercontent.com/artie-labs
layout: provider
modified: '2026-09-16'
name: Artie
nav: Providers
network: true
overview: 'Artie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Column Hashing Salts API, Connectors API, Data Catalog API, and 9 more. Tagged areas include Company, Data Replication, Change Data Capture, Data Integration, and ETL.


  The Artie catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Artie''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Artie Plans Pricing
  plan_count: 3
  slug: artie-plans-pricing
- name: Artie Price Estimates
  plan_count: 0
  slug: artie-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Artie API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 7
  slug: artie-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.52
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 67.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/artie/artie-2026-07-25T201330.png
security:
- kind: authentication
  name: Artie Authentication
  slug: artie-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Artie Domain Security
  slug: artie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create and start a replication pipeline
  slug: artie-create-and-start-pipeline
  url: https://artifacts.apis.io/artie/skills/artie-create-and-start-pipeline.md
- name: Search the data catalog
  slug: artie-search-data-catalog
  url: https://artifacts.apis.io/artie/skills/artie-search-data-catalog.md
- name: Configure column encryption and hashing
  slug: artie-secure-columns
  url: https://artifacts.apis.io/artie/skills/artie-secure-columns.md
slug: artie
tags:
- Company
- Data Replication
- Change Data Capture
- Data Integration
- ETL
- Streaming
- Database
- Data Warehouse
- Data Engineering
website: https://www.artie.com
---
