---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Styra Agentic Access
  operation_count: 6
  slug: styra-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: http://localhost:8181
  baseurl_source: declared
  description: The Batch API from Styra — 1 operation(s) for batch.
  name: Styra Batch API
  slug: styra-batch-api
- baseURL: http://localhost:8181
  baseurl_source: declared
  description: The Compile API from Styra — 1 operation(s) for compile.
  name: Styra Compile API
  slug: styra-compile-api
- baseURL: http://localhost:8181
  baseurl_source: declared
  description: The Data API from Styra — 1 operation(s) for data.
  name: Styra Data API
  slug: styra-data-api
- baseURL: http://localhost:8181
  baseurl_source: declared
  description: The Enterprise OPA REST API API from Styra — 1 operation(s) for enterprise opa rest api.
  name: Styra Enterprise OPA REST API
  slug: styra-enterprise-opa-rest-api-api
- baseURL: http://localhost:8181
  baseurl_source: declared
  description: The Health API from Styra — 1 operation(s) for health.
  name: Styra Health API
  slug: styra-health-api
artifact_total: 16
collections:
- collection_type: open
  name: Enterprise OPA REST Batch API
  slug: open-styra-batch-api
- collection_type: open
  name: Enterprise OPA REST Batch Compile API
  slug: open-styra-compile-api
- collection_type: open
  name: Enterprise OPA REST Batch Data API
  slug: open-styra-data-api
- collection_type: open
  name: Enterprise OPA REST Batch Enterprise OPA REST API API
  slug: open-styra-enterprise-opa-rest-api-api
- collection_type: open
  name: Enterprise OPA REST Batch Health API
  slug: open-styra-health-api
common:
- group: auth
  href: https://artifacts.apis.io/styra/security/styra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/styra-domain-security.yml
- group: other
  href: https://artifacts.apis.io/styra/capabilities/styra-capability-edges.yml
  title: Styra Business Capability Map
  type: CapabilityMap
  url: capabilities/styra-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/styra/overlays/styra-enterprise-opa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/styra-enterprise-opa-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.openpolicyagent.org/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.openpolicyagent.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.openpolicyagent.org/docs/rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StyraOSS
- group: auth
  href: https://artifacts.apis.io/styra/authentication/styra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/styra-authentication.yml
- group: agent
  href: https://artifacts.apis.io/styra/agentic-access/styra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/styra-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/styra/packages/styra-packages.yml
  title: ''
  type: Packages
  url: packages/styra-packages.yml
- group: build
  href: https://artifacts.apis.io/styra/packages/styra-packages.yml
  title: ''
  type: SDKs
  url: packages/styra-packages.yml
- group: build
  href: https://artifacts.apis.io/styra/cli/styra-cli.yml
  title: ''
  type: CLI
  url: cli/styra-cli.yml
- group: agent
  href: https://artifacts.apis.io/styra/mcp/styra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/styra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/styra/llms/styra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/styra-llms.txt
- group: other
  href: https://artifacts.apis.io/styra/grpc/styra-data-v1.proto
  title: Data service (gRPC)
  type: Protobuf
  url: grpc/styra-data-v1.proto
- group: other
  href: https://artifacts.apis.io/styra/grpc/styra-bulk-v1-bulk.proto
  title: Bulk service (gRPC)
  type: Protobuf
  url: grpc/styra-bulk-v1-bulk.proto
- group: other
  href: https://artifacts.apis.io/styra/grpc/styra-policy-v1-policy.proto
  title: Policy service (gRPC)
  type: Protobuf
  url: grpc/styra-policy-v1-policy.proto
- group: design
  href: https://artifacts.apis.io/styra/conformance/styra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/styra-conformance.yml
- group: design
  href: https://artifacts.apis.io/styra/errors/styra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/styra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/styra/lifecycle/styra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/styra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/styra/conventions/styra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/styra-conventions.yml
- group: operate
  href: https://artifacts.apis.io/styra/changelog/styra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/styra-changelog.yml
- group: design
  href: https://artifacts.apis.io/styra/data-model/styra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/styra-data-model.yml
- group: agent
  href: https://artifacts.apis.io/styra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.openpolicyagent.org
created: '2026-07-17'
description: Styra is the company that created Open Policy Agent (OPA), the Cloud Native Computing Foundation graduated policy engine, and commercialized it as Enterprise OPA and Styra DAS (Declarative Authorization Service) for policy-as-code authorization across Kubernetes, microservices, APIs, and data. Styra was acquired by Akamai in December 2024; the styra.com and docs.styra.com properties no longer resolve, but OPA remains the de facto standard for cloud-native authorization and the open-source technical surface (GitHub, published SDKs, the OpenAPI spec, and gRPC protobufs) is active. The Enterprise OPA / OPA REST API evaluates Rego policy decisions, batch decisions, and partial-evaluation "data filtering" that compiles authorization into UCAST or SQL conditions. Backed originally by Accel and Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/styra.png
layout: provider
modified: '2026-09-16'
name: Styra
nav: Providers
network: true
overview: 'Styra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batch API, Compile API, Data API, and 2 more. Tagged areas include Company, Cybersecurity, Authorization, Policy as Code, and OPA.


  The Styra catalog on APIs.io includes 1 Spectral governance ruleset.


  Styra''s developer surface includes documentation, API reference, authentication, CLI, changelog, and 20 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Styra API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: styra-rules
score:
  band: thin
  composite: 32.6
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
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 26
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 46.3
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/styra/styra-2026-09-02T161055.png
security:
- kind: authentication
  name: Styra Authentication
  slug: styra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Styra Domain Security
  slug: styra-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Push authorization down to the database with OPA data filtering
  slug: styra-data-filtering-compile
  url: https://artifacts.apis.io/styra/skills/styra-data-filtering-compile.md
- name: Evaluate an authorization policy decision with OPA
  slug: styra-evaluate-policy-decision
  url: https://artifacts.apis.io/styra/skills/styra-evaluate-policy-decision.md
slug: styra
tags:
- Company
- Cybersecurity
- Authorization
- Policy as Code
- OPA
- Access Control
- Cloud-Native
- API Security
website: https://www.openpolicyagent.org
---
