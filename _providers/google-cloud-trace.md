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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Google Cloud Trace Agentic Access
  operation_count: 2
  slug: google-cloud-trace-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://cloudtrace.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Trace — 4 operation(s) for projects.
  name: Google Cloud Trace Projects API
  slug: google-cloud-trace-projects-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Cloud Trace Projects API
  slug: postman-google-cloud-trace-projects-api
- collection_type: open
  name: Google Cloud Trace Projects API
  slug: open-google-cloud-trace-projects-api
- collection_type: open
  name: Google Cloud Trace API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/rules/google-cloud-trace-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-trace-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/rules/google-cloud-trace-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-trace-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/json-ld/google-cloud-trace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-trace-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/vocabulary/google-cloud-trace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-trace-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-trace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/data-model/google-cloud-trace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-trace-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-trace/changelog/google-cloud-trace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-trace-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/conventions/google-cloud-trace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-trace-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/lifecycle/google-cloud-trace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-trace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/errors/google-cloud-trace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-trace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/conformance/google-cloud-trace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-trace-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-trace/grpc/google-cloud-trace-tracing.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-trace-tracing.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-trace/grpc/google-cloud-trace-trace.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-trace-trace.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-trace/llms/google-cloud-trace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-trace-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-trace/well-known/google-cloud-trace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-trace-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-trace/well-known/google-cloud-trace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-trace-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-trace/hosts/google-cloud-trace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-trace-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-trace/packages/google-cloud-trace-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-trace-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-trace/packages/google-cloud-trace-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-trace-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1964969195:1794451872130507
- group: auth
  href: https://artifacts.apis.io/google-cloud-trace/scopes/google-cloud-trace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-trace-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-trace/authentication/google-cloud-trace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-trace-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-trace/plans/google-cloud-trace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-trace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-trace/rate-limits/google-cloud-trace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-trace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-trace/finops/google-cloud-trace-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-trace-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-trace/capabilities/google-cloud-trace-capability-edges.yml
  title: Google Cloud Trace Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-trace-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-trace/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-trace/agentic-access/google-cloud-trace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-trace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-trace/security/google-cloud-trace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-trace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-trace/security/google-cloud-trace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-trace-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/trace
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/trace/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/trace/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/trace/pricing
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
  url: https://cloud.google.com/trace/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-trace/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/trace-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-trace/terms/google-cloud-trace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-trace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-trace/eligibility/google-cloud-trace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-trace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-trace/ai-preferences/google-cloud-trace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-trace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-trace/data-license/google-cloud-trace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-trace-data-license.yml
created: '2026-03-13'
description: Google Cloud Trace is a distributed tracing system that collects latency data from applications and displays it in near real-time. It helps developers understand how requests propagate through their application, identify performance bottlenecks, and analyze latency across microservices and distributed architectures running on Google Cloud.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Trace Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-trace-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-trace.png
jsonld:
- class_count: 17
  name: Google Cloud Trace Context
  property_count: 53
  slug: google-cloud-trace-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Trace
nav: Providers
network: true
overview: 'Google Cloud Trace is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Distributed Tracing, Google Cloud, Latency, Observability, and Performance.


  The Google Cloud Trace catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Trace''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 43 more developer resources.'
plans:
- name: Google Cloud Trace Plans Pricing
  plan_count: 3
  slug: google-cloud-trace-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Google Cloud Trace Rate Limits
  slug: google-cloud-trace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Trace — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-trace-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Cloud Trace API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-trace-rules
scopes:
- name: Google Cloud Trace Scopes
  scope_count: 2
  slug: google-cloud-trace-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 62.9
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
    base: 59.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.91
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 65.7
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 62.9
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
screenshot: https://apis.io/screenshots/google-cloud-trace/google-cloud-trace-2026-06-20T182143.png
security:
- kind: authentication
  name: Google Cloud Trace Authentication
  slug: google-cloud-trace-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Trace Domain Security
  slug: google-cloud-trace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Trace Vulnerability Disclosure
  slug: google-cloud-trace-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: write-trace-spans
  slug: google-cloud-trace-write-spans
  url: https://artifacts.apis.io/google-cloud-trace/skills/google-cloud-trace-write-spans.md
slug: google-cloud-trace
tags:
- Distributed Tracing
- Google Cloud
- Latency
- Observability
- Performance
- Spans
- Tracing
website: https://www.google.com/
---
