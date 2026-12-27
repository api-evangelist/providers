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
    idempotency: documented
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
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Google Cloud Tasks Agentic Access
  operation_count: 24
  slug: google-cloud-tasks-agentic-access
  summary_line: 24 operations · 15 acting
api_count: 1
apis:
- baseURL: https://cloudtasks.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Tasks — 5 operation(s) for projects.
  name: Google Cloud Tasks Projects API
  phrasing_intents:
  - id: cloudtasks.projects.locations.list
    intent: List Cloud Tasks locations
    question: Which regions and zones support Cloud Tasks?
  - id: cloudtasks.projects.locations.updateCmekConfig
    intent: Set a location's CMEK config
    question: How do I encrypt tasks in a location with my own KMS key?
  - id: cloudtasks.projects.locations.getCmekConfig
    intent: Get a location's CMEK config
    question: Which customer-managed key encrypts tasks in a location?
  - id: cloudtasks.projects.locations.get
    intent: Get a location's details
    question: What information is returned for a single Cloud Tasks location?
  - id: cloudtasks.projects.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running Cloud Tasks operation finished yet?
  - id: cloudtasks.projects.locations.queues.purge
    intent: Purge all tasks from a queue
    question: How do I delete every task in a queue at once?
  - id: cloudtasks.projects.locations.queues.setIamPolicy
    intent: Set the IAM policy on a queue
    question: How do I grant a service account permission to a Cloud Tasks queue?
  - id: cloudtasks.projects.locations.queues.get
    intent: Get a queue's configuration
    question: What retry settings and rate limits does a queue have?
  phrasing_ops: 24
  slug: google-cloud-tasks-projects-api
artifact_total: 17
collections:
- collection_type: postman
  name: Google Cloud Tasks Projects API
  slug: postman-google-cloud-tasks-projects-api
- collection_type: open
  name: Google Cloud Tasks Projects API
  slug: open-google-cloud-tasks-projects-api
- collection_type: open
  name: Google Cloud Tasks API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/conventions/google-cloud-tasks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-tasks-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/rules/google-cloud-tasks-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-tasks-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/rules/google-cloud-tasks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-tasks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/json-ld/google-cloud-tasks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-tasks-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/vocabulary/google-cloud-tasks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-tasks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-tasks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/data-model/google-cloud-tasks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-tasks-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-tasks/cli/google-cloud-tasks-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-tasks-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-tasks/changelog/google-cloud-tasks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-tasks-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/conventions/google-cloud-tasks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-tasks-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/lifecycle/google-cloud-tasks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-tasks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/errors/google-cloud-tasks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-tasks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/conformance/google-cloud-tasks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-tasks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-tasks/llms/google-cloud-tasks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-tasks-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-tasks/well-known/google-cloud-tasks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-tasks-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-tasks/well-known/google-cloud-tasks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-tasks-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-tasks/hosts/google-cloud-tasks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-tasks-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-tasks/packages/google-cloud-tasks-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-tasks-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-tasks/packages/google-cloud-tasks-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-tasks-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1964969195:1794451871937210
- group: auth
  href: https://artifacts.apis.io/google-cloud-tasks/authentication/google-cloud-tasks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-tasks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-tasks/scopes/google-cloud-tasks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-tasks-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-tasks/plans/google-cloud-tasks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-tasks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-tasks/rate-limits/google-cloud-tasks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-tasks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-tasks/finops/google-cloud-tasks-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-tasks-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-tasks/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-tasks/agentic-access/google-cloud-tasks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-tasks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-tasks/security/google-cloud-tasks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-tasks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-tasks/security/google-cloud-tasks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-tasks-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/tasks
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/tasks/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/tasks/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/tasks/pricing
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
  url: https://cloud.google.com/tasks/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-tasks/json-ld/json-ld.json
  title: ''
  type: JSONLD
  url: json-ld/json-ld.json
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/cloud-tasks-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-tasks/terms/google-cloud-tasks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-tasks-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-tasks/data-license/google-cloud-tasks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-tasks-data-license.yml
created: '2026-03-13'
description: Google Cloud Tasks enables you to manage the execution of large numbers of distributed tasks. Cloud Tasks lets you create and dispatch tasks to worker services running on App Engine or any arbitrary HTTP endpoint, with automatic rate limiting, retry logic, and task deduplication. It provides a fully managed service for asynchronous task execution, allowing you to offload work from your main application and process it reliably in the background.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Tasks Finops
  primary_unit: 1,000,000 count
  service_category: ''
  slug: google-cloud-tasks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-tasks.png
jsonld:
- class_count: 40
  name: Google Cloud Tasks Context
  property_count: 94
  slug: google-cloud-tasks-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Tasks
nav: Providers
network: true
overview: 'Google Cloud Tasks is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Asynchronous, Background Jobs, Distributed Systems, Google Cloud, and Queues.


  The Google Cloud Tasks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Tasks'' developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 40 more developer resources.'
plans:
- name: Google Cloud Tasks Plans Pricing
  plan_count: 2
  slug: google-cloud-tasks-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 6
  name: Google Cloud Tasks Rate Limits
  slug: google-cloud-tasks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Tasks — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-tasks-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Tasks API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: google-cloud-tasks-rules
scopes:
- name: Google Cloud Tasks Scopes
  scope_count: 1
  slug: google-cloud-tasks-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.92
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 75.0
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 11.1
screenshot: https://apis.io/screenshots/google-cloud-tasks/google-cloud-tasks-2026-06-20T182142.png
security:
- kind: authentication
  name: Google Cloud Tasks Authentication
  slug: google-cloud-tasks-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Tasks Domain Security
  slug: google-cloud-tasks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Tasks Vulnerability Disclosure
  slug: google-cloud-tasks-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: drain-queue
  slug: google-cloud-tasks-drain-queue
  url: https://artifacts.apis.io/google-cloud-tasks/skills/google-cloud-tasks-drain-queue.md
- name: enqueue-http-task
  slug: google-cloud-tasks-enqueue-http-task
  url: https://artifacts.apis.io/google-cloud-tasks/skills/google-cloud-tasks-enqueue-http-task.md
slug: google-cloud-tasks
tags:
- Asynchronous
- Background Jobs
- Distributed Systems
- Google Cloud
- Queues
- Task
website: https://www.google.com/
---
