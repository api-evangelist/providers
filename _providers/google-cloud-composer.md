---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Google Cloud Composer Agentic Access
  operation_count: 31
  slug: google-cloud-composer-agentic-access
  summary_line: 31 operations · 20 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://composer.googleapis.com
  baseurl_source: declared
  description: The Cloud Composer Projects API from Google Cloud Composer — 21 operation(s) for cloud composer projects.
  name: Google Cloud Composer Cloud Composer Projects API
  phrasing_intents:
  - id: composer.projects.locations.operations.get
    intent: Get a long-running operation
    question: How do I check the status of a long-running operation?
  - id: composer.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: How do I delete an operation record I'm no longer interested in?
  - id: composer.projects.locations.operations.list
    intent: List long-running operations
    question: Which long-running operations have run in my project?
  - id: composer.projects.locations.environments.stopAirflowCommand
    intent: Stop an Airflow command execution
    question: How do I stop a running Airflow CLI command?
  - id: composer.projects.locations.environments.restartWebServer
    intent: Restart an Airflow web server
    question: How do I restart the Airflow web server in an environment?
  - id: composer.projects.locations.environments.fetchDatabaseProperties
    intent: Fetch an environment's database properties
    question: What database properties does my Composer environment use?
  - id: composer.projects.locations.environments.checkUpgrade
    intent: Check an environment upgrade
    question: Will upgrading my Composer environment succeed?
  - id: composer.projects.locations.environments.saveSnapshot
    intent: Save a snapshot of an environment
    question: How do I back up my Composer environment state?
  phrasing_ops: 31
  slug: google-cloud-composer-projects-api
- baseURL: https://composer.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing Composer environments
  name: Google Cloud Composer Environments API
  slug: google-cloud-composer-environments-api
- baseURL: https://composer.googleapis.com/v1
  baseurl_source: declared
  description: Long-running operation management
  name: Google Cloud Composer Operations API
  slug: google-cloud-composer-operations-api
- baseURL: https://composer.googleapis.com/v1
  baseurl_source: declared
  description: Operations for listing available image versions
  name: Google Cloud Composer image versions API
  slug: google-cloud-composer-image-versions-api
artifact_total: 31
collections:
- collection_type: postman
  name: Google Cloud Composer Environments API
  slug: postman-google-cloud-composer-environments-api
- collection_type: postman
  name: Google Cloud Composer Environments ImageVersions API
  slug: postman-google-cloud-composer-imageversions-api
- collection_type: postman
  name: Google Cloud Composer Environments Operations API
  slug: postman-google-cloud-composer-operations-api
- collection_type: open
  name: Google Cloud Composer Environments API
  slug: open-google-cloud-composer-environments-api
- collection_type: open
  name: Google Cloud Composer Environments ImageVersions API
  slug: open-google-cloud-composer-imageversions-api
- collection_type: open
  name: Google Cloud Composer Environments Operations API
  slug: open-google-cloud-composer-operations-api
- collection_type: open
  name: Google Cloud Composer API
  slug: open-google-cloud-composer
common:
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/compliance
- group: other
  href: https://artifacts.apis.io/google-cloud-composer/overlays/google-cloud-composer-projects-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-composer-projects-api-phrasing-overlay.yaml
- group: other
  title: ''
  type: Leadership
  url: https://cloud.google.com/products/management
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/sdk/gcloud/reference
- group: auth
  href: https://artifacts.apis.io/google-cloud-composer/security/google-cloud-composer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-cloud-composer-trust-center.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/rules/google-cloud-composer-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-composer-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/rules/google-cloud-composer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-composer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/vocabulary/google-cloud-composer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-composer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-composer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/data-model/google-cloud-composer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-composer-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-composer/cli/google-cloud-composer-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-composer-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-composer/changelog/google-cloud-composer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-composer-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/conventions/google-cloud-composer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-composer-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/lifecycle/google-cloud-composer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-composer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/errors/google-cloud-composer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-composer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/conformance/google-cloud-composer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-composer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-composer/llms/google-cloud-composer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-composer-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-composer/well-known/google-cloud-composer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-composer-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-composer/hosts/google-cloud-composer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-cloud-composer-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-composer/packages/google-cloud-composer-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-composer-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-composer/packages/google-cloud-composer-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-composer-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794446615910342
- group: commercial
  href: https://artifacts.apis.io/google-cloud-composer/plans/google-cloud-composer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-composer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-composer/rate-limits/google-cloud-composer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-composer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-composer/finops/google-cloud-composer-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-composer-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-composer/capabilities/google-cloud-composer-capability-edges.yml
  title: Google Cloud Composer Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-cloud-composer-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/composer
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-composer/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-composer/agentic-access/google-cloud-composer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-composer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-composer/security/google-cloud-composer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-composer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-composer/security/google-cloud-composer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-composer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-composer/authentication/google-cloud-composer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-composer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-composer/scopes/google-cloud-composer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-composer-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/composer
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/composer/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/composer/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/composer/pricing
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
  url: https://cloud.google.com/composer/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-composer/json-ld/google-cloud-composer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-composer-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-composer/terms/google-cloud-composer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-composer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-composer/eligibility/google-cloud-composer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-composer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-composer/ai-preferences/google-cloud-composer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-composer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-composer/data-license/google-cloud-composer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-composer-data-license.yml
created: '2026-03-13'
description: Google Cloud Composer is a fully managed workflow orchestration service built on Apache Airflow. It helps users author, schedule, and monitor data pipelines that span across clouds and on-premises data centers. Google now brands the service Managed Service for Apache Airflow (Gen 2 / Gen 3, Airflow 3); the REST API remains Cloud Composer API v1 at composer.googleapis.com with official client libraries in Python, Node.js, Java, Go, .NET and Ruby.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Composer Finops
  primary_unit: hour
  service_category: ''
  slug: google-cloud-composer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-composer.png
json_schemas:
- name: CheckUpgradeRequest
  property_count: 1
  slug: google-cloud-composer-check-upgrade-request
- name: Google Cloud Composer Environment
  property_count: 7
  slug: google-cloud-composer-environment
- name: LoadSnapshotRequest
  property_count: 5
  slug: google-cloud-composer-load-snapshot-request
- name: Operation
  property_count: 5
  slug: google-cloud-composer-operation
- name: UserWorkloadsConfigMap
  property_count: 2
  slug: google-cloud-composer-user-workloads-config-map
- name: UserWorkloadsSecret
  property_count: 2
  slug: google-cloud-composer-user-workloads-secret
jsonld:
- class_count: 8
  name: Google Cloud Composer Context
  property_count: 1
  slug: google-cloud-composer-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Composer
nav: Providers
network: true
overview: 'Google Cloud Composer is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Cloud Composer Projects API, Environments API, Operations API, and 1 more. Tagged areas include Apache Airflow, Data Pipeline, Google Cloud, Workflow Orchestration, and Managed Airflow.


  The Google Cloud Composer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Composer''s developer surface includes engineering blog, API reference, CLI, changelog, sandbox, authentication, developer portal, and 45 more developer resources.'
plans:
- name: Google Cloud Composer Plans Pricing
  plan_count: 17
  slug: google-cloud-composer-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 9
  name: Google Cloud Composer Rate Limits
  slug: google-cloud-composer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Composer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-composer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Composer API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 6
  slug: google-cloud-composer-rules
scopes:
- name: Google Cloud Composer Scopes
  scope_count: 1
  slug: google-cloud-composer-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 77.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.48
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 82.0
    discoverability: 80.4
    operational_transparency: 71.4
  previous_composite: 77.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-composer/google-cloud-composer-2026-06-20T182052.png
security:
- kind: authentication
  name: Google Cloud Composer Authentication
  slug: google-cloud-composer-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Composer Domain Security
  slug: google-cloud-composer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Composer Vulnerability Disclosure
  slug: google-cloud-composer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Cloud Composer Trust Center
  slug: google-cloud-composer-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: run-airflow-command
  slug: google-cloud-composer-run-airflow-command
  url: https://artifacts.apis.io/google-cloud-composer/skills/google-cloud-composer-run-airflow-command.md
- name: snapshot-environment
  slug: google-cloud-composer-snapshot-environment
  url: https://artifacts.apis.io/google-cloud-composer/skills/google-cloud-composer-snapshot-environment.md
slug: google-cloud-composer
tags:
- Apache Airflow
- Data Pipeline
- Google Cloud
- Workflow Orchestration
- Managed Airflow
- Orchestration
website: https://cloud.google.com/composer
---
