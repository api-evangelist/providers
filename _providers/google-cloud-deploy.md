---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band_gated_from: agent-native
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
    dry_run_mode: true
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
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Google Cloud Deploy Agentic Access
  operation_count: 61
  slug: google-cloud-deploy-agentic-access
  summary_line: 61 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://clouddeploy.googleapis.com
  baseurl_source: declared
  description: The Cloud Deploy Projects API from Google Cloud Deploy — 43 operation(s) for cloud deploy projects.
  name: Google Cloud Deploy Cloud Deploy Projects API
  phrasing_intents:
  - id: clouddeploy.projects.locations.getConfig
    intent: Get Cloud Deploy location config
    question: What configuration does Cloud Deploy use for a particular region?
  - id: clouddeploy.projects.locations.list
    intent: List Cloud Deploy locations
    question: Which regions support Cloud Deploy?
  - id: clouddeploy.projects.locations.get
    intent: Get a Cloud Deploy location
    question: What details are available for one Cloud Deploy region?
  - id: clouddeploy.projects.locations.customTargetTypes.delete
    intent: Delete a custom target type
    question: Can I remove a custom target type from a region?
  - id: clouddeploy.projects.locations.customTargetTypes.patch
    intent: Update a custom target type
    question: Can I change the tasks or custom actions of a custom target type?
  - id: clouddeploy.projects.locations.customTargetTypes.get
    intent: Get a custom target type
    question: What tasks and custom actions does a custom target type define?
  - id: clouddeploy.projects.locations.customTargetTypes.create
    intent: Create a custom target type
    question: How do I define a new custom target type for a region?
  - id: clouddeploy.projects.locations.customTargetTypes.list
    intent: List custom target types
    question: Which custom target types are defined in a region?
  phrasing_ops: 61
  slug: google-cloud-deploy-projects-api
artifact_total: 27
collections:
- collection_type: postman
  name: Google Cloud Deploy DeliveryPipelines API
  slug: postman-google-cloud-deploy-deliverypipelines-api
- collection_type: postman
  name: Google Cloud Deploy DeliveryPipelines Releases API
  slug: postman-google-cloud-deploy-releases-api
- collection_type: postman
  name: Google Cloud Deploy DeliveryPipelines Rollouts API
  slug: postman-google-cloud-deploy-rollouts-api
- collection_type: postman
  name: Google Cloud Deploy DeliveryPipelines Targets API
  slug: postman-google-cloud-deploy-targets-api
- collection_type: open
  name: Google Cloud Deploy API
  slug: open-cloud-deploy-api
- collection_type: open
  name: Google Cloud Deploy DeliveryPipelines API
  slug: open-google-cloud-deploy-deliverypipelines-api
- collection_type: open
  name: Google Cloud Deploy DeliveryPipelines Releases API
  slug: open-google-cloud-deploy-releases-api
- collection_type: open
  name: Google Cloud Deploy DeliveryPipelines Rollouts API
  slug: open-google-cloud-deploy-rollouts-api
- collection_type: open
  name: Google Cloud Deploy DeliveryPipelines Targets API
  slug: open-google-cloud-deploy-targets-api
common:
- group: build
  href: https://artifacts.apis.io/google-cloud-deploy/cli/google-cloud-deploy-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-deploy-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-deploy/changelog/google-cloud-deploy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-deploy-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/conventions/google-cloud-deploy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-deploy-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/conventions/google-cloud-deploy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-deploy-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/lifecycle/google-cloud-deploy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-deploy-lifecycle.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/deploy/docs/setup
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/rules/google-cloud-deploy-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-deploy-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/rules/google-cloud-deploy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-deploy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/vocabulary/google-cloud-deploy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-deploy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/data-model/google-cloud-deploy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-deploy-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/errors/google-cloud-deploy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-deploy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/conformance/google-cloud-deploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-deploy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-deploy/llms/google-cloud-deploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-deploy-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-deploy/well-known/google-cloud-deploy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-deploy-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-deploy/well-known/google-cloud-deploy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-deploy-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-deploy/hosts/google-cloud-deploy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-deploy-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-deploy/packages/google-cloud-deploy-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-deploy-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-deploy/packages/google-cloud-deploy-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-deploy-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794446621946960
- group: commercial
  href: https://artifacts.apis.io/google-cloud-deploy/plans/google-cloud-deploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-deploy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-deploy/rate-limits/google-cloud-deploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-deploy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-deploy/finops/google-cloud-deploy-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-deploy-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-deploy/capabilities/google-cloud-deploy-capability-edges.yml
  title: Google Cloud Deploy Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-deploy-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-deploy/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-deploy/agentic-access/google-cloud-deploy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-deploy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-deploy/security/google-cloud-deploy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-deploy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-deploy/security/google-cloud-deploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-deploy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-deploy/authentication/google-cloud-deploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-deploy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-deploy/scopes/google-cloud-deploy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-deploy-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/deploy
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/deploy/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/deploy/docs/api/reference/rest#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/deploy/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/deploy
- group: build
  title: ''
  type: CLI
  url: https://cloud.google.com/sdk/gcloud/reference/deploy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/deploy/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-deploy/json-ld/google-cloud-deploy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-deploy-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-deploy/terms/google-cloud-deploy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-deploy-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-deploy/data-license/google-cloud-deploy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-deploy-data-license.yml
created: '2026-03-13'
description: Google Cloud Deploy is a managed continuous delivery service that automates the deployment of applications to Google Cloud target environments such as GKE, Cloud Run, and Anthos. It provides an opinionated delivery pipeline that promotes releases through a series of target environments with approval gates, rollback capabilities, and deployment verification, enabling safe and repeatable software delivery workflows.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Deploy Finops
  primary_unit: delivery pipeline
  service_category: ''
  slug: google-cloud-deploy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-deploy.png
json_schemas:
- name: AutomationRun
  property_count: 19
  slug: google-cloud-deploy-automation-run
- name: Automation
  property_count: 12
  slug: google-cloud-deploy-automation
- name: Policy
  property_count: 4
  slug: google-cloud-deploy-policy
- name: Google Cloud Deploy Release
  property_count: 13
  slug: google-cloud-deploy-release
- name: Rollout
  property_count: 23
  slug: google-cloud-deploy-rollout
- name: Target
  property_count: 18
  slug: google-cloud-deploy-target
jsonld:
- class_count: 0
  name: Google Cloud Deploy Context
  property_count: 4
  slug: google-cloud-deploy-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Deploy
nav: Providers
network: true
overview: 'Google Cloud Deploy is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Deploy Projects API. Tagged areas include Continuous Delivery, Deployment, DevOps, Kubernetes, and Pipelines.


  The Google Cloud Deploy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Deploy''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, pricing, and 40 more developer resources.'
plans:
- name: Google Cloud Deploy Plans Pricing
  plan_count: 2
  slug: google-cloud-deploy-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Google Cloud Deploy Rate Limits
  slug: google-cloud-deploy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Deploy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-deploy-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Deploy API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-deploy-rules
scopes:
- name: Google Cloud Deploy Scopes
  scope_count: 1
  slug: google-cloud-deploy-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.4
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
    base: 66.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.45
  coverage:
    artifact_dirs: 42
    catalog_earned: 75.8
    catalog_earned_first_party: 16.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 67.0
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 69.4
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
screenshot: https://apis.io/screenshots/google-cloud-deploy/google-cloud-deploy-2026-06-20T182104.png
security:
- kind: authentication
  name: Google Cloud Deploy Authentication
  slug: google-cloud-deploy-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Deploy Domain Security
  slug: google-cloud-deploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Deploy Vulnerability Disclosure
  slug: google-cloud-deploy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-deploy
tags:
- Continuous Delivery
- Deployment
- DevOps
- Kubernetes
- Pipelines
- Release Management
- CI/CD
website: https://www.google.com/
---
