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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Openlayer Agentic Access
  operation_count: 24
  slug: openlayer-agentic-access
  summary_line: 24 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Project versions (commits) and their test results.
  name: Openlayer Commits API
  slug: openlayer-commits-api
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Publish production inference data to a pipeline.
  name: Openlayer Data Stream API
  slug: openlayer-data-stream-api
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Production monitoring pipelines and their rows, sessions, and users.
  name: Openlayer Inference Pipelines API
  slug: openlayer-inference-pipelines-api
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Create, list, and delete projects.
  name: Openlayer Projects API
  slug: openlayer-projects-api
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Presigned URLs for uploading datasets and artifacts.
  name: Openlayer Storage API
  slug: openlayer-storage-api
- baseURL: https://api.openlayer.com/v1
  baseurl_source: declared
  description: Define, evaluate, and read project tests.
  name: Openlayer Tests API
  slug: openlayer-tests-api
artifact_total: 45
collections:
- collection_type: open
  name: Openlayer Commits API
  slug: open-openlayer-commits-api
- collection_type: open
  name: Openlayer Commits Data Stream API
  slug: open-openlayer-data-stream-api
- collection_type: open
  name: Openlayer Commits Inference Pipelines API
  slug: open-openlayer-inference-pipelines-api
- collection_type: open
  name: Openlayer Commits Projects API
  slug: open-openlayer-projects-api
- collection_type: open
  name: Openlayer Commits Storage API
  slug: open-openlayer-storage-api
- collection_type: open
  name: Openlayer Commits Tests API
  slug: open-openlayer-tests-api
- collection_type: open
  name: Openlayer API
  slug: open-openlayer
common:
- group: design
  href: https://artifacts.apis.io/openlayer/rules/openlayer-rules.yml
  title: ''
  type: Spectral
  url: rules/openlayer-rules.yml
- group: design
  href: https://artifacts.apis.io/openlayer/json-ld/openlayer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openlayer-context.jsonld
- group: design
  href: https://artifacts.apis.io/openlayer/vocabulary/openlayer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openlayer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openlayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openlayer/data-model/openlayer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openlayer-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openlayer/changelog/openlayer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openlayer-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.openlayer.com/security
- group: design
  href: https://artifacts.apis.io/openlayer/errors/openlayer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openlayer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openlayer/conformance/openlayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openlayer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openlayer/llms/openlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openlayer-llms.txt
- group: other
  href: https://artifacts.apis.io/openlayer/a2a/openlayer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openlayer-a2a.yml
- group: agent
  href: https://artifacts.apis.io/openlayer/mcp/openlayer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openlayer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openlayer/well-known/openlayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openlayer-well-known.yml
- group: other
  href: https://artifacts.apis.io/openlayer/hosts/openlayer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openlayer-hosts.yml
- group: build
  href: https://artifacts.apis.io/openlayer/integrations/openlayer-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openlayer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openlayer/vendors/openlayer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openlayer-vendors.yml
- group: build
  href: https://artifacts.apis.io/openlayer/packages/openlayer-packages.yml
  title: ''
  type: SDKs
  url: packages/openlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/openlayer/packages/openlayer-packages.yml
  title: ''
  type: Packages
  url: packages/openlayer-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openlayer.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.openlayer.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openlayer.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openlayer.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.openlayer.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.openlayer.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openlayer.com/blog/claude-desktop-llm-gateway-setup
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openlayer.com/introduction
- group: auth
  href: https://artifacts.apis.io/openlayer/security/openlayer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openlayer-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/openlayer/capabilities/openlayer-capability-edges.yml
  title: Openlayer Business Capability Map
  type: X-CapabilityMap
  url: capabilities/openlayer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openlayer/agentic-access/openlayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openlayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openlayer/security/openlayer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openlayer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openlayer/security/openlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openlayer/authentication/openlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openlayer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openlayer-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openlayer
- group: company
  title: ''
  type: Website
  url: https://www.openlayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.openlayer.com/docs
- group: commercial
  href: https://artifacts.apis.io/openlayer/plans/openlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openlayer/rate-limits/openlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openlayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openlayer/finops/openlayer-finops.yml
  title: ''
  type: FinOps
  url: finops/openlayer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.openlayer.com/blog
- group: other
  href: https://artifacts.apis.io/openlayer/compliance/openlayer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openlayer-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openlayer-ai/openlayer-skills
created: '2026-06-20'
description: Openlayer is an AI evaluation, testing, and observability platform for machine learning and LLM applications. Its REST API lets teams create projects, commit model versions and datasets, run tests, stream production inference data into monitoring pipelines, and retrieve test results - with official SDKs generated from a Stainless OpenAPI definition.
finops:
- has_sources: true
  method: generated
  name: Openlayer Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: openlayer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openlayer.png
json_schemas:
- name: CommitList
  property_count: 1
  slug: openlayer-commit-list
- name: Commit
  property_count: 10
  slug: openlayer-commit
- name: CreateCommitRequest
  property_count: 4
  slug: openlayer-create-commit-request
- name: CreateProjectRequest
  property_count: 3
  slug: openlayer-create-project-request
- name: CreateTestRequest
  property_count: 5
  slug: openlayer-create-test-request
- name: DataStreamRequest
  property_count: 2
  slug: openlayer-data-stream-request
- name: DataStreamResponse
  property_count: 1
  slug: openlayer-data-stream-response
- name: InferencePipeline
  property_count: 14
  slug: openlayer-inference-pipeline
- name: PresignedUrl
  property_count: 3
  slug: openlayer-presigned-url
- name: ProjectList
  property_count: 1
  slug: openlayer-project-list
- name: Project
  property_count: 12
  slug: openlayer-project
- name: Row
  property_count: 2
  slug: openlayer-row
- name: TestList
  property_count: 1
  slug: openlayer-test-list
- name: TestResultList
  property_count: 1
  slug: openlayer-test-result-list
- name: TestResult
  property_count: 11
  slug: openlayer-test-result
- name: Test
  property_count: 15
  slug: openlayer-test
- name: UpdateInferencePipelineRequest
  property_count: 3
  slug: openlayer-update-inference-pipeline-request
- name: UpdateRowRequest
  property_count: 3
  slug: openlayer-update-row-request
- name: UpdateTestsRequest
  property_count: 1
  slug: openlayer-update-tests-request
jsonld:
- class_count: 23
  name: Openlayer Context
  property_count: 60
  slug: openlayer-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openlayer.com over HTTP.
  name: Openlayer MCP Server
  slug: openlayer
modified: '2026-06-20'
name: Openlayer
nav: Providers
network: true
overview: 'Openlayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Commits API, Data Stream API, Inference Pipelines API, and 3 more. Tagged areas include Artificial Intelligence, Evaluation, Testing, Observability, and LLM.


  The Openlayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Openlayer''s developer surface includes changelog, pricing, signup flow, getting-started guide, API reference, authentication, documentation, and 35 more developer resources.'
plans:
- name: Openlayer Plans Pricing
  plan_count: 2
  slug: openlayer-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Openlayer Rate Limits
  slug: openlayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Openlayer API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 2
  slug: openlayer-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 51.7
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openlayer/openlayer-2026-06-20T191012.png
security:
- kind: authentication
  name: Openlayer Authentication
  slug: openlayer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Openlayer Domain Security
  slug: openlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Openlayer Vulnerability Disclosure
  slug: openlayer-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Openlayer Trust Center
  slug: openlayer-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: openlayer-create-evaluate-test
  slug: openlayer-create-evaluate-test
  url: https://artifacts.apis.io/openlayer/skills/openlayer-create-evaluate-test.md
- name: openlayer-projects-workflow
  slug: openlayer-projects-workflow
  url: https://artifacts.apis.io/openlayer/skills/openlayer-projects-workflow.md
slug: openlayer
tags:
- Artificial Intelligence
- Evaluation
- Testing
- Observability
- LLM
- MLOps
website: https://www.openlayer.com
---
