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
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Cerbos Agentic Access
  operation_count: 22
  slug: cerbos-agentic-access
  summary_line: 22 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Cerbos PDP gRPC API exposes the cerbos.svc.v1.CerbosService and related management services on port 3593, with server reflection enabled. The gRPC interface is the highest-performance way to embed
  name: Cerbos PDP gRPC API
  slug: cerbos-pdp-grpc-api
- description: Cerbos implements the OpenID AuthZEN authorization API specification, exposing standards-compliant single-evaluation, batch-evaluations, and well-known metadata endpoints so that any AuthZEN-conforman
  name: Cerbos AuthZEN API
  slug: cerbos-authzen-api
- description: The Cerbos Admin API provides management capabilities such as policy add/get/list, schema management, and audit log access on the running PDP. It is intended for administrative use and is gated by HTT
  name: Cerbos PDP Admin API
  slug: cerbos-admin-api
- description: Cerbos Hub is the cloud-hosted Policy Administration Point (PAP) that manages policy authoring, versioning, validation, and distribution to Cerbos PDPs across environments. It also provides decision l
  name: Cerbos Hub API
  slug: cerbos-hub-api
- description: Cerbos Synapse is the enrichment and orchestration component that fetches identity, resource, and relationship attributes from external systems and translates infrastructure protocols (HTTP, gRPC, Gra
  name: Cerbos Synapse
  slug: cerbos-synapse
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Audit and decision log access (Admin API).
  name: Cerbos Admin Audit API
  phrasing_intents:
  - id: adminListAuditLog
    intent: List audit log entries
    question: Can I see the audit trail of policy decisions Cerbos made?
  phrasing_ops: 1
  slug: cerbos-admin-audit-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Policy management (Admin API).
  name: Cerbos Admin Policies API
  phrasing_intents:
  - id: adminAddOrUpdatePolicy
    intent: Add or update policies (POST)
    question: How do I add or update policies with a POST request?
  - id: adminAddOrUpdatePolicyPut
    intent: Add or update policies (PUT)
    question: Can I replace a policy definition with a PUT request?
  - id: adminGetPolicy
    intent: Get a policy by id
    question: How do I fetch one policy definition by its id?
  - id: adminListPolicies
    intent: List policies
    question: Which policies are defined in my policy store?
  - id: adminInspectPolicies
    intent: Inspect policy definitions
    question: Can I see the full definitions of every policy in the store?
  - id: adminDeletePolicy
    intent: Delete a policy
    question: How do I permanently delete a policy?
  - id: adminDisablePolicy
    intent: Disable a policy
    question: How do I disable a policy without deleting it?
  - id: adminEnablePolicy
    intent: Enable a disabled policy
    question: How do I re-enable a policy I disabled?
  phrasing_ops: 8
  slug: cerbos-admin-policies-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: JSON schema management (Admin API).
  name: Cerbos Admin Schemas API
  phrasing_intents:
  - id: adminAddOrUpdateSchema
    intent: Add or update JSON schemas
    question: How do I upload a new JSON schema for my resources?
  - id: adminGetSchema
    intent: Get a schema by id
    question: How do I fetch one schema definition by its id?
  - id: adminDeleteSchema
    intent: Delete a schema
    question: How do I remove a schema definition?
  - id: adminListSchemas
    intent: List all schemas
    question: Which schemas are defined in my policy admin?
  phrasing_ops: 4
  slug: cerbos-admin-schemas-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Policy store administration (Admin API).
  name: Cerbos Admin Store API
  phrasing_intents:
  - id: adminPurgeStoreRevisions
    intent: Purge policy revision history
    question: How do I clear the policy store's revision history?
  - id: adminReloadStore
    intent: Reload the policy store
    question: How do I force the policy store to reload its policies?
  phrasing_ops: 2
  slug: cerbos-admin-store-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Evaluate authorization decisions.
  name: Cerbos Check API
  phrasing_intents:
  - id: checkResources
    intent: Check whether a principal can act on resources
    question: Can I check whether a user is allowed to read or write several resources at once?
  phrasing_ops: 1
  slug: cerbos-check-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: Generate query plans for resource filtering.
  name: Cerbos Plan API
  phrasing_intents:
  - id: planResources
    intent: Plan a principal's access to resources
    question: Can I see the conditions under which a user can perform an action on a resource kind?
  phrasing_ops: 1
  slug: cerbos-plan-api
- baseURL: http://localhost:3592
  baseurl_source: declared
  description: PDP server metadata.
  name: Cerbos Server API
  phrasing_intents:
  - id: serverInfo
    intent: Get the Cerbos PDP server version
    question: Which version of the Cerbos PDP am I connected to?
  - id: swaggerSpec
    intent: Download the PDP server's OpenAPI spec
    question: Where can I download the OpenAPI specification served by the PDP?
  phrasing_ops: 2
  slug: cerbos-server-api
- baseURL: localhost:3593
  baseurl_source: declared
  description: OpenID AuthZEN standards-compliant evaluation endpoints.
  name: Cerbos Auth ZEN API
  phrasing_intents:
  - id: authzenConfiguration
    intent: Discover OpenID AuthZEN settings
    question: Where can I find the OpenID AuthZEN discovery document?
  - id: authzenEvaluation
    intent: Check one subject's access to a resource
    question: Can a given subject be allowed an action on a resource?
  - id: authzenEvaluations
    intent: Check access for many subjects in one request
    question: Can I check authorization for several different subjects at once?
  phrasing_ops: 3
  slug: cerbos-auth-zen-api
artifact_total: 92
collections:
- collection_type: open
  name: Cerbos PDP REST Admin Audit API
  slug: open-cerbos-admin-audit-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Policies API
  slug: open-cerbos-admin-policies-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Schemas API
  slug: open-cerbos-admin-schemas-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Admin Store API
  slug: open-cerbos-admin-store-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit AuthZEN API
  slug: open-cerbos-authzen-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Check API
  slug: open-cerbos-check-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Plan API
  slug: open-cerbos-plan-api
- collection_type: open
  name: Cerbos PDP REST Admin Audit Server API
  slug: open-cerbos-server-api
- collection_type: open
  name: Cerbos PDP REST API
  slug: open-cerbos
common:
- group: design
  href: https://artifacts.apis.io/cerbos/rules/cerbos-rules.yml
  title: ''
  type: Spectral
  url: rules/cerbos-rules.yml
- group: design
  href: https://artifacts.apis.io/cerbos/json-ld/cerbos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cerbos-context.jsonld
- group: design
  href: https://artifacts.apis.io/cerbos/vocabulary/cerbos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cerbos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cerbos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cerbos/data-model/cerbos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cerbos-data-model.yml
- group: build
  href: https://artifacts.apis.io/cerbos/cli/cerbos-cli.yml
  title: ''
  type: CLI
  url: cli/cerbos-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cerbos.dev/legal
- group: design
  href: https://artifacts.apis.io/cerbos/errors/cerbos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cerbos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cerbos/conformance/cerbos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cerbos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cerbos/llms/cerbos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cerbos-llms.txt
- group: auth
  href: https://artifacts.apis.io/cerbos/well-known/cerbos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cerbos-security.txt
- group: auth
  href: https://artifacts.apis.io/cerbos/well-known/cerbos-cerbos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cerbos-cerbos-security.txt
- group: agent
  href: https://artifacts.apis.io/cerbos/well-known/cerbos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cerbos-well-known.yml
- group: other
  href: https://artifacts.apis.io/cerbos/hosts/cerbos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cerbos-hosts.yml
- group: build
  href: https://artifacts.apis.io/cerbos/integrations/cerbos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cerbos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cerbos/vendors/cerbos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cerbos-vendors.yml
- group: build
  href: https://artifacts.apis.io/cerbos/packages/cerbos-packages.yml
  title: ''
  type: Packages
  url: packages/cerbos-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cerbos.dev/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cerbos.dev\
- group: auth
  href: https://artifacts.apis.io/cerbos/security/cerbos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cerbos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cerbos/security/cerbos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cerbos-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/cerbos/plans/cerbos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cerbos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cerbos/rate-limits/cerbos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cerbos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cerbos/finops/cerbos-finops.yml
  title: ''
  type: FinOps
  url: finops/cerbos-finops.yml
- group: other
  href: https://artifacts.apis.io/cerbos/capabilities/cerbos-capability-edges.yml
  title: Cerbos Business Capability Map
  type: CapabilityMap
  url: capabilities/cerbos-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cerbos/cerbos/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cerbos/cerbos/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/cerbos/agentic-access/cerbos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cerbos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cerbos/security/cerbos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerbos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cerbos/authentication/cerbos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cerbos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cerbos.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cerbos.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cerbos.dev/cerbos/latest/quickstart
- group: other
  title: ''
  type: API
  url: https://docs.cerbos.dev/cerbos/latest/api/index
- group: other
  title: ''
  type: Hub
  url: https://hub.cerbos.cloud/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cerbos/cerbos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cerbos
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cerbos/cerbos
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cerbos/cerbos/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/cerbos/cerbos/releases
- group: company
  title: ''
  type: Blog
  url: https://www.cerbos.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cerbos.dev/pricing
- group: other
  title: ''
  type: Customers
  url: https://www.cerbos.dev/customers
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/cerbos/shared_invite/zt-1a99bp8d6-fJiaY7lpDRRUe4UB1u35Yw
- group: other
  title: ''
  type: X
  url: https://x.com/CerbosDev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cerbos
- group: commercial
  title: ''
  type: License
  url: https://github.com/cerbos/cerbos/blob/main/LICENSE
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.cerbos.dev/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cerbos.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cerbos.dev/privacy
- group: other
  title: ''
  type: Playground
  url: https://play.cerbos.dev
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/r/cerbos/cerbos
- group: build
  title: SDKs
  type: SDKs
  url: ''
- group: build
  title: ''
  type: Integrations
  url: https://www.cerbos.dev/ecosystem
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cerbos/skills
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cerbos.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cerbos/terms/cerbos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cerbos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cerbos/privacy/cerbos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerbos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerbos/eligibility/cerbos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cerbos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cerbos/ai-preferences/cerbos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cerbos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cerbos/data-license/cerbos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cerbos-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cerbos.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cerbos.dev/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cerbos.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cerbos.dev/.well-known/skills/index.json
created: '2026-03-25'
description: Cerbos is an open-core, language-agnostic, scalable authorization platform that decouples access control from application code by externalizing fine-grained, context-aware permission decisions into policy-as-code. Authorization is expressed in YAML policies supporting RBAC, ABAC, PBAC, and ReBAC, evaluated by a stateless Policy Decision Point (PDP) that delivers sub-millisecond decisions at scale. The platform consists of the open-source Cerbos PDP (Apache 2.0), Cerbos Hub control plane (PAP), Cerbos Synapse enrichment layer, and PEP SDKs for Go, Java, JavaScript / TypeScript, .NET, PHP, Python, Ruby, and Rust. The PDP exposes both REST (port 3592) and gRPC (port 3593) interfaces, an Admin API, and standards- compliant OpenID AuthZEN endpoints, with query-plan adapters for Prisma and SQLAlchemy.
features:
- name: Policy as Code
- name: YAML Policies
- name: RBAC
- name: ABAC
- name: PBAC
- name: ReBAC
- name: Derived Roles
- name: Sub-Millisecond Decisions
- name: Stateless PDP
- name: REST and gRPC APIs
- name: AuthZEN Standard
- name: Query Plan Generation
- name: Audit Logs
- name: Policy Versioning
- name: Schema Validation
- name: Multiple Storage Backends
- name: Sidecar Deployment
- name: Embedded PDP
- name: Apache 2.0 License
finops:
- has_sources: true
  method: derived
  name: Cerbos Finops
  primary_unit: monthly active principals
  service_category: ''
  slug: cerbos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cerbos.png
integrations:
- name: Kong
- name: Gravitee
- name: Kubernetes
- name: Envoy
- name: Neo4j
- name: Trino
- name: Model Context Protocol
- name: Anthropic
- name: Chroma
- name: Pinecone
- name: Okta
- name: Microsoft Entra ID
- name: AWS Cognito
- name: Keycloak
- name: Auth0
- name: Clerk
- name: Stytch
- name: WorkOS
- name: Zitadel
- name: Prisma
- name: SQLAlchemy
json_schemas:
- name: AuthZenEvaluationRequest
  property_count: 4
  slug: cerbos-auth-zen-evaluation-request
- name: AuthZenEvaluationResponse
  property_count: 2
  slug: cerbos-auth-zen-evaluation-response
- name: CheckResourcesRequest
  property_count: 5
  slug: cerbos-check-resources-request
- name: CheckResourcesResponse
  property_count: 3
  slug: cerbos-check-resources-response
- name: PlanResourcesRequest
  property_count: 6
  slug: cerbos-plan-resources-request
- name: PlanResourcesResponse
  property_count: 6
  slug: cerbos-plan-resources-response
- name: ServerInfo
  property_count: 3
  slug: cerbos-server-info
jsonld:
- class_count: 11
  name: Cerbos Context
  property_count: 27
  slug: cerbos-context
layout: provider
modified: '2026-05-19'
name: Cerbos
nav: Providers
network: true
overview: 'Cerbos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin Audit API, Admin Policies API, Admin Schemas API, and 10 more. Tagged areas include ABAC, Access Control, Authorization, AuthZEN, and Open Source.


  The Cerbos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cerbos'' developer surface includes CLI, authentication, documentation, getting-started guide, GitHub presence, release notes, engineering blog, and 57 more developer resources.'
plans:
- name: Cerbos Plans Pricing
  plan_count: 5
  slug: cerbos-plans-pricing
- name: Cerbos Price Estimates
  plan_count: 0
  slug: cerbos-price-estimates
random_paper: 38
rate_limits:
- limit_count: 5
  name: Cerbos Rate Limits
  slug: cerbos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Cerbos API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: cerbos-rules
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: base
      contribution: 3.2
      facet: open_source
      score: 95.1
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.23
  coverage:
    artifact_dirs: 43
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 77.3
    discoverability: 76.8
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 95.1
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cerbos/cerbos-2026-06-20T174139.png
security:
- kind: authentication
  name: Cerbos Authentication
  slug: cerbos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cerbos Domain Security
  slug: cerbos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cerbos Vulnerability Disclosure
  slug: cerbos-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cerbos Trust Center
  slug: cerbos-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: cerbos-policy
  slug: cerbos-policy-2
- name: cerbos-policy
  slug: cerbos-policy
slug: cerbos
tags:
- ABAC
- Access Control
- Authorization
- AuthZEN
- Open Source
- PBAC
- PDP
- Permissions
- Policy as Code
- RBAC
- ReBAC
- Zero Trust
use_cases:
- name: Multi-Tenant SaaS Authorization
- name: API Authorization
- name: AI Agent Access Control
- name: MCP Server Security
- name: RAG Access Control
- name: Non-Human Identity Authorization
- name: Zero Trust Enforcement
- name: Compliance (SOC 2, HIPAA, GDPR, FedRAMP, PCI DSS)
- name: Fintech Permissions
- name: Healthcare Permissions
website: https://www.cerbos.dev
---
