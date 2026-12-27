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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Google Cloud Functions Agentic Access
  operation_count: 21
  slug: google-cloud-functions-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 1
apis:
- baseURL: https://cloudfunctions.googleapis.com
  baseurl_source: declared
  description: The Cloud Functions Projects API from Google Cloud Functions — 18 operation(s) for cloud functions projects.
  name: Google Cloud Functions Cloud Functions Projects API
  phrasing_intents:
  - id: cloudfunctions.projects.locations.list
    intent: List Cloud Functions locations
    question: Which regions and zones can I deploy Cloud Functions in?
  - id: cloudfunctions.projects.locations.runtimes.list
    intent: List runtimes supported in a location
    question: Which runtime versions does Cloud Functions support in a region?
  - id: cloudfunctions.projects.locations.functions.getIamPolicy
    intent: Get a function's IAM policy
    question: Who has access to a Cloud Function and what can they do?
  - id: cloudfunctions.projects.locations.functions.list
    intent: List Cloud Functions in a location
    question: Which Cloud Functions exist in my project?
  - id: cloudfunctions.projects.locations.functions.create
    intent: Create a Cloud Function
    question: How do I deploy a new Cloud Function?
  - id: cloudfunctions.projects.locations.functions.redirectFunctionUpgradeTraffic
    intent: Send traffic to a function's 2nd Gen copy
    question: How do I shift traffic from a 1st Gen function to its 2nd Gen copy?
  - id: cloudfunctions.projects.locations.functions.setIamPolicy
    intent: Set a function's IAM policy
    question: How do I grant a service account permission to invoke a function?
  - id: cloudfunctions.projects.locations.functions.commitFunctionUpgrade
    intent: Finalize a function upgrade to 2nd Gen
    question: How do I permanently commit a function upgrade to 2nd Gen?
  phrasing_ops: 21
  slug: google-cloud-functions-projects-api
artifact_total: 28
collections:
- collection_type: postman
  name: Google Cloud Functions API
  slug: postman-google-cloud-functions-functions-api
- collection_type: postman
  name: Google Cloud Functions Locations API
  slug: postman-google-cloud-functions-locations-api
- collection_type: postman
  name: Google Cloud Functions Operations API
  slug: postman-google-cloud-functions-operations-api
- collection_type: postman
  name: Google Cloud Functions Runtimes API
  slug: postman-google-cloud-functions-runtimes-api
- collection_type: open
  name: Google Cloud Functions API
  slug: open-google-cloud-functions-functions-api
- collection_type: open
  name: Google Cloud Functions Locations API
  slug: open-google-cloud-functions-locations-api
- collection_type: open
  name: Google Cloud Functions Operations API
  slug: open-google-cloud-functions-operations-api
- collection_type: open
  name: Google Cloud Functions Runtimes API
  slug: open-google-cloud-functions-runtimes-api
- collection_type: open
  name: Google Cloud Functions API
  slug: open-google-cloud-functions
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/rules/google-cloud-functions-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-functions-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/rules/google-cloud-functions-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-functions-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/vocabulary/google-cloud-functions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-functions-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-functions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/data-model/google-cloud-functions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-functions-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-functions/cli/google-cloud-functions-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-functions-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-functions/changelog/google-cloud-functions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-functions-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/conventions/google-cloud-functions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-functions-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/lifecycle/google-cloud-functions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-functions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/errors/google-cloud-functions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-functions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/conformance/google-cloud-functions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-functions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-functions/llms/google-cloud-functions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-functions-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-functions/well-known/google-cloud-functions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-functions-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-functions/well-known/google-cloud-functions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-functions-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-functions/hosts/google-cloud-functions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-functions-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-functions/packages/google-cloud-functions-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-functions-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-functions/packages/google-cloud-functions-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-functions-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S436446409:1794455796197019
- group: other
  href: https://artifacts.apis.io/google-cloud-functions/capabilities/google-cloud-functions-capability-edges.yml
  title: Google Cloud Functions Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-functions-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-functions/plans/google-cloud-functions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-functions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-functions/rate-limits/google-cloud-functions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-functions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-functions/finops/google-cloud-functions-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-functions-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-functions/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-functions/agentic-access/google-cloud-functions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-functions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-functions/security/google-cloud-functions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-functions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-functions/security/google-cloud-functions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-functions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-functions/authentication/google-cloud-functions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-functions-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-functions/scopes/google-cloud-functions-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-functions-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/functions
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/functions/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/functions/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/functions/docs/securing
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/functions/pricing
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
  url: https://cloud.google.com/functions/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-functions/json-ld/google-cloud-functions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-functions-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-functions/terms/google-cloud-functions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-functions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-functions/eligibility/google-cloud-functions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-functions-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-functions/data-license/google-cloud-functions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-functions-data-license.yml
created: '2026-03-13'
description: Google Cloud Functions is a lightweight, event-driven, serverless compute platform that allows you to create small, single-purpose functions that respond to cloud events without the need to manage a server or runtime environment.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Functions Finops
  primary_unit: vcpu-second
  service_category: ''
  slug: google-cloud-functions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-functions.png
json_schemas:
- name: Google Cloud Function
  property_count: 10
  slug: google-cloud-functions-function
- name: GenerateUploadUrlRequest
  property_count: 2
  slug: google-cloud-functions-generate-upload-url-request
- name: GenerateUploadUrlResponse
  property_count: 2
  slug: google-cloud-functions-generate-upload-url-response
- name: Operation
  property_count: 5
  slug: google-cloud-functions-operation
- name: Policy
  property_count: 4
  slug: google-cloud-functions-policy
- name: SetupFunctionUpgradeConfigRequest
  property_count: 3
  slug: google-cloud-functions-setup-function-upgrade-config-request
jsonld:
- class_count: 8
  name: Google Cloud Functions Context
  property_count: 3
  slug: google-cloud-functions-context
layout: provider
modified: '2026-09-16'
name: Google Cloud Functions
nav: Providers
network: true
overview: 'Google Cloud Functions is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Functions Projects API. Tagged areas include Event-Driven, Functions, Google Cloud, and Serverless.


  The Google Cloud Functions catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Functions'' developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 39 more developer resources.'
plans:
- name: Google Cloud Functions Plans Pricing
  plan_count: 16
  slug: google-cloud-functions-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Google Cloud Functions Rate Limits
  slug: google-cloud-functions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Functions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-functions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Functions API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: google-cloud-functions-rules
scopes:
- name: Google Cloud Functions Scopes
  scope_count: 1
  slug: google-cloud-functions-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.7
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
    base: 69.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.68
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 72.7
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
screenshot: https://apis.io/screenshots/google-cloud-functions/google-cloud-functions-2026-06-20T182113.png
security:
- kind: authentication
  name: Google Cloud Functions Authentication
  slug: google-cloud-functions-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Functions Domain Security
  slug: google-cloud-functions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Functions Vulnerability Disclosure
  slug: google-cloud-functions-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: deploy-function
  slug: google-cloud-functions-deploy-function
  url: https://artifacts.apis.io/google-cloud-functions/skills/google-cloud-functions-deploy-function.md
slug: google-cloud-functions
tags:
- Event-Driven
- Functions
- Google Cloud
- Serverless
website: https://www.google.com/
---
