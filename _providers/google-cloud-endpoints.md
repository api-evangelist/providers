---
access_model:
  confidence: medium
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
    cli: na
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Google Cloud Endpoints Agentic Access
  operation_count: 32
  slug: google-cloud-endpoints-agentic-access
  summary_line: 32 operations · 18 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://servicemanagement.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud Endpoints — 3 operation(s) for operations.
  name: Google Cloud Endpoints Operations API
  phrasing_intents:
  - id: servicemanagement.operations.list
    intent: List long-running operations
    question: Which long-running operations have been run on my API services?
  - id: servicemanagement.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished yet?
  - id: serviceusage.operations.delete
    intent: Delete a long-running operation
    question: How do I remove a long-running operation from the list?
  - id: serviceusage.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel an operation that is still running?
  phrasing_ops: 4
  slug: google-cloud-endpoints-operations-api
- baseURL: https://servicecontrol.googleapis.com
  baseurl_source: declared
  description: The Services API from Google Cloud Endpoints — 24 operation(s) for services.
  name: Google Cloud Endpoints Services API
  phrasing_intents:
  - id: servicecontrol.services.report
    intent: Report telemetry operations to Service Infrastructure
    question: How do I send telemetry for operations that have already run?
  - id: servicecontrol.services.check
    intent: Check whether an operation should be allowed
    question: Can I check an operation against the service configuration before it runs?
  - id: servicemanagement.services.get
    intent: Get a managed service
    question: How do I look up a managed service by name?
  - id: servicemanagement.services.delete
    intent: Delete a managed service
    question: How do I delete a managed service?
  - id: servicemanagement.services.create
    intent: Create a managed service
    question: How do I register a new managed service?
  - id: servicemanagement.services.list
    intent: List managed services
    question: Which managed services exist in my project?
  - id: servicemanagement.services.getIamPolicy
    intent: Get the IAM policy for a managed service
    question: What IAM permissions are set on a managed service?
  - id: servicemanagement.services.undelete
    intent: Restore a deleted managed service
    question: Can I bring back a service I deleted by mistake?
  phrasing_ops: 28
  slug: google-cloud-endpoints-services-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Cloud Endpoints Google Cloud Service Management Services API
  slug: postman-google-cloud-endpoints-services-api
- collection_type: open
  name: Google Cloud Endpoints Google Cloud Service Management Services API
  slug: open-google-cloud-endpoints-services-api
- collection_type: open
  name: Google Cloud Endpoints Google Cloud Service Management API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/rules/google-cloud-endpoints-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-endpoints-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/rules/google-cloud-endpoints-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-endpoints-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/json-ld/google-cloud-endpoints-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-endpoints-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/vocabulary/google-cloud-endpoints-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-endpoints-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/data-model/google-cloud-endpoints-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-endpoints-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/errors/google-cloud-endpoints-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-endpoints-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/conformance/google-cloud-endpoints-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-endpoints-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-endpoints/overlays/google-cloud-endpoints-services-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-endpoints-services-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-cloud-endpoints/llms/google-cloud-endpoints-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-endpoints-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-endpoints/well-known/google-cloud-endpoints-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-endpoints-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-endpoints/well-known/google-cloud-endpoints-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-endpoints-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-endpoints/hosts/google-cloud-endpoints-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-endpoints-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-endpoints/packages/google-cloud-endpoints-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-endpoints-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-endpoints/packages/google-cloud-endpoints-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-endpoints-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794450182967519
- group: auth
  href: https://artifacts.apis.io/google-cloud-endpoints/scopes/google-cloud-endpoints-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-endpoints-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-endpoints/authentication/google-cloud-endpoints-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-endpoints-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-endpoints/plans/google-cloud-endpoints-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-endpoints-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-endpoints/rate-limits/google-cloud-endpoints-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-endpoints-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-endpoints/finops/google-cloud-endpoints-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-endpoints-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-endpoints/capabilities/google-cloud-endpoints-capability-edges.yml
  title: Google Cloud Endpoints Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-endpoints-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-endpoints/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-endpoints/agentic-access/google-cloud-endpoints-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-endpoints-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-endpoints/security/google-cloud-endpoints-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-endpoints-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-endpoints/security/google-cloud-endpoints-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-endpoints-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudendpoints
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/endpoints/docs/openapi/get-started-cloud-run
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/endpoints/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/endpoints/docs/grpc/authenticating-users
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/endpoints/pricing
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
- group: design
  href: https://artifacts.apis.io/google-cloud-endpoints/json-ld/json-ld.json
  title: ''
  type: JSONLD
  url: json-ld/json-ld.json
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-endpoints/terms/google-cloud-endpoints-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-endpoints-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-endpoints/eligibility/google-cloud-endpoints-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-endpoints-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-endpoints/data-license/google-cloud-endpoints-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-endpoints-data-license.yml
created: '2026-03-13'
description: Google Cloud Endpoints is an API management system that helps you secure, monitor, analyze, and set quotas on your APIs using the same infrastructure Google uses for its own APIs. Endpoints works with the Extensible Service Proxy (ESP) or ESPv2 to provide API management capabilities including authentication, monitoring, logging, and API key validation for APIs described using OpenAPI specifications. It supports APIs hosted on App Engine, GKE, Compute Engine, or any Docker-supported environment.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Endpoints Finops
  primary_unit: million api calls
  service_category: ''
  slug: google-cloud-endpoints-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-endpoints.png
jsonld:
- class_count: 118
  name: Google Cloud Endpoints Context
  property_count: 303
  slug: google-cloud-endpoints-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Endpoints
nav: Providers
network: true
overview: 'Google Cloud Endpoints publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Operations API and Services API. Tagged areas include API Gateway, API Management, Authentication, Google Cloud, and Monitoring.


  The Google Cloud Endpoints catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Endpoints'' developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 36 more developer resources.'
plans:
- name: Google Cloud Endpoints Plans Pricing
  plan_count: 3
  slug: google-cloud-endpoints-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Google Cloud Endpoints Rate Limits
  slug: google-cloud-endpoints-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Endpoints — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-endpoints-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Endpoints API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-endpoints-rules
scopes:
- name: Google Cloud Endpoints Scopes
  scope_count: 5
  slug: google-cloud-endpoints-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 64.2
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
    base: 61.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.2
    catalog_earned_first_party: 12.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 57.0
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/google-cloud-endpoints/google-cloud-endpoints-2026-06-20T182108.png
security:
- kind: authentication
  name: Google Cloud Endpoints Authentication
  slug: google-cloud-endpoints-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Endpoints Domain Security
  slug: google-cloud-endpoints-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Endpoints Vulnerability Disclosure
  slug: google-cloud-endpoints-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-endpoints
tags:
- API Gateway
- API Management
- Authentication
- Google Cloud
- Monitoring
- Rate Limiting
website: https://www.google.com/
---
