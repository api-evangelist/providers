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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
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
- acting_count: 25
  human_in_the_loop: 0
  name: Authzed Agentic Access
  operation_count: 27
  slug: authzed-agentic-access
  summary_line: 27 operations · 25 acting
api_count: 1
apis:
- description: The managed cloud offering of SpiceDB by Authzed, providing production-ready authorization infrastructure with hourly metered billing. Includes all SpiceDB API capabilities plus Authzed-specific featu
  name: Authzed Cloud API
  slug: authzed-cloud-api
- baseURL: https://grpc.authzed.com
  baseurl_source: declared
  description: Experimental and preview endpoints subject to change
  name: Authzed Experimental API
  phrasing_intents:
  - id: ExperimentalService_ExperimentalCountRelationships
    intent: Count relationships in an object namespace
    question: How many relationships exist for one object type?
  - id: ExperimentalService_ExperimentalDiffSchema
    intent: Compare two schema versions (deprecated)
    question: How do I compare two schema versions with the deprecated diff call?
  - id: ExperimentalService_BulkCheckPermission
    intent: Check permissions in bulk (deprecated)
    question: Can I check whether many users have a permission in one call?
  - id: ExperimentalService_ExperimentalComputablePermissions
    intent: List computable permissions (deprecated)
    question: Which permissions can be computed for a relation?
  - id: ExperimentalService_ExperimentalDependentRelations
    intent: List relations that depend on a permission (deprecated)
    question: Which relations depend on a given permission?
  - id: ExperimentalService_ExperimentalReflectSchema
    intent: Reflect on the schema (deprecated)
    question: Can I reflect on the schema with the deprecated call?
  - id: ExperimentalService_ExperimentalRegisterRelationshipCounter
    intent: Register a relationship counter
    question: How do I register a counter to count relationships?
  - id: ExperimentalService_BulkExportRelationships
    intent: Export relationships in bulk (deprecated)
    question: Can I export relationships in bulk with the deprecated call?
  phrasing_ops: 10
  slug: authzed-experimental-api
- baseURL: https://grpc.authzed.com
  baseurl_source: declared
  description: Check, expand, and lookup permissions on resources and subjects
  name: Authzed Permissions API
  phrasing_intents:
  - id: PermissionsService_CheckPermission
    intent: Check whether a subject has a permission on a resource
    question: Can I check whether a given user has edit access to a document?
  - id: PermissionsService_CheckBulkPermissions
    intent: Check several permissions in one request
    question: Can I check many permissions for a subject against a resource in a single call?
  - id: PermissionsService_ExpandPermissionTree
    intent: Expand a resource's permission tree
    question: Who or what ultimately grants a subject a given permission on a resource?
  - id: PermissionsService_LookupResources
    intent: Find resources a subject can access
    question: Which documents can a given user read?
  - id: PermissionsService_LookupSubjects
    intent: Find subjects with a permission on a resource
    question: Who has a given permission on a resource?
  phrasing_ops: 5
  slug: authzed-permissions-api
- baseURL: https://grpc.authzed.com
  baseurl_source: declared
  description: Read, write, delete, and bulk import/export relationship tuples
  name: Authzed Relationships API
  phrasing_intents:
  - id: PermissionsService_DeleteRelationships
    intent: Delete relationships matching a filter
    question: How do I remove a whole class of relationships from SpiceDB?
  - id: PermissionsService_ExportBulkRelationships
    intent: Export relationships in bulk
    question: How do I export every relationship matching a filter?
  - id: PermissionsService_ImportBulkRelationships
    intent: Import a large batch of relationships
    question: How do I load a big batch of relationships into SpiceDB?
  - id: PermissionsService_ReadRelationships
    intent: Read relationships matching a filter
    question: How do I read the relationships that grant a permission?
  - id: PermissionsService_WriteRelationships
    intent: Write or delete relationships atomically
    question: How do I add and remove relationships in one atomic transaction?
  phrasing_ops: 5
  slug: authzed-relationships-api
- baseURL: https://grpc.authzed.com
  baseurl_source: declared
  description: Manage SpiceDB schema definitions, diff schemas, and reflect schema metadata
  name: Authzed Schema API
  phrasing_intents:
  - id: SchemaService_DiffSchema
    intent: Compare a schema with the current one
    question: How do I see what changed between my schema and the one currently loaded?
  - id: SchemaService_ComputablePermissions
    intent: List permissions computed from a relation
    question: Which permissions are computed from a given relation?
  - id: SchemaService_DependentRelations
    intent: List relations that depend on a permission
    question: Which relations depend on a particular permission?
  - id: SchemaService_ReadSchema
    intent: Read the current permission schema
    question: What object definitions are in my current permission schema?
  - id: SchemaService_ReflectSchema
    intent: Reflect the current schema as an object model
    question: Can I get a reflected object model of the current schema?
  - id: SchemaService_WriteSchema
    intent: Write a new permission schema
    question: How do I overwrite the current permission schema?
  phrasing_ops: 6
  slug: authzed-schema-api
- baseURL: https://grpc.authzed.com
  baseurl_source: declared
  description: Stream real-time relationship change updates
  name: Authzed Watch API
  phrasing_intents:
  - id: WatchService_Watch
    intent: Watch for permission changes
    question: How do I get notified when a permission changes in SpiceDB?
  phrasing_ops: 1
  slug: authzed-watch-api
artifact_total: 67
collections:
- collection_type: open
  name: Authzed SpiceDB Permissions Experimental API
  slug: open-authzed-experimental-api
- collection_type: open
  name: Authzed SpiceDB Experimental Permissions API
  slug: open-authzed-permissions-api
- collection_type: open
  name: Authzed SpiceDB Permissions Experimental Relationships API
  slug: open-authzed-relationships-api
- collection_type: open
  name: Authzed SpiceDB Permissions Experimental Schema API
  slug: open-authzed-schema-api
- collection_type: open
  name: Authzed SpiceDB Permissions Experimental Watch API
  slug: open-authzed-watch-api
common:
- group: design
  href: https://artifacts.apis.io/authzed/rules/authzed-rules.yml
  title: ''
  type: Spectral
  url: rules/authzed-rules.yml
- group: design
  href: https://artifacts.apis.io/authzed/rules/authzed-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/authzed-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/authzed/json-ld/authzed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/authzed-context.jsonld
- group: design
  href: https://artifacts.apis.io/authzed/vocabulary/authzed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/authzed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/authzed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/authzed/data-model/authzed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authzed-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.authzed.com/
- group: design
  href: https://artifacts.apis.io/authzed/errors/authzed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authzed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authzed/conformance/authzed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authzed-conformance.yml
- group: other
  href: https://artifacts.apis.io/authzed/overlays/authzed-experimental-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authzed-experimental-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/authzed/llms/authzed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authzed-llms.txt
- group: agent
  href: https://artifacts.apis.io/authzed/well-known/authzed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authzed-well-known.yml
- group: other
  href: https://artifacts.apis.io/authzed/hosts/authzed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/authzed-hosts.yml
- group: build
  href: https://artifacts.apis.io/authzed/integrations/authzed-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/authzed-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/authzed/vendors/authzed-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/authzed-vendors.yml
- group: build
  href: https://artifacts.apis.io/authzed/packages/authzed-packages.yml
  title: ''
  type: Packages
  url: packages/authzed-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.authzed.com/api/auth/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://authzed.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://authzed.com/press
- group: other
  href: https://artifacts.apis.io/authzed/capabilities/authzed-capability-edges.yml
  title: Authzed Business Capability Map
  type: X-CapabilityMap
  url: capabilities/authzed-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/authzed/api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/authzed/api/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/authzed/api/blob/main/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/authzed/api/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/authzed/api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/authzed/agentic-access/authzed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authzed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authzed/security/authzed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/authzed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/authzed/security/authzed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authzed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/authzed/authentication/authzed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authzed-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://authzed.com
- group: docs
  title: ''
  type: Documentation
  url: https://authzed.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/authzed
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/authzed
- group: company
  title: ''
  type: Blog
  url: https://authzed.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://authzed.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.authzed.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/authzed
- group: commercial
  href: https://artifacts.apis.io/authzed/plans/authzed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authzed-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authzed/rate-limits/authzed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authzed-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/authzed/finops/authzed-finops.yml
  title: ''
  type: FinOps
  url: finops/authzed-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/authzed/openagentprimitives
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/authzed/authzed-marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://authzed.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Authzed is a SpiceDB-based authorization platform providing REST and gRPC APIs for Zanzibar-style relationship-based access control. It enables developers to manage schemas, write relationship tuples, and execute fine-grained permission checks at scale. Authzed Cloud delivers hosted SpiceDB infrastructure with pay-as-you-grow billing, processing tens of billions of permission checks daily across enterprise and AI-native applications.
examples:
- key_count: 4
  name: Check Permission Request
  slug: check-permission-request
- key_count: 2
  name: Check Permission Response
  slug: check-permission-response
- key_count: 4
  name: Lookup Resources Request
  slug: lookup-resources-request
- key_count: 1
  name: Write Relationships Request
  slug: write-relationships-request
- key_count: 1
  name: Write Schema Request
  slug: write-schema-request
finops:
- has_sources: true
  method: derived
  name: Authzed Finops
  primary_unit: hour
  service_category: ''
  slug: authzed-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/authzed.png
json_schemas:
- name: CheckPermissionRequest
  property_count: 6
  slug: CheckPermissionRequest
- name: CheckPermissionResponse
  property_count: 5
  slug: CheckPermissionResponse
- name: DeleteRelationshipsRequest
  property_count: 5
  slug: DeleteRelationshipsRequest
- name: DeleteRelationshipsResponse
  property_count: 3
  slug: DeleteRelationshipsResponse
- name: ObjectReference
  property_count: 2
  slug: ObjectReference
- name: PermissionRelationshipTree
  property_count: 4
  slug: PermissionRelationshipTree
- name: ReadRelationshipsRequest
  property_count: 4
  slug: ReadRelationshipsRequest
- name: ReadRelationshipsResponse
  property_count: 3
  slug: ReadRelationshipsResponse
- name: ReadSchemaResponse
  property_count: 2
  slug: ReadSchemaResponse
- name: Relationship
  property_count: 5
  slug: Relationship
- name: SubjectReference
  property_count: 2
  slug: SubjectReference
- name: WriteRelationshipsRequest
  property_count: 3
  slug: WriteRelationshipsRequest
- name: WriteRelationshipsResponse
  property_count: 1
  slug: WriteRelationshipsResponse
- name: WriteSchemaRequest
  property_count: 1
  slug: WriteSchemaRequest
- name: WriteSchemaResponse
  property_count: 1
  slug: WriteSchemaResponse
- name: ZedToken
  property_count: 1
  slug: ZedToken
- name: BulkExportRelationshipsRequest
  property_count: 4
  slug: authzed-bulk-export-relationships-request
- name: BulkExportRelationshipsResponse
  property_count: 2
  slug: authzed-bulk-export-relationships-response
- name: BulkImportRelationshipsRequest
  property_count: 1
  slug: authzed-bulk-import-relationships-request
- name: CheckPermissionRequest
  property_count: 6
  slug: authzed-check-permission-request
- name: CheckPermissionResponse
  property_count: 5
  slug: authzed-check-permission-response
- name: ComputablePermissionsRequest
  property_count: 4
  slug: authzed-computable-permissions-request
- name: DeleteRelationshipsRequest
  property_count: 5
  slug: authzed-delete-relationships-request
- name: ExperimentalComputablePermissionsRequest
  property_count: 4
  slug: authzed-experimental-computable-permissions-request
- name: ExperimentalReflectSchemaResponse
  property_count: 3
  slug: authzed-experimental-reflect-schema-response
- name: ExportBulkRelationshipsRequest
  property_count: 4
  slug: authzed-export-bulk-relationships-request
- name: ImportBulkRelationshipsRequest
  property_count: 1
  slug: authzed-import-bulk-relationships-request
- name: LookupResourcesRequest
  property_count: 8
  slug: authzed-lookup-resources-request
- name: LookupSubjectsRequest
  property_count: 9
  slug: authzed-lookup-subjects-request
- name: LookupSubjectsResponse
  property_count: 8
  slug: authzed-lookup-subjects-response
- name: ReadRelationshipsRequest
  property_count: 4
  slug: authzed-read-relationships-request
- name: ReadSchemaResponse
  property_count: 2
  slug: authzed-read-schema-response
- name: ReflectSchemaRequest
  property_count: 2
  slug: authzed-reflect-schema-request
- name: ReflectSchemaResponse
  property_count: 3
  slug: authzed-reflect-schema-response
- name: Status
  property_count: 3
  slug: authzed-status
- name: WatchRequest
  property_count: 4
  slug: authzed-watch-request
- name: WatchResponse
  property_count: 6
  slug: authzed-watch-response
- name: WriteRelationshipsRequest
  property_count: 3
  slug: authzed-write-relationships-request
- name: WriteSchemaRequest
  property_count: 1
  slug: authzed-write-schema-request
- name: WriteSchemaResponse
  property_count: 1
  slug: authzed-write-schema-response
jsonld:
- class_count: 4
  name: Authzed Context
  property_count: 34
  slug: authzed-context
layout: provider
modified: '2026-06-13'
name: Authzed
nav: Providers
network: true
overview: 'Authzed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Experimental API, Permissions API, Relationships API, and 3 more. Tagged areas include Authorization, Access Control, Permissions, Zanzibar, and SpiceDB.


  The Authzed catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Authzed''s developer surface includes support, authentication, documentation, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Authzed Plans Pricing
  plan_count: 4
  slug: authzed-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Authzed Rate Limits
  slug: authzed-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Authzed — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: authzed-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Authzed API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: authzed-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: base
      contribution: 2.16
      facet: open_source
      score: 75.2
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.87
  coverage:
    artifact_dirs: 39
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.3
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 62.6
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 45.2
  open_source:
    applies: true
    score: 75.2
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authzed/authzed-2026-06-20T172614.png
security:
- kind: authentication
  name: Authzed Authentication
  slug: authzed-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Authzed Domain Security
  slug: authzed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Authzed Trust Center
  slug: authzed-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: authzed-check-permission-flow
  slug: authzed-check-permission-flow
  url: https://artifacts.apis.io/authzed/skills/authzed-check-permission-flow.md
slug: authzed
tags:
- Authorization
- Access Control
- Permissions
- Zanzibar
- SpiceDB
- gRPC
- REST
- Relationship-Based Access Control
- ReBAC
- Fine-Grained Authorization
- Identity
- Security
website: https://authzed.com
---
