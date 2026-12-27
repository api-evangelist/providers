---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Google Cloud Transfer Service Agentic Access
  operation_count: 17
  slug: google-cloud-transfer-service-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 3
apis:
- baseURL: https://storagetransfer.googleapis.com
  baseurl_source: declared
  description: The Cloud Transfer Service Projects API from Google Cloud Transfer Service — 2 operation(s) for cloud transfer service projects.
  name: Google Cloud Transfer Service Cloud Transfer Service Projects API
  slug: google-cloud-transfer-service-projects-api
- baseURL: https://storagetransfer.googleapis.com
  baseurl_source: declared
  description: The GoogleServiceAccounts API from Google Cloud Transfer Service — 1 operation(s) for googleserviceaccounts.
  name: Google Cloud Transfer Service Google Service Accounts API
  slug: google-cloud-transfer-service-googleserviceaccounts-api
- baseURL: https://storagetransfer.googleapis.com
  baseurl_source: declared
  description: The TransferJobs API from Google Cloud Transfer Service — 3 operation(s) for transferjobs.
  name: Google Cloud Transfer Service Transfer Jobs API
  slug: google-cloud-transfer-service-transferjobs-api
- baseURL: https://storagetransfer.googleapis.com
  baseurl_source: declared
  description: The TransferOperations API from Google Cloud Transfer Service — 5 operation(s) for transferoperations.
  name: Google Cloud Transfer Service Transfer Operations API
  slug: google-cloud-transfer-service-transferoperations-api
artifact_total: 34
collections:
- collection_type: open
  name: Google Cloud Transfer Service Google Storage Transfer AgentPools API
  slug: open-google-cloud-transfer-service-agentpools-api
- collection_type: open
  name: Google Cloud Transfer Service Google Storage Transfer AgentPools TransferJobs API
  slug: open-google-cloud-transfer-service-transferjobs-api
- collection_type: open
  name: Google Cloud Transfer Service Google Storage Transfer AgentPools TransferOperations API
  slug: open-google-cloud-transfer-service-transferoperations-api
- collection_type: open
  name: Google Cloud Transfer Service Google Storage Transfer API
  slug: open-storage-transfer-api
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/rules/google-cloud-transfer-service-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-transfer-service-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/rules/google-cloud-transfer-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-transfer-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/vocabulary/google-cloud-transfer-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-transfer-service-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-transfer-service/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/data-model/google-cloud-transfer-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-transfer-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-transfer-service/cli/google-cloud-transfer-service-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-transfer-service-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-transfer-service/changelog/google-cloud-transfer-service-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-transfer-service-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/conventions/google-cloud-transfer-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-transfer-service-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-transfer-service/lifecycle/google-cloud-transfer-service-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-cloud-transfer-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/lifecycle/google-cloud-transfer-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-transfer-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/errors/google-cloud-transfer-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-transfer-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/conformance/google-cloud-transfer-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-transfer-service-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-transfer-service/llms/google-cloud-transfer-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-transfer-service-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-transfer-service/well-known/google-cloud-transfer-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-transfer-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-transfer-service/hosts/google-cloud-transfer-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-transfer-service-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-transfer-service/packages/google-cloud-transfer-service-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-transfer-service-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-transfer-service/packages/google-cloud-transfer-service-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-transfer-service-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S436446409:1794451872105149
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/
- group: commercial
  href: https://artifacts.apis.io/google-cloud-transfer-service/plans/google-cloud-transfer-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-transfer-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-transfer-service/rate-limits/google-cloud-transfer-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-transfer-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-transfer-service/finops/google-cloud-transfer-service-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-transfer-service-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/storage-transfer-service
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/storage-transfer/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/storage-transfer/docs/reference/rest
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: agent
  href: https://artifacts.apis.io/google-cloud-transfer-service/agentic-access/google-cloud-transfer-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-transfer-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-transfer-service/security/google-cloud-transfer-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-transfer-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-transfer-service/security/google-cloud-transfer-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-transfer-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-transfer-service/authentication/google-cloud-transfer-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-transfer-service-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-transfer-service/scopes/google-cloud-transfer-service-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-transfer-service-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/storage-transfer/docs/create-transfers
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/storage-transfer/pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-transfer-service/json-ld/google-cloud-transfer-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-transfer-service-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/storagetransfer-release-notes.xml
created: '2026-03-13'
description: Google Cloud Storage Transfer Service enables seamless data movement across object and file storage systems, including transfers from Amazon S3, Azure Blob Storage, or Cloud Storage to Cloud Storage, and from on-premises storage to Cloud Storage. It is optimized for large-scale transfers involving terabytes or petabytes of data.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Transfer Service Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-transfer-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-transfer-service.png
json_schemas:
- name: AgentPool
  property_count: 4
  slug: google-cloud-transfer-service-agent-pool
- name: CancelOperationRequest
  property_count: 0
  slug: google-cloud-transfer-service-cancel-operation-request
- name: Empty
  property_count: 0
  slug: google-cloud-transfer-service-empty
- name: GoogleServiceAccount
  property_count: 2
  slug: google-cloud-transfer-service-google-service-account
- name: Google Cloud Storage Transfer Job
  property_count: 8
  slug: google-cloud-transfer-service-job
- name: ListAgentPoolsResponse
  property_count: 2
  slug: google-cloud-transfer-service-list-agent-pools-response
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-transfer-service-list-operations-response
- name: ListTransferJobsResponse
  property_count: 2
  slug: google-cloud-transfer-service-list-transfer-jobs-response
- name: Operation
  property_count: 5
  slug: google-cloud-transfer-service-operation
- name: PauseTransferOperationRequest
  property_count: 0
  slug: google-cloud-transfer-service-pause-transfer-operation-request
- name: ResumeTransferOperationRequest
  property_count: 0
  slug: google-cloud-transfer-service-resume-transfer-operation-request
- name: RunTransferJobRequest
  property_count: 1
  slug: google-cloud-transfer-service-run-transfer-job-request
- name: TransferJob
  property_count: 15
  slug: google-cloud-transfer-service-transfer-job
- name: UpdateTransferJobRequest
  property_count: 3
  slug: google-cloud-transfer-service-update-transfer-job-request
jsonld:
- class_count: 0
  name: Google Cloud Transfer Service Context
  property_count: 5
  slug: google-cloud-transfer-service-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Transfer Service
nav: Providers
network: true
overview: 'Google Cloud Transfer Service publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cloud Transfer Service Projects API, Google Service Accounts API, Transfer Jobs API, and 1 more. Tagged areas include Microsoft Azure, Cloud Storage, Data Transfer, Migration, and S3.


  The Google Cloud Transfer Service catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Transfer Service''s developer surface includes CLI, changelog, sandbox, documentation, API reference, support, authentication, and 35 more developer resources.'
plans:
- name: Google Cloud Transfer Service Plans Pricing
  plan_count: 7
  slug: google-cloud-transfer-service-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: Google Cloud Transfer Service Rate Limits
  slug: google-cloud-transfer-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Transfer Service — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-transfer-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Transfer Service API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-transfer-service-rules
scopes:
- name: Google Cloud Transfer Service Scopes
  scope_count: 1
  slug: google-cloud-transfer-service-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 78.6
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-transfer-service/google-cloud-transfer-service-2026-06-20T182144.png
security:
- kind: authentication
  name: Google Cloud Transfer Service Authentication
  slug: google-cloud-transfer-service-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Transfer Service Domain Security
  slug: google-cloud-transfer-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Transfer Service Vulnerability Disclosure
  slug: google-cloud-transfer-service-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: run-and-monitor-transfer
  slug: google-cloud-transfer-service-run-and-monitor-transfer
  url: https://artifacts.apis.io/google-cloud-transfer-service/skills/google-cloud-transfer-service-run-and-monitor-transfer.md
slug: google-cloud-transfer-service
tags:
- Microsoft Azure
- Cloud Storage
- Data Transfer
- Migration
- S3
- Storage
- Google Cloud
website: https://cloud.google.com/storage-transfer-service
---
