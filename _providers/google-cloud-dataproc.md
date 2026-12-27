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
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 2
  name: Google Cloud Dataproc Agentic Access
  operation_count: 180
  slug: google-cloud-dataproc-agentic-access
  summary_line: 180 operations · 87 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://dataproc.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Dataproc — 143 operation(s) for projects.
  name: Google Cloud Dataproc Projects API
  slug: google-cloud-dataproc-projects-api
artifact_total: 33
collections:
- collection_type: postman
  name: Google Cloud Dataproc Clusters API
  slug: postman-google-cloud-dataproc-clusters-api
- collection_type: postman
  name: Google Cloud Dataproc Clusters Jobs API
  slug: postman-google-cloud-dataproc-jobs-api
- collection_type: postman
  name: Google Cloud Dataproc Clusters WorkflowTemplates API
  slug: postman-google-cloud-dataproc-workflowtemplates-api
- collection_type: open
  name: Google Cloud Dataproc API
  slug: open-cloud-dataproc
- collection_type: open
  name: Google Cloud Dataproc Clusters API
  slug: open-google-cloud-dataproc-clusters-api
- collection_type: open
  name: Google Cloud Dataproc Clusters Jobs API
  slug: open-google-cloud-dataproc-jobs-api
- collection_type: open
  name: Google Cloud Dataproc Clusters WorkflowTemplates API
  slug: open-google-cloud-dataproc-workflowtemplates-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/rules/google-cloud-dataproc-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dataproc-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/rules/google-cloud-dataproc-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-dataproc-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/vocabulary/google-cloud-dataproc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-dataproc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-dataproc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/data-model/google-cloud-dataproc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-dataproc-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dataproc/cli/google-cloud-dataproc-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-dataproc-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dataproc/changelog/google-cloud-dataproc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-dataproc-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/conventions/google-cloud-dataproc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-dataproc-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/conventions/google-cloud-dataproc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-dataproc-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-version-clusters
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/lifecycle/google-cloud-dataproc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-dataproc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/errors/google-cloud-dataproc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-dataproc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/conformance/google-cloud-dataproc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-dataproc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-dataproc/llms/google-cloud-dataproc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-dataproc-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-dataproc/well-known/google-cloud-dataproc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-dataproc-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-dataproc/well-known/google-cloud-dataproc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-dataproc-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dataproc/hosts/google-cloud-dataproc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-dataproc-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dataproc/packages/google-cloud-dataproc-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-dataproc-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-dataproc/packages/google-cloud-dataproc-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-dataproc-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S322151389:1794446619128046
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dataproc/plans/google-cloud-dataproc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-dataproc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-dataproc/rate-limits/google-cloud-dataproc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-dataproc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dataproc/finops/google-cloud-dataproc-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-dataproc-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dataproc/capabilities/google-cloud-dataproc-capability-edges.yml
  title: Google Cloud Dataproc Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-dataproc-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-dataproc/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-dataproc/agentic-access/google-cloud-dataproc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-dataproc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dataproc/security/google-cloud-dataproc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-dataproc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dataproc/security/google-cloud-dataproc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-dataproc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dataproc/authentication/google-cloud-dataproc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-dataproc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-dataproc/scopes/google-cloud-dataproc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-dataproc-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudDataproc
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/dataproc
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/dataproc/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/dataproc/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/dataproc/docs/concepts/iam
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/dataproc/pricing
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
  url: https://cloud.google.com/dataproc/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-dataproc/json-ld/google-cloud-dataproc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-dataproc-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dataproc/terms/google-cloud-dataproc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-dataproc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-dataproc/eligibility/google-cloud-dataproc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-dataproc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-dataproc/ai-preferences/google-cloud-dataproc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-dataproc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-dataproc/data-license/google-cloud-dataproc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-dataproc-data-license.yml
created: '2026-03-13'
description: Google Cloud Dataproc is a fully managed and highly scalable service for running Apache Spark, Apache Hadoop, Apache Flink, Presto, and other open-source data processing frameworks. It enables batch processing, querying, streaming, and machine learning use cases with cluster management that takes seconds instead of minutes, along with per-second billing and autoscaling capabilities.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Dataproc Finops
  primary_unit: hour
  service_category: ''
  slug: google-cloud-dataproc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-dataproc.png
json_schemas:
- name: Google Cloud Dataproc Cluster
  property_count: 6
  slug: cluster
- name: Batch
  property_count: 18
  slug: google-cloud-dataproc-batch
- name: Cluster
  property_count: 9
  slug: google-cloud-dataproc-cluster
- name: Federation
  property_count: 11
  slug: google-cloud-dataproc-federation
- name: Job
  property_count: 22
  slug: google-cloud-dataproc-job
- name: MigrationExecution
  property_count: 7
  slug: google-cloud-dataproc-migration-execution
- name: Operation
  property_count: 5
  slug: google-cloud-dataproc-operation
- name: Policy
  property_count: 3
  slug: google-cloud-dataproc-policy
- name: RestoreServiceRequest
  property_count: 4
  slug: google-cloud-dataproc-restore-service-request
- name: Service
  property_count: 26
  slug: google-cloud-dataproc-service
- name: Session
  property_count: 16
  slug: google-cloud-dataproc-session
- name: WorkflowTemplate
  property_count: 11
  slug: google-cloud-dataproc-workflow-template
jsonld:
- class_count: 21
  name: Google Cloud Dataproc Context
  property_count: 0
  slug: google-cloud-dataproc-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Dataproc
nav: Providers
network: true
overview: 'Google Cloud Dataproc publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Big Data, Data Processing, Google Cloud, Hadoop, and Spark.


  The Google Cloud Dataproc catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Dataproc''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud Dataproc Plans Pricing
  plan_count: 14
  slug: google-cloud-dataproc-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 9
  name: Google Cloud Dataproc Rate Limits
  slug: google-cloud-dataproc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Dataproc — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-dataproc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Dataproc API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: google-cloud-dataproc-rules
scopes:
- name: Google Cloud Dataproc Scopes
  scope_count: 3
  slug: google-cloud-dataproc-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.6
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
    base: 71.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.6
  coverage:
    artifact_dirs: 44
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 75.7
    discoverability: 83.9
    operational_transparency: 78.6
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-dataproc/google-cloud-dataproc-2026-06-20T182106.png
security:
- kind: authentication
  name: Google Cloud Dataproc Authentication
  slug: google-cloud-dataproc-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Dataproc Domain Security
  slug: google-cloud-dataproc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Dataproc Vulnerability Disclosure
  slug: google-cloud-dataproc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: cluster-job
  slug: google-cloud-dataproc-cluster-job
  url: https://artifacts.apis.io/google-cloud-dataproc/skills/google-cloud-dataproc-cluster-job.md
- name: run-spark-batch
  slug: google-cloud-dataproc-run-spark-batch
  url: https://artifacts.apis.io/google-cloud-dataproc/skills/google-cloud-dataproc-run-spark-batch.md
slug: google-cloud-dataproc
tags:
- Big Data
- Data Processing
- Google Cloud
- Hadoop
- Spark
website: https://www.google.com/
---
