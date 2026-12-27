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
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Google Cloud Build Agentic Access
  operation_count: 11
  slug: google-cloud-build-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://cloudbuild.googleapis.com
  baseurl_source: declared
  description: The Cloud Build Projects API from Google Cloud Build — 17 operation(s) for cloud build projects.
  name: Google Cloud Build Cloud Build Projects API
  phrasing_intents:
  - id: cloudbuild.projects.locations.list
    intent: List Cloud Build locations
    question: Which regions can I run Cloud Build in?
  - id: cloudbuild.projects.locations.get
    intent: Get a Cloud Build location
    question: What details are available for one Cloud Build location?
  - id: cloudbuild.projects.locations.operations.get
    intent: Get a long-running operation
    question: How do I check the status of a long-running Cloud Build operation?
  - id: cloudbuild.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a long-running Cloud Build operation?
  - id: cloudbuild.projects.locations.connections.create
    intent: Create a source connection
    question: How do I connect Cloud Build to a GitHub or GitLab repository?
  - id: cloudbuild.projects.locations.connections.list
    intent: List connections in a region
    question: Which source connections are set up in a region?
  - id: cloudbuild.projects.locations.connections.fetchLinkableRepositories
    intent: List repositories a connection can link
    question: Which repositories can I add to an existing connection?
  - id: cloudbuild.projects.locations.connections.getIamPolicy
    intent: Get a connection's IAM policy
    question: What IAM permissions are set on a source connection?
  phrasing_ops: 22
  slug: google-cloud-build-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Build Builds API
  slug: postman-google-cloud-build-builds-api
- collection_type: postman
  name: Google Cloud Build Builds Triggers API
  slug: postman-google-cloud-build-triggers-api
- collection_type: postman
  name: Google Cloud Build Builds WorkerPools API
  slug: postman-google-cloud-build-workerpools-api
- collection_type: open
  name: Google Cloud Build API
  slug: open-cloud-build-api
- collection_type: open
  name: Google Cloud Build Builds API
  slug: open-google-cloud-build-builds-api
- collection_type: open
  name: Google Cloud Build Builds Triggers API
  slug: open-google-cloud-build-triggers-api
- collection_type: open
  name: Google Cloud Build Builds WorkerPools API
  slug: open-google-cloud-build-workerpools-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-build/rules/google-cloud-build-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-build-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/rules/google-cloud-build-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-build-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/vocabulary/google-cloud-build-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-build-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/data-model/google-cloud-build-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-build-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-build/changelog/google-cloud-build-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-build-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/lifecycle/google-cloud-build-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-build-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/errors/google-cloud-build-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-build-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-build/conformance/google-cloud-build-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-build-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-build/llms/google-cloud-build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-build-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-build/well-known/google-cloud-build-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-build-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-build/well-known/google-cloud-build-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-build-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-build/hosts/google-cloud-build-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-build-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-build/integrations/google-cloud-build-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-build-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-build/packages/google-cloud-build-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-build-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-build/packages/google-cloud-build-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-build-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794446612397407
- group: commercial
  href: https://artifacts.apis.io/google-cloud-build/plans/google-cloud-build-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-build-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-build/rate-limits/google-cloud-build-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-build-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-build/finops/google-cloud-build-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-build-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-build/capabilities/google-cloud-build-capability-edges.yml
  title: Google Cloud Build Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-build-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-build/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-build/agentic-access/google-cloud-build-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-build-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-build/security/google-cloud-build-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-build-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-build/security/google-cloud-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-build-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-build/authentication/google-cloud-build-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-build-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-build/scopes/google-cloud-build-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-build-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/build
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/build/docs/quickstart-build
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/build/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/build/docs/api/reference/rest#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/build/pricing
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
  url: https://console.cloud.google.com/cloud-build
- group: build
  title: ''
  type: CLI
  url: https://cloud.google.com/sdk/gcloud/reference/builds
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/build/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-build/json-ld/google-cloud-build-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-build-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-build/terms/google-cloud-build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-build-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-build/eligibility/google-cloud-build-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-build-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-build/ai-preferences/google-cloud-build-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-build-ai-preferences.yml
created: '2026-03-13'
description: Google Cloud Build is a fully managed continuous integration and continuous delivery (CI/CD) platform that lets you build, test, and deploy software quickly across all languages and frameworks. It executes builds on Google Cloud infrastructure, supports building from source code repositories, creating container images, and deploying to various Google Cloud targets including GKE, Cloud Run, and App Engine.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Build Finops
  primary_unit: minute
  service_category: ''
  slug: google-cloud-build-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-build.png
json_schemas:
- name: Google Cloud Build Build
  property_count: 13
  slug: google-cloud-build-build
- name: Connection
  property_count: 13
  slug: google-cloud-build-connection
- name: HttpBody
  property_count: 3
  slug: google-cloud-build-http-body
- name: Location
  property_count: 5
  slug: google-cloud-build-location
- name: Operation
  property_count: 5
  slug: google-cloud-build-operation
- name: Policy
  property_count: 4
  slug: google-cloud-build-policy
- name: Repository
  property_count: 7
  slug: google-cloud-build-repository
jsonld:
- class_count: 0
  name: Google Cloud Build Context
  property_count: 4
  slug: google-cloud-build-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Build
nav: Providers
network: true
overview: 'Google Cloud Build is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Build Projects API. Tagged areas include Build Automation, CI/CD, Container Build, Continuous Delivery, and Continuous Integration.


  The Google Cloud Build catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Build''s developer surface includes changelog, authentication, developer portal, getting-started guide, documentation, pricing, developer console, and 38 more developer resources.'
plans:
- name: Google Cloud Build Plans Pricing
  plan_count: 12
  slug: google-cloud-build-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 8
  name: Google Cloud Build Rate Limits
  slug: google-cloud-build-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Build — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-build-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Build API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-build-rules
scopes:
- name: Google Cloud Build Scopes
  scope_count: 1
  slug: google-cloud-build-scopes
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
    base: 68.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.88
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 67.0
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 71.9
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
screenshot: https://apis.io/screenshots/google-cloud-build/google-cloud-build-2026-06-20T182048.png
security:
- kind: authentication
  name: Google Cloud Build Authentication
  slug: google-cloud-build-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Build Domain Security
  slug: google-cloud-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Build Vulnerability Disclosure
  slug: google-cloud-build-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-build
tags:
- Build Automation
- CI/CD
- Container Build
- Continuous Delivery
- Continuous Integration
- Developer Tools
- DevOps
website: https://www.google.com/
---
