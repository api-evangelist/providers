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
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Google Cloud API Gateway Agentic Access
  operation_count: 30
  slug: google-cloud-api-gateway-agentic-access
  summary_line: 30 operations · 17 acting
api_count: 1
apis:
- baseURL: https://apigateway.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud API Gateway — 5 operation(s) for projects.
  name: Google Cloud API Gateway Projects API
  phrasing_intents:
  - id: apigateway.projects.locations.list
    intent: List API Gateway locations
    question: Which regions and zones support API Gateway?
  - id: apigateway.projects.locations.get
    intent: Get an API Gateway location
    question: What details are available for one API Gateway location?
  - id: apigateway.projects.locations.gateways.get
    intent: Get an API Gateway
    question: How do I see the configuration of a single API Gateway?
  - id: apigateway.projects.locations.gateways.delete
    intent: Delete an API Gateway
    question: How do I remove an API Gateway I no longer need?
  - id: apigateway.projects.locations.gateways.patch
    intent: Update an API Gateway
    question: How do I change the API config on an existing gateway?
  - id: apigateway.projects.locations.gateways.testIamPermissions
    intent: Check IAM permissions on a gateway
    question: Does my service account have permission to manage a specific gateway?
  - id: apigateway.projects.locations.gateways.create
    intent: Create an API Gateway
    question: How do I create a new gateway to expose an API?
  - id: apigateway.projects.locations.gateways.list
    intent: List API Gateways in a location
    question: Which gateways exist in a given region?
  phrasing_ops: 30
  slug: google-cloud-api-gateway-projects-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Cloud API Gateway Projects API
  slug: postman-google-cloud-api-gateway-projects-api
- collection_type: open
  name: Google Cloud API Gateway Projects API
  slug: open-google-cloud-api-gateway-projects-api
- collection_type: open
  name: Google Cloud API Gateway API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/rules/google-cloud-api-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-api-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/rules/google-cloud-api-gateway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-api-gateway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/json-ld/google-cloud-api-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-api-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/vocabulary/google-cloud-api-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-api-gateway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/data-model/google-cloud-api-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-api-gateway-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-api-gateway/cli/google-cloud-api-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-api-gateway-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-api-gateway/changelog/google-cloud-api-gateway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-api-gateway-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/conventions/google-cloud-api-gateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-api-gateway-conventions.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-api-gateway/authentication/google-cloud-api-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-api-gateway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-api-gateway/scopes/google-cloud-api-gateway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-api-gateway-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/api-gateway/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/lifecycle/google-cloud-api-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-api-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/conformance/google-cloud-api-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-api-gateway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-api-gateway/llms/google-cloud-api-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-api-gateway-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-api-gateway/well-known/google-cloud-api-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-api-gateway-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-api-gateway/well-known/google-cloud-api-gateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-api-gateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-api-gateway/hosts/google-cloud-api-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-api-gateway-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-api-gateway/packages/google-cloud-api-gateway-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-api-gateway-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794444134565818
- group: commercial
  href: https://artifacts.apis.io/google-cloud-api-gateway/plans/google-cloud-api-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-api-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-api-gateway/rate-limits/google-cloud-api-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-api-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-api-gateway/finops/google-cloud-api-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-api-gateway-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-api-gateway/capabilities/google-cloud-api-gateway-capability-edges.yml
  title: Google Cloud API Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-api-gateway-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://cloud.google.com/trust-center
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-api-gateway/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-api-gateway/agentic-access/google-cloud-api-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-api-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-api-gateway/security/google-cloud-api-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-api-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-api-gateway/security/google-cloud-api-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-api-gateway-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/api-gateway
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/api-gateway/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/api-gateway/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/api-gateway/docs/authentication-method
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/api-gateway/pricing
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
  url: https://cloud.google.com/api-gateway/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-api-gateway/json-ld/json-ld.json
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
  url: https://docs.cloud.google.com/feeds/apigateway-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-api-gateway/terms/google-cloud-api-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-api-gateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-api-gateway/eligibility/google-cloud-api-gateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-api-gateway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-api-gateway/data-license/google-cloud-api-gateway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-api-gateway-data-license.yml
created: '2026-03-13'
description: Google Cloud API Gateway enables you to provide secure access to your backend services through a well-defined REST API that is consistent across all of your services. It is a fully managed, pay-per-use gateway designed for serverless workloads, supporting Cloud Functions, Cloud Run, and App Engine backends. API Gateway includes security features like authentication and API key validation, as well as monitoring, logging, and tracing capabilities.
finops:
- has_sources: true
  method: derived
  name: Google Cloud API Gateway Finops
  primary_unit: gibibyte
  service_category: ''
  slug: google-cloud-api-gateway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-api-gateway.png
jsonld:
- class_count: 7
  name: Google Cloud Api Gateway Context
  property_count: 20
  slug: google-cloud-api-gateway-context
layout: provider
modified: '2026-05-19'
name: Google Cloud API Gateway
nav: Providers
network: true
overview: 'Google Cloud API Gateway is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include API Gateway, API Management, Authentication, Google Cloud, and Security.


  The Google Cloud API Gateway catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud API Gateway''s developer surface includes CLI, changelog, authentication, sandbox, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud API Gateway Plans Pricing
  plan_count: 11
  slug: google-cloud-api-gateway-plans-pricing
- name: Google Cloud API Gateway Price Estimates
  plan_count: 0
  slug: google-cloud-api-gateway-price-estimates
random_paper: 15
rate_limits:
- limit_count: 4
  name: Google Cloud API Gateway Rate Limits
  slug: google-cloud-api-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud API Gateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-api-gateway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Google Cloud API Gateway API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-api-gateway-rules
scopes:
- name: Google Cloud API Gateway Scopes
  scope_count: 1
  slug: google-cloud-api-gateway-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 75.6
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
    base: 71.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.57
  coverage:
    artifact_dirs: 44
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 73.3
    discoverability: 83.9
    operational_transparency: 78.6
  previous_composite: 75.6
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-api-gateway/google-cloud-api-gateway-2026-06-20T182038.png
security:
- kind: authentication
  name: Google Cloud API Gateway Authentication
  slug: google-cloud-api-gateway-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Google Cloud API Gateway Domain Security
  slug: google-cloud-api-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud API Gateway Vulnerability Disclosure
  slug: google-cloud-api-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-api-gateway
tags:
- API Gateway
- API Management
- Authentication
- Google Cloud
- Security
- Serverless
website: https://www.google.com/
---
