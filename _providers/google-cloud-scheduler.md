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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Google Cloud Scheduler Agentic Access
  operation_count: 8
  slug: google-cloud-scheduler-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://cloudscheduler.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Scheduler — 5 operation(s) for projects.
  name: Google Cloud Scheduler Projects API
  slug: google-cloud-scheduler-projects-api
artifact_total: 15
collections:
- collection_type: open
  name: Google Cloud Scheduler Projects API
  slug: open-google-cloud-scheduler-projects-api
- collection_type: open
  name: Google Cloud Scheduler API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/rules/google-cloud-scheduler-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-scheduler-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/rules/google-cloud-scheduler-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-scheduler-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/json-ld/google-cloud-scheduler-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-scheduler-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/vocabulary/google-cloud-scheduler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-scheduler-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-scheduler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/data-model/google-cloud-scheduler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-scheduler-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-scheduler/cli/google-cloud-scheduler-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-scheduler-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-scheduler/changelog/google-cloud-scheduler-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-scheduler-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/conventions/google-cloud-scheduler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-scheduler-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/lifecycle/google-cloud-scheduler-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-scheduler-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/errors/google-cloud-scheduler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-scheduler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/conformance/google-cloud-scheduler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-scheduler-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-scheduler/grpc/google-cloud-scheduler-target.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-scheduler-target.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-scheduler/grpc/google-cloud-scheduler-job.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-scheduler-job.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-scheduler/llms/google-cloud-scheduler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-scheduler-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-scheduler/well-known/google-cloud-scheduler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-scheduler-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-scheduler/hosts/google-cloud-scheduler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-scheduler-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-scheduler/packages/google-cloud-scheduler-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-scheduler-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-scheduler/packages/google-cloud-scheduler-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-scheduler-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-16334756:1794450193699502
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/scheduler/docs/schedule-run-cron-job
- group: auth
  href: https://artifacts.apis.io/google-cloud-scheduler/scopes/google-cloud-scheduler-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-scheduler-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-scheduler/authentication/google-cloud-scheduler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-scheduler-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-scheduler/plans/google-cloud-scheduler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-scheduler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-scheduler/rate-limits/google-cloud-scheduler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-scheduler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-scheduler/finops/google-cloud-scheduler-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-scheduler-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/scheduler
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/scheduler/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/scheduler/docs/reference/rest
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/scheduler/docs/support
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
  type: SLA
  url: https://cloud.google.com/scheduler/sla
- group: agent
  href: https://artifacts.apis.io/google-cloud-scheduler/agentic-access/google-cloud-scheduler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-scheduler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-scheduler/security/google-cloud-scheduler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-scheduler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-scheduler/security/google-cloud-scheduler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-scheduler-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/scheduler/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/scheduler/pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-scheduler/json-ld/json-ld.json
  title: ''
  type: JSONLD
  url: json-ld/json-ld.json
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google Cloud Scheduler is a fully managed enterprise-grade cron job scheduler. It allows you to schedule virtually any job, including batch, big data jobs, cloud infrastructure operations, and more. Cloud Scheduler reliably sends requests to HTTP endpoints, Pub/Sub topics, or App Engine applications on a recurring schedule, with automatic retries in case of failure and configurable retry policies.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Scheduler Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-scheduler-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-scheduler.png
jsonld:
- class_count: 16
  name: Google Cloud Scheduler Context
  property_count: 54
  slug: google-cloud-scheduler-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Scheduler
nav: Providers
network: true
overview: 'Google Cloud Scheduler is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Automation, Cloud, Cron, Google Cloud, and Job.


  The Google Cloud Scheduler catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Scheduler''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, support, and 37 more developer resources.'
plans:
- name: Google Cloud Scheduler Plans Pricing
  plan_count: 2
  slug: google-cloud-scheduler-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Google Cloud Scheduler Rate Limits
  slug: google-cloud-scheduler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Scheduler — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-scheduler-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Scheduler API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-scheduler-rules
scopes:
- name: Google Cloud Scheduler Scopes
  scope_count: 1
  slug: google-cloud-scheduler-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.9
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
    base: 65.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.88
  coverage:
    artifact_dirs: 35
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 78.5
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 68.9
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-scheduler/google-cloud-scheduler-2026-06-20T182135.png
security:
- kind: authentication
  name: Google Cloud Scheduler Authentication
  slug: google-cloud-scheduler-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Scheduler Domain Security
  slug: google-cloud-scheduler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Scheduler Vulnerability Disclosure
  slug: google-cloud-scheduler-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: manage-scheduler-jobs
  slug: google-cloud-scheduler-manage-jobs
  url: https://artifacts.apis.io/google-cloud-scheduler/skills/google-cloud-scheduler-manage-jobs.md
slug: google-cloud-scheduler
tags:
- Automation
- Cloud
- Cron
- Google Cloud
- Job
- Scheduler
- Scheduling
website: https://cloud.google.com/scheduler
---
