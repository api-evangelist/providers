---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Twenty Agentic Access
  operation_count: 42
  slug: twenty-agentic-access
  summary_line: 42 operations · 25 acting
api_count: 2
apis:
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: spec
  description: Company CRM records
  name: Twenty Companies API
  slug: twenty-companies-api
- baseURL: https://api.twenty.com/rest/metadata
  baseurl_source: spec
  description: Custom field metadata management
  name: Twenty Fields API
  slug: twenty-fields-api
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: spec
  description: Note records associated with CRM objects
  name: Twenty Notes API
  slug: twenty-notes-api
- baseURL: https://api.twenty.com/rest/metadata
  baseurl_source: spec
  description: Custom object metadata management
  name: Twenty Objects API
  slug: twenty-objects-api
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: spec
  description: Opportunity/deal CRM records
  name: Twenty Opportunities API
  slug: twenty-opportunities-api
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: spec
  description: Person/contact CRM records
  name: Twenty People API
  slug: twenty-people-api
- baseURL: https://api.twenty.com/rest/metadata
  baseurl_source: spec
  description: Custom relation metadata management
  name: Twenty Relations API
  slug: twenty-relations-api
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: spec
  description: Task records associated with CRM objects
  name: Twenty Tasks API
  slug: twenty-tasks-api
- description: Auto-generated GraphQL API over the same workspace schema, exposing queries, mutations, batch upserts via plural object names, and relation traversal for the Core API (/graphql) and Metadata API (/met
  name: Twenty GraphQL API
  slug: twenty-crm-graphql-api
- baseURL: https://api.twenty.com/graphql
  baseurl_source: declared
  description: OpenAPI schema discovery
  name: Twenty Open API
  slug: twenty-open-api-api
artifact_total: 52
collections:
- collection_type: open
  name: Twenty Core companies API
  slug: open-twenty-companies-api
- collection_type: open
  name: Twenty Core companies fields API
  slug: open-twenty-fields-api
- collection_type: open
  name: Twenty Core companies notes API
  slug: open-twenty-notes-api
- collection_type: open
  name: Twenty Core companies objects API
  slug: open-twenty-objects-api
- collection_type: open
  name: Twenty Core companies openapi API
  slug: open-twenty-openapi-api
- collection_type: open
  name: Twenty Core companies opportunities API
  slug: open-twenty-opportunities-api
- collection_type: open
  name: Twenty Core companies people API
  slug: open-twenty-people-api
- collection_type: open
  name: Twenty Core companies relations API
  slug: open-twenty-relations-api
- collection_type: open
  name: Twenty Core companies tasks API
  slug: open-twenty-tasks-api
common:
- group: other
  href: https://artifacts.apis.io/twenty/capabilities/twenty-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/twenty-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twenty/agentic-access/twenty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twenty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/twenty/security/twenty-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/twenty-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/twenty/security/twenty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twenty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/twenty/authentication/twenty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twenty-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://twenty.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twenty.com/developers/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/twentyhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twenty
- group: company
  title: ''
  type: Blog
  url: https://twenty.com/releases
- group: company
  title: ''
  type: BlogRSS
  url: https://github.com/twentyhq/twenty/releases.atom
- group: design
  href: https://artifacts.apis.io/twenty/vocabulary/twenty-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twenty-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/twenty/json-ld/twenty-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/twenty-context.jsonld
- group: commercial
  title: ''
  type: Pricing
  url: https://twenty.com/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/twentycrm
- group: commercial
  href: https://artifacts.apis.io/twenty/plans/twenty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twenty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/twenty/rate-limits/twenty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twenty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twenty/finops/twenty-finops.yml
  title: ''
  type: FinOps
  url: finops/twenty-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twenty.com/
created: 2026-06-12
description: Twenty is an open-source CRM platform built as a modern alternative to Salesforce, designed for teams that need flexibility, data ownership, and a contemporary developer experience. It provides REST and GraphQL APIs covering core CRM operations such as managing companies, people, opportunities, notes, tasks, and fully customizable objects. Developers can extend Twenty with custom objects, server-side logic, UI components, and AI agents as TypeScript packages, all surfaced through the same API surface. The platform is available as a cloud service or as a self-hosted deployment via Docker Compose, giving teams full control over their data residency and infrastructure.
examples:
- key_count: 4
  name: Twenty Create Company
  slug: twenty-create-company
- key_count: 3
  name: Twenty Create Custom Object
  slug: twenty-create-custom-object
- key_count: 4
  name: Twenty List Companies
  slug: twenty-list-companies
finops:
- has_sources: false
  method: generated
  name: Twenty Finops
  primary_unit: ''
  service_category: ''
  slug: twenty-finops
  template: true
graphqls:
- description: 'Twenty exposes two GraphQL endpoints for every workspace: the Core API at `/graphql` and the Metadata API at `/metadata`. The Core API is schema-per-tenant — the types and fields available at query ti'
  name: Twenty CRM GraphQL API
  slug: twenty-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twenty.png
json_schemas:
- name: Company
  property_count: 13
  slug: twenty-company
- name: DeleteResponse
  property_count: 1
  slug: twenty-delete-response
- name: FieldMetadataInput
  property_count: 9
  slug: twenty-field-metadata-input
- name: FieldMetadataListResponse
  property_count: 1
  slug: twenty-field-metadata-list-response
- name: FieldMetadataResponse
  property_count: 1
  slug: twenty-field-metadata-response
- name: NoteInput
  property_count: 2
  slug: twenty-note-input
- name: NoteListResponse
  property_count: 1
  slug: twenty-note-list-response
- name: NoteResponse
  property_count: 1
  slug: twenty-note-response
- name: ObjectMetadataInput
  property_count: 7
  slug: twenty-object-metadata-input
- name: ObjectMetadataListResponse
  property_count: 1
  slug: twenty-object-metadata-list-response
- name: ObjectMetadataResponse
  property_count: 1
  slug: twenty-object-metadata-response
- name: Opportunity
  property_count: 14
  slug: twenty-opportunity
- name: Person
  property_count: 13
  slug: twenty-person
- name: RelationMetadataInput
  property_count: 9
  slug: twenty-relation-metadata-input
- name: RelationMetadataListResponse
  property_count: 1
  slug: twenty-relation-metadata-list-response
- name: RelationMetadataResponse
  property_count: 1
  slug: twenty-relation-metadata-response
- name: TaskInput
  property_count: 5
  slug: twenty-task-input
- name: TaskListResponse
  property_count: 1
  slug: twenty-task-list-response
- name: TaskResponse
  property_count: 1
  slug: twenty-task-response
jsonld:
- class_count: 2
  name: Twenty Context
  property_count: 19
  slug: twenty-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.twenty.com over HTTP.
  name: Twenty MCP Server
  slug: twenty
modified: '2026-06-12'
name: Twenty
nav: Providers
network: true
overview: 'Twenty publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Companies API, Fields API, Notes API, and 7 more. Tagged areas include CRM, Open Source, REST, GraphQL, and Webhook.


  The Twenty catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Twenty''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Twenty Plans Pricing
  plan_count: 3
  slug: twenty-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Twenty Rate Limits
  slug: twenty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Twenty — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: twenty-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 75.2
    developer_ergonomics: 30.2
    discoverability: 58.3
    operational_transparency: 21.4
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/twenty/twenty-2026-06-20T195948.png
security:
- kind: authentication
  name: Twenty Authentication
  slug: twenty-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Twenty Domain Security
  slug: twenty-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Twenty Vulnerability Disclosure
  slug: twenty-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: twenty
tags:
- CRM
- Open Source
- REST
- GraphQL
- Webhook
- Self-Hosted
- Companies
- People
- Opportunities
- Workflows
- AI Agents
- Custom Objects
website: https://twenty.com
---
