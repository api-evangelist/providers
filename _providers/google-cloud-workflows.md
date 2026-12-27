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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Google Cloud Workflows Agentic Access
  operation_count: 21
  slug: google-cloud-workflows-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 2
apis:
- baseURL: https://workflowexecutions.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Workflows — 16 operation(s) for projects.
  name: Google Cloud Workflows Projects API
  phrasing_intents:
  - id: workflowexecutions.projects.locations.workflows.triggerPubsubExecution
    intent: Trigger a Pub/Sub push execution of a workflow
    question: How do I start a workflow execution by pushing a Pub/Sub message to it?
  - id: workflowexecutions.projects.locations.workflows.executions.exportData
    intent: Export all execution metadata
    question: Can I get the full execution record without the large step history?
  - id: workflowexecutions.projects.locations.workflows.executions.list
    intent: List a workflow's executions
    question: Which executions have run on a particular workflow?
  - id: workflowexecutions.projects.locations.workflows.executions.create
    intent: Start a new execution of a workflow
    question: How do I kick off a workflow with an input argument?
  - id: workflowexecutions.projects.locations.workflows.executions.get
    intent: Get a workflow execution
    question: What state is a particular execution in right now?
  - id: workflowexecutions.projects.locations.workflows.executions.cancel
    intent: Cancel a running workflow execution
    question: Can I stop a workflow execution that is still running?
  - id: workflowexecutions.projects.locations.workflows.executions.deleteExecutionHistory
    intent: Delete all step history of an execution
    question: Can I clear the step history from an old workflow execution?
  - id: workflowexecutions.projects.locations.workflows.executions.callbacks.list
    intent: List a running execution's callbacks
    question: Which callbacks are still active on a running workflow execution?
  phrasing_ops: 21
  slug: google-cloud-workflows-projects-api
artifact_total: 15
collections:
- collection_type: postman
  name: Google Cloud Workflows Projects API
  slug: postman-google-cloud-workflows-projects-api
- collection_type: open
  name: Google Cloud Workflows Projects API
  slug: open-google-cloud-workflows-projects-api
- collection_type: open
  name: Google Cloud Workflows API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/rules/google-cloud-workflows-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-workflows-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/rules/google-cloud-workflows-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-workflows-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/json-ld/google-cloud-workflows-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-workflows-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/vocabulary/google-cloud-workflows-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-workflows-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/data-model/google-cloud-workflows-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-workflows-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-workflows/changelog/google-cloud-workflows-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-workflows-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/lifecycle/google-cloud-workflows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-workflows-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/errors/google-cloud-workflows-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-workflows-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/conformance/google-cloud-workflows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-workflows-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-workflows/llms/google-cloud-workflows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-workflows-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-workflows/well-known/google-cloud-workflows-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-workflows-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-workflows/well-known/google-cloud-workflows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-workflows-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-workflows/hosts/google-cloud-workflows-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-workflows-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-workflows/packages/google-cloud-workflows-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-workflows-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-workflows/packages/google-cloud-workflows-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-workflows-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S436446409:1794451877933345
- group: auth
  href: https://artifacts.apis.io/google-cloud-workflows/scopes/google-cloud-workflows-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-workflows-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-workflows/authentication/google-cloud-workflows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-workflows-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-workflows/plans/google-cloud-workflows-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-workflows-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-workflows/rate-limits/google-cloud-workflows-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-workflows-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-workflows/finops/google-cloud-workflows-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-workflows-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-workflows/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-workflows/agentic-access/google-cloud-workflows-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-workflows-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-workflows/security/google-cloud-workflows-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-workflows-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-workflows/security/google-cloud-workflows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-workflows-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/workflows
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/workflows/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/workflows/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/workflows/pricing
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
  url: https://cloud.google.com/workflows/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-workflows/json-ld/json-ld.json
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
  url: https://docs.cloud.google.com/feeds/workflows-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-workflows/terms/google-cloud-workflows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-workflows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-workflows/eligibility/google-cloud-workflows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-workflows-eligibility.yml
created: '2026-03-13'
description: Google Cloud Workflows is a serverless orchestration service that lets you combine Google Cloud services and APIs into flexible, automated workflows. Workflows manages the order of execution, including handling retries, waiting, and polling, and ensures reliable execution despite hardware and networking interruptions. It supports conditional logic, subworkflows, and connectors to integrate with other Google Cloud products.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Workflows Finops
  primary_unit: 1,000 internal steps
  service_category: ''
  slug: google-cloud-workflows-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-workflows.png
jsonld:
- class_count: 28
  name: Google Cloud Workflows Context
  property_count: 82
  slug: google-cloud-workflows-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Workflows
nav: Providers
network: true
overview: 'Google Cloud Workflows publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Automation, Google Cloud, Integration, Orchestration, and Serverless.


  The Google Cloud Workflows catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Workflows'' developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 36 more developer resources.'
plans:
- name: Google Cloud Workflows Plans Pricing
  plan_count: 4
  slug: google-cloud-workflows-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Google Cloud Workflows Rate Limits
  slug: google-cloud-workflows-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Workflows — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-workflows-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Workflows API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-workflows-rules
scopes:
- name: Google Cloud Workflows Scopes
  scope_count: 1
  slug: google-cloud-workflows-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.1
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
    base: 64.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.08
  coverage:
    artifact_dirs: 40
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
screenshot: https://apis.io/screenshots/google-cloud-workflows/google-cloud-workflows-2026-06-20T182150.png
security:
- kind: authentication
  name: Google Cloud Workflows Authentication
  slug: google-cloud-workflows-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Workflows Domain Security
  slug: google-cloud-workflows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Workflows Vulnerability Disclosure
  slug: google-cloud-workflows-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-workflows
tags:
- Automation
- Google Cloud
- Integration
- Orchestration
- Serverless
- Workflows
website: https://www.google.com/
---
