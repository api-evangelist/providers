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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 58.3
  scored_at: '2026-12-26'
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
- baseURL: https://api.twenty.com/rest/core
  baseurl_source: declared
  description: OpenAPI schema discovery
  name: Twenty Open API
  slug: twenty-open-api-api
artifact_total: 59
asyncapis:
- description: ''
  name: Twenty Webhooks
  slug: twenty-webhooks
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
- group: design
  href: https://artifacts.apis.io/twenty/rules/twenty-rules.yml
  title: ''
  type: Spectral
  url: rules/twenty-rules.yml
- group: design
  href: https://artifacts.apis.io/twenty/rules/twenty-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/twenty-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/twenty/json-ld/twenty-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twenty-context.jsonld
- group: agent
  href: https://artifacts.apis.io/twenty/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/twenty/asyncapi/twenty-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/twenty-webhooks.yml
- group: design
  href: https://artifacts.apis.io/twenty/data-model/twenty-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twenty-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/twentyhq/twenty/security/policy
- group: design
  href: https://artifacts.apis.io/twenty/errors/twenty-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twenty-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twenty/conformance/twenty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twenty-conformance.yml
- group: other
  href: https://artifacts.apis.io/twenty/overlays/twenty-open-api-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/twenty-open-api-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/twenty/llms/twenty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twenty-llms.txt
- group: other
  href: https://artifacts.apis.io/twenty/a2a/twenty-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/twenty-a2a.yml
- group: agent
  href: https://artifacts.apis.io/twenty/mcp/twenty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/twenty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/twenty/well-known/twenty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twenty-well-known.yml
- group: other
  href: https://artifacts.apis.io/twenty/hosts/twenty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twenty-hosts.yml
- group: build
  href: https://artifacts.apis.io/twenty/integrations/twenty-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/twenty-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/twenty/vendors/twenty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twenty-vendors.yml
- group: build
  href: https://artifacts.apis.io/twenty/packages/twenty-packages.yml
  title: ''
  type: SDKs
  url: packages/twenty-packages.yml
- group: build
  href: https://artifacts.apis.io/twenty/packages/twenty-packages.yml
  title: ''
  type: Packages
  url: packages/twenty-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twenty.com/terms
- group: operate
  title: ''
  type: Support
  url: https://twenty.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twenty.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.twenty.com/developers/self-host/capabilities/setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.twenty.com\
- group: other
  href: https://artifacts.apis.io/twenty/capabilities/twenty-capability-edges.yml
  title: Twenty Business Capability Map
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
created: '2026-06-12'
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


  The Twenty catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Twenty''s developer surface includes support, getting-started guide, authentication, documentation, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Twenty Plans Pricing
  plan_count: 3
  slug: twenty-plans-pricing
random_paper: 3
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
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Twenty API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: twenty-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.78
  coverage:
    artifact_dirs: 39
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 64.5
    discoverability: 58.3
    operational_transparency: 28.6
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 5
skills:
- name: twenty-create-and-retrieve-company
  slug: twenty-create-and-retrieve-company
  url: https://artifacts.apis.io/twenty/skills/twenty-create-and-retrieve-company.md
- name: twenty-create-person
  slug: twenty-create-person
  url: https://artifacts.apis.io/twenty/skills/twenty-create-person.md
- name: twenty-manage-relations
  slug: twenty-manage-relations
  url: https://artifacts.apis.io/twenty/skills/twenty-manage-relations.md
- name: twenty-object-crud
  slug: twenty-object-crud
  url: https://artifacts.apis.io/twenty/skills/twenty-object-crud.md
- name: twenty-opportunity-crud
  slug: twenty-opportunity-crud
  url: https://artifacts.apis.io/twenty/skills/twenty-opportunity-crud.md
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
