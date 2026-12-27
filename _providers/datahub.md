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
    agent_skills: partial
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: DataHub Agentic Access
  operation_count: 7
  slug: datahub-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: 'Primary API for querying and mutating metadata in DataHub. The GraphQL API serves as the main public API for the platform and can be used to fetch and update metadata programmatically in the language '
  name: DataHub GraphQL API
  slug: datahub-graphql-api
- description: The Rest.li API represents the underlying persistence layer and exposes the raw PDL models used in storage. It powers the GraphQL API under the hood and is used for system-specific ingestion of metada
  name: DataHub REST API
  slug: datahub-rest-api
- description: 'Python client for interacting with DataHub. The acryl-datahub package provides a CLI and SDK for DataHub, including REST and Kafka emitter APIs for pushing metadata programmatically. It is one of the '
  name: DataHub Python SDK
  slug: datahub-python-sdk
- description: Java client for interacting with DataHub. The io.acryl datahub-client package offers REST emitter APIs that can be used to emit metadata from JVM-based systems. It supports all major DataHub entity ty
  name: DataHub Java SDK
  slug: datahub-java-sdk
- description: Command line tool for interacting with DataHub. The datahub CLI allows you to perform common operations including metadata ingestion, entity management, and system administration from the command line
  name: DataHub CLI
  slug: datahub-cli
- baseURL: https://pypi.org/project/acryl-datahub-actions/
  baseurl_source: declared
  description: Event-driven framework for responding to real-time changes in the DataHub metadata graph. The Actions Framework allows you to configure event sources, transformations, and actions using YAML configura
  name: DataHub Actions Framework
  slug: datahub-actions-framework
- baseURL: http://localhost:8080/api/graphql
  baseurl_source: declared
  description: Batch operations for fetching multiple entities and their aspects in a single request. Supports version-specific retrieval and conditional writes.
  name: DataHub Batch API
  phrasing_intents:
  - id: batchGetEntities
    intent: Fetch many entities of one type
    question: How do I fetch several datasets or users in one request?
  phrasing_ops: 1
  slug: datahub-batch-api
- baseURL: http://localhost:8080/api/graphql
  baseurl_source: declared
  description: 'Read, write, and delete metadata entities in the DataHub metadata graph. The entities endpoints support upserting entity-aspect pairs, retrieving the latest aspects for a given entity, and performing '
  name: DataHub Entities API
  phrasing_intents:
  - id: upsertEntities
    intent: Create or update entity aspects
    question: How do I create or update aspects of a metadata entity?
  - id: deleteEntities
    intent: Delete entities
    question: How do I delete an entity from the metadata graph?
  - id: getEntityLatestAspects
    intent: Get the latest aspects of entities
    question: What aspects does an entity have right now?
  phrasing_ops: 3
  slug: datahub-entities-api
- baseURL: http://localhost:8080/api/graphql
  baseurl_source: declared
  description: Write metadata events using the standard platform format. Provides an alternative ingestion path for emitting metadata change proposals to the DataHub metadata graph.
  name: DataHub Platform API
  phrasing_intents:
  - id: emitPlatformEvents
    intent: Emit platform metadata events
    question: How do I send metadata change proposals to the DataHub graph?
  phrasing_ops: 1
  slug: datahub-platform-api
- baseURL: http://localhost:8080/api/graphql
  baseurl_source: declared
  description: Query the relationship graph to navigate connections between entities. Supports filtering by relationship type and traversal direction (incoming or outgoing) from a given entity URN.
  name: DataHub Relationships API
  phrasing_intents:
  - id: getRelationships
    intent: Query relationships between entities
    question: How do I find the owners of a dataset in DataHub?
  phrasing_ops: 1
  slug: datahub-relationships-api
- baseURL: http://localhost:8080/api/graphql
  baseurl_source: declared
  description: Query the versioned history of entity aspects over time. Useful for tracking schema changes, documentation updates, and other temporal metadata modifications for a given entity.
  name: DataHub Timeline API
  phrasing_intents:
  - id: getTimeline
    intent: Query an entity's aspect history over time
    question: How do I see the change history of a dataset's schema or documentation?
  phrasing_ops: 1
  slug: datahub-timeline-api
arazzos:
- description: Confirm a dataset, attach glossary terms via its glossaryTerms aspect, then review the change in the entity timeline.
  name: DataHub Add Glossary Terms to a Dataset
  slug: datahub-add-glossary-terms-workflow
- description: Write an ownership aspect onto a dataset, then read it back to verify the owners were recorded.
  name: DataHub Assign Dataset Ownership
  slug: datahub-assign-ownership-workflow
- description: Confirm a dataset, check it has no downstream dependents, then soft delete it from the metadata graph.
  name: DataHub Decommission a Dataset
  slug: datahub-decommission-dataset-workflow
- description: Emit a metadata change proposal through the platform ingestion path, then read the entity back and review its timeline.
  name: DataHub Emit Platform Event and Audit
  slug: datahub-emit-and-audit-workflow
- description: Confirm a dataset exists, then write its globalTags aspect to apply governance tags.
  name: DataHub Tag a Dataset
  slug: datahub-tag-dataset-workflow
- description: Confirm a dataset, query its downstream relationships, then batch fetch the related datasets' aspects.
  name: DataHub Trace Dataset Lineage
  slug: datahub-trace-lineage-workflow
- description: Write a dataset's properties aspect into the metadata graph, then read the entity back to confirm the write landed.
  name: DataHub Upsert Dataset and Verify
  slug: datahub-upsert-dataset-workflow
artifact_total: 53
asyncapis:
- description: Event-driven interface for responding to real-time changes in the DataHub metadata graph. The Actions Framework consumes Metadata Change Log events and Platform Events from Kafka topics, enabling seam
  name: DataHub Actions Framework Events
  slug: datahub-actions-asyncapi
collections:
- collection_type: postman
  name: DataHub OpenAPI
  slug: postman-datahub-openapi
- collection_type: open
  name: DataHub Open Batch API
  slug: open-datahub-batch-api
- collection_type: open
  name: DataHub Open Batch Entities API
  slug: open-datahub-entities-api
- collection_type: open
  name: DataHub OpenAPI
  slug: open-datahub-openapi
- collection_type: open
  name: DataHub Open Batch Platform API
  slug: open-datahub-platform-api
- collection_type: open
  name: DataHub Open Batch Relationships API
  slug: open-datahub-relationships-api
- collection_type: open
  name: DataHub Open Batch Timeline API
  slug: open-datahub-timeline-api
common:
- group: commercial
  href: https://artifacts.apis.io/datahub/plans/datahub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datahub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datahub/rate-limits/datahub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datahub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datahub/finops/datahub-finops.yml
  title: ''
  type: FinOps
  url: finops/datahub-finops.yml
- group: other
  href: https://artifacts.apis.io/datahub/capabilities/datahub-capability-edges.yml
  title: DataHub Business Capability Map
  type: CapabilityMap
  url: capabilities/datahub-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/datahub-project/datahub/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/datahub-project/datahub/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/datahub-project/datahub/blob/master/docs/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/datahub-project/datahub/blob/master/docs/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/datahub-project/datahub/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/datahub/agentic-access/datahub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datahub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datahub/security/datahub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datahub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datahub/authentication/datahub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datahub-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/datahub/overview
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-add-glossary-terms-workflow.yml
  title: DataHub Add Glossary Terms to a Dataset
  type: Arazzo
  url: arazzo/datahub-add-glossary-terms-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-assign-ownership-workflow.yml
  title: DataHub Assign Dataset Ownership
  type: Arazzo
  url: arazzo/datahub-assign-ownership-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-decommission-dataset-workflow.yml
  title: DataHub Decommission a Dataset
  type: Arazzo
  url: arazzo/datahub-decommission-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-emit-and-audit-workflow.yml
  title: DataHub Emit Platform Event and Audit
  type: Arazzo
  url: arazzo/datahub-emit-and-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-tag-dataset-workflow.yml
  title: DataHub Tag a Dataset
  type: Arazzo
  url: arazzo/datahub-tag-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-trace-lineage-workflow.yml
  title: DataHub Trace Dataset Lineage
  type: Arazzo
  url: arazzo/datahub-trace-lineage-workflow.yml
- group: design
  href: https://artifacts.apis.io/datahub/arazzo/datahub-upsert-dataset-workflow.yml
  title: DataHub Upsert Dataset and Verify
  type: Arazzo
  url: arazzo/datahub-upsert-dataset-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://datahub.com
- group: start
  title: ''
  type: Portal
  url: https://docs.datahub.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datahub.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datahub.com/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.datahub.com/docs/authentication
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/datahub-project/datahub
- group: operate
  title: ''
  type: Slack
  url: https://slack.datahubproject.io
- group: company
  title: ''
  type: Blog
  url: https://datahub.com/blog/
- group: start
  title: ''
  type: Demo
  url: https://demo.datahubproject.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/datahub-project/datahub/releases
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datahub.com
- group: operate
  title: ''
  type: Community
  url: https://forum.datahubproject.io/
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@datahubproject
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datahub-cloud
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datahub.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://docs.datahub.com/docs/security_stance
- group: design
  href: https://artifacts.apis.io/datahub/json-ld/datahub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datahub-context.jsonld
- group: design
  href: https://artifacts.apis.io/datahub/vocabulary/datahub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datahub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datahub/rules/datahub-rules.yml
  title: ''
  type: Rules
  url: rules/datahub-rules.yml
- group: commercial
  href: https://artifacts.apis.io/datahub/terms/datahub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datahub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datahub/privacy/datahub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datahub-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/datahub/data-license/datahub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datahub-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datahub-project/datahub-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datahub-project/analytics-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datahub-project/datahub-cloud-ai-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datahub-project/datahub-context
created: '2024-01-15'
description: DataHub is LinkedIn's generalized metadata search and discovery platform, providing a unified data catalog, lineage graph, governance tooling, and event-driven Actions Framework. It exposes GraphQL, OpenAPI, and Rest.li APIs along with Python and Java SDKs and a CLI for metadata ingestion.
finops:
- has_sources: true
  method: generated
  name: DataHub Finops
  primary_unit: ''
  service_category: Data Catalog
  slug: datahub-finops
  template: false
graphqls:
- description: 'Primary API for querying and mutating metadata in DataHub. The GraphQL API serves as the main public API for the platform and can be used to fetch and update metadata programmatically in the language '
  name: DataHub GraphQL API
  slug: datahub-graphql
image: https://datahubproject.io/img/datahub-logo.svg
json_schemas:
- name: AspectValue
  property_count: 3
  slug: datahub-aspectvalue
- name: AuditStamp
  property_count: 2
  slug: datahub-auditstamp
- name: BatchGetRequest
  property_count: 2
  slug: datahub-batchgetrequest
- name: ChangeEvent
  property_count: 4
  slug: datahub-changeevent
- name: ChangeTransaction
  property_count: 4
  slug: datahub-changetransaction
- name: EntityAspectRequest
  property_count: 4
  slug: datahub-entityaspectrequest
- name: EntityAspectResponse
  property_count: 3
  slug: datahub-entityaspectresponse
- name: Error
  property_count: 3
  slug: datahub-error
- name: DataHub Metadata Change Log Event
  property_count: 8
  slug: datahub-metadata-change-log-event
- name: MetadataChangeProposal
  property_count: 6
  slug: datahub-metadatachangeproposal
- name: Relationship
  property_count: 3
  slug: datahub-relationship
- name: RelationshipsResponse
  property_count: 4
  slug: datahub-relationshipsresponse
- name: SystemMetadata
  property_count: 4
  slug: datahub-systemmetadata
- name: TimelineResponse
  property_count: 1
  slug: datahub-timelineresponse
json_structures:
- name: DataHub Structure
  property_count: 0
  slug: datahub-structure
jsonld:
- class_count: 0
  name: Datahub Context
  property_count: 9
  slug: datahub-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datahub.com over HTTP.
  name: DataHub MCP Server
  slug: datahub
modified: '2026-05-19'
name: DataHub
nav: Providers
network: true
overview: 'DataHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Actions Framework, Batch API, Entities API, and 8 more. Tagged areas include Data Catalog, Data Discovery, Data Governance, Data Lineage, and Metadata.


  The DataHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  DataHub''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, YouTube channel, and 39 more developer resources.'
plans:
- name: DataHub Plans Pricing
  plan_count: 2
  slug: datahub-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: DataHub Rate Limits
  slug: datahub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: DataHub — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: datahub-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DataHub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: datahub-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: DataHub API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: datahub-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: base
      contribution: 4.57
      facet: open_source
      score: 98.4
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.73
  coverage:
    artifact_dirs: 35
    catalog_earned: 55.4
    catalog_earned_first_party: 0.0
    catalog_gap: 59.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 65.6
    developer_ergonomics: 77.2
    discoverability: 66.7
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 98.4
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/datahub/datahub-2026-06-20T175643.png
security:
- kind: authentication
  name: DataHub Authentication
  slug: datahub-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataHub Domain Security
  slug: datahub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: datahub
tags:
- Data Catalog
- Data Discovery
- Data Governance
- Data Lineage
- Metadata
- Real-Time
website: https://datahub.com
---
