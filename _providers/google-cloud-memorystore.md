---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Google Cloud Memorystore Agentic Access
  operation_count: 51
  slug: google-cloud-memorystore-agentic-access
  summary_line: 51 operations · 27 acting
api_count: 2
apis:
- baseURL: https://memcache.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Memorystore — 38 operation(s) for projects.
  name: Google Cloud Memorystore Projects API
  phrasing_intents:
  - id: memcache.projects.locations.get
    intent: Get a Memcached location
    question: What details are available for a Memcached location?
  - id: memcache.projects.locations.list
    intent: List Memcached locations
    question: Which regions support Memcached?
  - id: memcache.projects.locations.operations.delete
    intent: Delete a Memcached long-running operation
    question: Can I delete a Memcached operation record?
  - id: memcache.projects.locations.operations.get
    intent: Get a Memcached long-running operation
    question: Has my Memcached operation finished?
  - id: memcache.projects.locations.operations.cancel
    intent: Cancel a Memcached long-running operation
    question: Can I cancel a Memcached operation that is still running?
  - id: memcache.projects.locations.operations.list
    intent: List Memcached long-running operations
    question: What Memcached operations are in progress?
  - id: memcache.projects.locations.instances.setTags
    intent: Set tags on a Memcached instance
    question: Can I attach tags directly to a Memcached instance?
  - id: memcache.projects.locations.instances.updateParameters
    intent: Stage parameters for a Memcached instance
    question: Can I stage new parameters for a Memcached instance before applying them?
  phrasing_ops: 51
  slug: google-cloud-memorystore-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Memorystore for Redis Instances API
  slug: postman-google-cloud-memorystore-instances-api
- collection_type: open
  name: Google Cloud Memorystore for Redis API
  slug: open-cloud-memorystore
- collection_type: open
  name: Google Cloud Memorystore for Redis Instances API
  slug: open-google-cloud-memorystore-instances-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/memorystore/docs/redis/create-instance-console
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/rules/google-cloud-memorystore-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-memorystore-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/rules/google-cloud-memorystore-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-memorystore-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/vocabulary/google-cloud-memorystore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-memorystore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/data-model/google-cloud-memorystore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-memorystore-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-memorystore/cli/google-cloud-memorystore-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-memorystore-cli.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/conventions/google-cloud-memorystore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-memorystore-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/lifecycle/google-cloud-memorystore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-memorystore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/errors/google-cloud-memorystore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-memorystore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/conformance/google-cloud-memorystore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-memorystore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-memorystore/llms/google-cloud-memorystore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-memorystore-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-memorystore/well-known/google-cloud-memorystore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-memorystore-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-memorystore/well-known/google-cloud-memorystore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-memorystore-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-memorystore/hosts/google-cloud-memorystore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-memorystore-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-memorystore/packages/google-cloud-memorystore-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-memorystore-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-memorystore/packages/google-cloud-memorystore-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-memorystore-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794450188158981
- group: commercial
  href: https://artifacts.apis.io/google-cloud-memorystore/plans/google-cloud-memorystore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-memorystore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-memorystore/rate-limits/google-cloud-memorystore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-memorystore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-memorystore/finops/google-cloud-memorystore-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-memorystore-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-memorystore/capabilities/google-cloud-memorystore-capability-edges.yml
  title: Google Cloud Memorystore Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-memorystore-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-memorystore/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-memorystore/agentic-access/google-cloud-memorystore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-memorystore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-memorystore/security/google-cloud-memorystore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-memorystore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-memorystore/security/google-cloud-memorystore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-memorystore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-memorystore/authentication/google-cloud-memorystore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-memorystore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-memorystore/scopes/google-cloud-memorystore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-memorystore-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/memorystore
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/memorystore/docs/redis
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/memorystore/docs/redis/auth-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/memorystore/docs/redis/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/memorystore/docs/redis/support
- group: design
  href: https://artifacts.apis.io/google-cloud-memorystore/json-ld/google-cloud-memorystore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-memorystore-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-memorystore/terms/google-cloud-memorystore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-memorystore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-memorystore/eligibility/google-cloud-memorystore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-memorystore-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-memorystore/data-license/google-cloud-memorystore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-memorystore-data-license.yml
created: '2026-03-13'
description: Google Cloud Memorystore is a fully managed in-memory data store service for Redis and Memcached. It provides a scalable, secure, and highly available caching layer that helps accelerate application performance. Memorystore automates complex tasks like provisioning, replication, failover, and patching, enabling developers to focus on building applications without managing infrastructure.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Memorystore Finops
  primary_unit: 1 gibibyte hour
  service_category: ''
  slug: google-cloud-memorystore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-memorystore.png
json_schemas:
- name: AclPolicy
  property_count: 8
  slug: google-cloud-memorystore-acl-policy
- name: BackupCollection
  property_count: 9
  slug: google-cloud-memorystore-backup-collection
- name: Backup
  property_count: 15
  slug: google-cloud-memorystore-backup
- name: Cluster
  property_count: 46
  slug: google-cloud-memorystore-cluster
- name: Instance
  property_count: 24
  slug: google-cloud-memorystore-instance
- name: ListInstancesResponse
  property_count: 3
  slug: google-cloud-memorystore-list-instances-response
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-memorystore-list-operations-response
- name: Location
  property_count: 5
  slug: google-cloud-memorystore-location
- name: Operation
  property_count: 5
  slug: google-cloud-memorystore-operation
- name: SetTagsRequest
  property_count: 4
  slug: google-cloud-memorystore-set-tags-request
- name: Google Cloud Memorystore for Redis Instance
  property_count: 19
  slug: instance
jsonld:
- class_count: 18
  name: Google Cloud Memorystore Context
  property_count: 0
  slug: google-cloud-memorystore-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Memorystore
nav: Providers
network: true
overview: 'Google Cloud Memorystore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Cache, Google Cloud, In-Memory, Memcached, and Redis.


  The Google Cloud Memorystore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Memorystore''s developer surface includes getting-started guide, CLI, sandbox, authentication, developer portal, documentation, pricing, and 37 more developer resources.'
plans:
- name: Google Cloud Memorystore Plans Pricing
  plan_count: 13
  slug: google-cloud-memorystore-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Google Cloud Memorystore Rate Limits
  slug: google-cloud-memorystore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Memorystore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-memorystore-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Memorystore API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 6
  slug: google-cloud-memorystore-rules
scopes:
- name: Google Cloud Memorystore Scopes
  scope_count: 3
  slug: google-cloud-memorystore-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.3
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
    base: 65.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 74.0
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 68.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-memorystore/google-cloud-memorystore-2026-06-20T182120.png
security:
- kind: authentication
  name: Google Cloud Memorystore Authentication
  slug: google-cloud-memorystore-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Memorystore Domain Security
  slug: google-cloud-memorystore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Memorystore Vulnerability Disclosure
  slug: google-cloud-memorystore-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-memorystore
tags:
- Cache
- Google Cloud
- In-Memory
- Memcached
- Redis
website: https://www.google.com/
---
