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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: false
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
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 1
  name: Apicurio Agentic Access
  operation_count: 137
  slug: apicurio-agentic-access
  summary_line: 137 operations · 67 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Apicurio Registry is a high-performance, runtime registry for schemas and API designs. It stores and manages OpenAPI, AsyncAPI, Avro, JSON Schema, Protobuf, and other artifact types, providing a REST '
  name: Apicurio Registry
  slug: apicurio-registry
- description: 'Apicurio Studio is a visual, zero-code API design tool for creating and editing OpenAPI and AsyncAPI specifications. Note: Apicurio Studio is deprecated in favor of the integrated design capabilities '
  name: Apicurio Studio
  slug: apicurio-studio
- description: Apicurio Data Models is a Java and TypeScript library for parsing, validating, and manipulating OpenAPI and AsyncAPI specification documents programmatically.
  name: Apicurio Data Models
  slug: apicurio-data-models
- description: Apicurio Codegen generates Java JAX-RS server stubs and client code from OpenAPI specifications, enabling design-first API development workflows.
  name: Apicurio Codegen
  slug: apicurio-codegen
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Admin API from Apicurio — 17 operation(s) for admin.
  name: Apicurio Admin API
  slug: apicurio-admin-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The AI API from Apicurio — 1 operation(s) for ai.
  name: Apicurio AI API
  slug: apicurio-ai-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Artifact rules API from Apicurio — 2 operation(s) for artifact rules.
  name: Apicurio Artifact rules API
  slug: apicurio-artifact-rules-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Artifact Type API from Apicurio — 1 operation(s) for artifact type.
  name: Apicurio Artifact Type API
  slug: apicurio-artifact-type-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Artifacts API from Apicurio — 9 operation(s) for artifacts.
  name: Apicurio Artifacts API
  slug: apicurio-artifacts-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Branches API from Apicurio — 3 operation(s) for branches.
  name: Apicurio Branches API
  slug: apicurio-branches-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Content API from Apicurio — 1 operation(s) for content.
  name: Apicurio Content API
  slug: apicurio-content-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Contracts API from Apicurio — 16 operation(s) for contracts.
  name: Apicurio Contracts API
  slug: apicurio-contracts-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Global rules API from Apicurio — 2 operation(s) for global rules.
  name: Apicurio Global rules API
  slug: apicurio-global-rules-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Group rules API from Apicurio — 2 operation(s) for group rules.
  name: Apicurio Group rules API
  slug: apicurio-group-rules-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Groups API from Apicurio — 3 operation(s) for groups.
  name: Apicurio Groups API
  slug: apicurio-groups-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The KafkaSQL API from Apicurio — 1 operation(s) for kafkasql.
  name: Apicurio KafkaSQL API
  slug: apicurio-kafkasql-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Metadata API from Apicurio — 2 operation(s) for metadata.
  name: Apicurio Metadata API
  slug: apicurio-metadata-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Search API from Apicurio — 5 operation(s) for search.
  name: Apicurio Search API
  slug: apicurio-search-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Snapshot API from Apicurio — 1 operation(s) for snapshot.
  name: Apicurio Snapshot API
  slug: apicurio-snapshot-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The System API from Apicurio — 2 operation(s) for system.
  name: Apicurio System API
  slug: apicurio-system-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Users API from Apicurio — 1 operation(s) for users.
  name: Apicurio Users API
  slug: apicurio-users-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Versions API from Apicurio — 11 operation(s) for versions.
  name: Apicurio Versions API
  slug: apicurio-versions-api
- baseURL: http://localhost:8080/apis/registry/v3
  baseurl_source: spec
  description: The Git Ops API from Apicurio — 2 operation(s) for git ops.
  name: Apicurio Git Ops API
  slug: apicurio-git-ops-api
artifact_total: 98
collections:
- collection_type: open
  name: Apicurio Registry Admin API
  slug: open-apicurio-admin-api
- collection_type: open
  name: Apicurio Registry Admin AI API
  slug: open-apicurio-ai-api
- collection_type: open
  name: Apicurio Registry Admin Artifact rules API
  slug: open-apicurio-artifact-rules-api
- collection_type: open
  name: Apicurio Registry Admin Artifact Type API
  slug: open-apicurio-artifact-type-api
- collection_type: open
  name: Apicurio Registry Admin Artifacts API
  slug: open-apicurio-artifacts-api
- collection_type: open
  name: Apicurio Registry Admin Branches API
  slug: open-apicurio-branches-api
- collection_type: open
  name: Apicurio Registry Admin Content API
  slug: open-apicurio-content-api
- collection_type: open
  name: Apicurio Registry Admin Contracts API
  slug: open-apicurio-contracts-api
- collection_type: open
  name: Apicurio Registry Admin GitOps API
  slug: open-apicurio-gitops-api
- collection_type: open
  name: Apicurio Registry Admin Global rules API
  slug: open-apicurio-global-rules-api
- collection_type: open
  name: Apicurio Registry Admin Group rules API
  slug: open-apicurio-group-rules-api
- collection_type: open
  name: Apicurio Registry Admin Groups API
  slug: open-apicurio-groups-api
- collection_type: open
  name: Apicurio Registry Admin KafkaSQL API
  slug: open-apicurio-kafkasql-api
- collection_type: open
  name: Apicurio Registry Admin Metadata API
  slug: open-apicurio-metadata-api
- collection_type: open
  name: Apicurio Registry Admin Search API
  slug: open-apicurio-search-api
- collection_type: open
  name: Apicurio Registry Admin Snapshot API
  slug: open-apicurio-snapshot-api
- collection_type: open
  name: Apicurio Registry Admin System API
  slug: open-apicurio-system-api
- collection_type: open
  name: Apicurio Registry Admin Users API
  slug: open-apicurio-users-api
- collection_type: open
  name: Apicurio Registry Admin Versions API
  slug: open-apicurio-versions-api
- collection_type: open
  name: Apicurio Registry API
  slug: open-apicurio
common:
- group: design
  href: https://artifacts.apis.io/apicurio/rules/apicurio-rules.yml
  title: ''
  type: Spectral
  url: rules/apicurio-rules.yml
- group: design
  href: https://artifacts.apis.io/apicurio/json-ld/apicurio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apicurio-context.jsonld
- group: design
  href: https://artifacts.apis.io/apicurio/vocabulary/apicurio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apicurio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apicurio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apicurio/data-model/apicurio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apicurio-data-model.yml
- group: design
  href: https://artifacts.apis.io/apicurio/errors/apicurio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apicurio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apicurio/conformance/apicurio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apicurio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apicurio/llms/apicurio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apicurio-llms.txt
- group: other
  href: https://artifacts.apis.io/apicurio/hosts/apicurio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apicurio-hosts.yml
- group: build
  href: https://artifacts.apis.io/apicurio/integrations/apicurio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apicurio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apicurio/vendors/apicurio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apicurio-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/apicurio/plans/apicurio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apicurio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apicurio/rate-limits/apicurio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apicurio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apicurio/finops/apicurio-finops.yml
  title: ''
  type: FinOps
  url: finops/apicurio-finops.yml
- group: other
  href: https://artifacts.apis.io/apicurio/capabilities/apicurio-capability-edges.yml
  title: Apicurio Business Capability Map
  type: CapabilityMap
  url: capabilities/apicurio-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://apicur.io
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Apicurio/apicurio-registry/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Apicurio/apicurio-registry/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Apicurio/apicurio-registry/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Apicurio/apicurio-registry/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Apicurio/apicurio-registry/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/apicurio/agentic-access/apicurio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apicurio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apicurio/security/apicurio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apicurio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apicurio/authentication/apicurio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apicurio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apicurio/scopes/apicurio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apicurio-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.apicur.io/blog/feed.xml
created: '2026-03-25'
description: Apicurio is an open source API and schema tooling platform maintained by Red Hat under the Apache 2.0 license. It provides a high‑performance, cloud‑native registry for OpenAPI, AsyncAPI, Avro, JSON Schema, Protobuf and other artifacts, along with a visual design studio, data‑modeling libraries, code generation tools, and an embedded editor. The project is a CNCF Sandbox initiative and is governed by the Apicurio organization, offering both free community editions and commercial support options.
finops:
- has_sources: false
  method: generated
  name: Apicurio Finops
  primary_unit: request
  service_category: API
  slug: apicurio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apicurio.png
json_schemas:
- name: Root Type for ArtifactMetaData
  property_count: 11
  slug: apicurio-artifact-meta-data
- name: Root Type for ArtifactReference
  property_count: 4
  slug: apicurio-artifact-reference
- name: ArtifactSearchResults
  property_count: 2
  slug: apicurio-artifact-search-results
- name: ArtifactTypeInfo
  property_count: 1
  slug: apicurio-artifact-type-info
- name: Root Type for BranchMetaData
  property_count: 9
  slug: apicurio-branch-meta-data
- name: BranchSearchResults
  property_count: 2
  slug: apicurio-branch-search-results
- name: Root Type for ConfigurationProperty
  property_count: 5
  slug: apicurio-configuration-property
- name: ContractMetadata
  property_count: 10
  slug: apicurio-contract-metadata
- name: ContractRuleSearchResult
  property_count: 5
  slug: apicurio-contract-rule-search-result
- name: ContractRuleSet
  property_count: 2
  slug: apicurio-contract-rule-set
- name: ContractStatusTransition
  property_count: 1
  slug: apicurio-contract-status-transition
- name: CreateArtifactResponse
  property_count: 2
  slug: apicurio-create-artifact-response
- name: CreateArtifact
  property_count: 6
  slug: apicurio-create-artifact
- name: Root Type for CreateBranch
  property_count: 3
  slug: apicurio-create-branch
- name: Root Type for CreateGroupMetaData
  property_count: 3
  slug: apicurio-create-group
- name: Root Type for Rule
  property_count: 2
  slug: apicurio-create-rule
- name: CreateVersion
  property_count: 7
  slug: apicurio-create-version
- name: DeprecationReadiness
  property_count: 6
  slug: apicurio-deprecation-readiness
- name: Root Type for EditableArtifactMetaData
  property_count: 4
  slug: apicurio-editable-artifact-meta-data
- name: Root Type for EditableArtifactMetaData
  property_count: 1
  slug: apicurio-editable-branch-meta-data
- name: EditableContractMetadata
  property_count: 7
  slug: apicurio-editable-contract-metadata
- name: Root Type for EditableGroupMetaData
  property_count: 3
  slug: apicurio-editable-group-meta-data
- name: Root Type for EditableArtifactMetaData
  property_count: 3
  slug: apicurio-editable-version-meta-data
- name: FileContent
  property_count: 0
  slug: apicurio-file-content
- name: Root Type for GitOpsStatus
  property_count: 8
  slug: apicurio-git-ops-status
- name: Root Type for GroupMetaData
  property_count: 7
  slug: apicurio-group-meta-data
- name: GroupSearchResults
  property_count: 2
  slug: apicurio-group-search-results
- name: Root Type for ReferenceGraph
  property_count: 4
  slug: apicurio-reference-graph
- name: Root Type for RenderPromptRequest
  property_count: 1
  slug: apicurio-render-prompt-request
- name: Root Type for RenderPromptResponse
  property_count: 5
  slug: apicurio-render-prompt-response
- name: ReplaceBranchVersions
  property_count: 1
  slug: apicurio-replace-branch-versions
- name: RoleMapping
  property_count: 3
  slug: apicurio-role-mapping
- name: RoleMappingSearchResults
  property_count: 2
  slug: apicurio-role-mapping-search-results
- name: Root Type for Rule
  property_count: 2
  slug: apicurio-rule
- name: RuleType
  property_count: 0
  slug: apicurio-rule-type
- name: Root Type for SnapshotMetaData
  property_count: 1
  slug: apicurio-snapshot-meta-data
- name: Root Type for SystemInfo
  property_count: 4
  slug: apicurio-system-info
- name: Root Type for UserInfo
  property_count: 5
  slug: apicurio-user-info
- name: Root Type for UserInterfaceConfig
  property_count: 3
  slug: apicurio-user-interface-config
- name: VersionContent
  property_count: 4
  slug: apicurio-version-content
- name: Root Type for ArtifactVersionMetaData
  property_count: 14
  slug: apicurio-version-meta-data
- name: VersionSearchResults
  property_count: 2
  slug: apicurio-version-search-results
jsonld:
- class_count: 82
  name: Apicurio Context
  property_count: 143
  slug: apicurio-context
layout: provider
modified: '2026-09-16'
name: Apicurio
nav: Providers
network: true
overview: 'Apicurio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Admin API, AI API, Artifact rules API, and 20 more. Tagged areas include Apache License, API Design, API Registry, Avro, and AsyncAPI.


  The Apicurio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apicurio''s developer surface includes authentication, engineering blog, and 24 more developer resources.'
plans:
- name: Apicurio Plans Pricing
  plan_count: 3
  slug: apicurio-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Apicurio Rate Limits
  slug: apicurio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Apicurio API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: apicurio-rules
scopes:
- name: Apicurio Scopes
  scope_count: 3
  slug: apicurio-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.03
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/apicurio/apicurio-2026-06-20T172228.png
security:
- kind: authentication
  name: Apicurio Authentication
  slug: apicurio-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Apicurio Domain Security
  slug: apicurio-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: apicurio-create-and-retrieve-version
  slug: apicurio-create-and-retrieve-version
  url: https://artifacts.apis.io/apicurio/skills/apicurio-create-and-retrieve-version.md
- name: apicurio-create-artifact-and-get-content
  slug: apicurio-create-artifact-and-get-content
  url: https://artifacts.apis.io/apicurio/skills/apicurio-create-artifact-and-get-content.md
- name: apicurio-search-artifacts
  slug: apicurio-search-artifacts
  url: https://artifacts.apis.io/apicurio/skills/apicurio-search-artifacts.md
- name: apicurio-submit-contract
  slug: apicurio-submit-contract
  url: https://artifacts.apis.io/apicurio/skills/apicurio-submit-contract.md
slug: apicurio
tags:
- Apache License
- API Design
- API Registry
- Avro
- AsyncAPI
- Java
- Open Source
- OpenAPI
- Red Hat
- Schema Registry
website: https://apicur.io
---
