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
    markdown_negotiation: na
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
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Google Cloud Monitoring Agentic Access
  operation_count: 56
  slug: google-cloud-monitoring-agentic-access
  summary_line: 56 operations · 27 acting
api_count: 1
apis:
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Monitoring — 7 operation(s) for projects.
  name: Google Cloud Monitoring Projects API
  phrasing_intents:
  - id: monitoring.projects.groups.delete
    intent: Delete a group
    question: How do I delete a group?
  - id: monitoring.projects.groups.get
    intent: Get a group
    question: How do I look up one group by its ID?
  - id: monitoring.projects.groups.update
    intent: Update a group's filter
    question: Can I change which resources a group includes?
  - id: monitoring.projects.groups.list
    intent: List groups
    question: Which groups exist in my project?
  - id: monitoring.projects.groups.create
    intent: Create a group
    question: How do I create a group of monitored resources?
  - id: monitoring.projects.groups.members.list
    intent: List a group's members
    question: Which monitored resources belong to a group?
  - id: monitoring.projects.timeSeries.createService
    intent: Write service time series data
    question: Can a Google Cloud service write its own time series data?
  - id: monitoring.projects.timeSeries.list
    intent: List time series matching a filter
    question: How do I fetch time series for a metric over a time range?
  phrasing_ops: 43
  slug: google-cloud-monitoring-projects-api
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The Cloud Monitoring Folders API from Google Cloud Monitoring — 1 operation(s) for cloud monitoring folders.
  name: Google Cloud Monitoring Cloud Monitoring Folders API
  phrasing_intents:
  - id: monitoring.folders.timeSeries.list
    intent: List time series for a folder
    question: How do I list the time series for a folder that match a filter?
  phrasing_ops: 1
  slug: google-cloud-monitoring-folders-api
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The Cloud Monitoring Organizations API from Google Cloud Monitoring — 1 operation(s) for cloud monitoring organizations.
  name: Google Cloud Monitoring Cloud Monitoring Organizations API
  phrasing_intents:
  - id: monitoring.organizations.timeSeries.list
    intent: List time series matching a filter
    question: How do I get the CPU usage time series for an organization?
  phrasing_ops: 1
  slug: google-cloud-monitoring-organizations-api
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The Cloud Monitoring Services API from Google Cloud Monitoring — 4 operation(s) for cloud monitoring services.
  name: Google Cloud Monitoring Cloud Monitoring Services API
  phrasing_intents:
  - id: monitoring.services.create
    intent: Create a service
    question: How do I register a new service for monitoring?
  - id: monitoring.services.list
    intent: List services in a metrics scope
    question: Which services are defined in my Cloud Monitoring metrics scope?
  - id: monitoring.services.get
    intent: Get a service
    question: What telemetry and labels does a specific service have?
  - id: monitoring.services.delete
    intent: Soft delete a service
    question: How do I stop monitoring a service without deleting it?
  - id: monitoring.services.patch
    intent: Update a service
    question: How do I change the display name of an existing service?
  - id: monitoring.services.serviceLevelObjectives.patch
    intent: Update a service-level objective
    question: How do I raise the goal of an existing SLO?
  - id: monitoring.services.serviceLevelObjectives.delete
    intent: Delete a service-level objective
    question: How do I remove an SLO from a service?
  - id: monitoring.services.serviceLevelObjectives.get
    intent: Get a service-level objective
    question: What goal and rolling period does a specific SLO have?
  phrasing_ops: 10
  slug: google-cloud-monitoring-services-api
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The UptimeCheckIps API from Google Cloud Monitoring — 1 operation(s) for uptimecheckips.
  name: Google Cloud Monitoring Uptime Check Ips API
  phrasing_intents:
  - id: monitoring.uptimeCheckIps.list
    intent: List uptime check IP addresses
    question: Which IP addresses do uptime checks run from?
  phrasing_ops: 1
  slug: google-cloud-monitoring-uptimecheckips-api
artifact_total: 27
collections:
- collection_type: postman
  name: Google Cloud Monitoring Projects API
  slug: postman-google-cloud-monitoring-projects-api
- collection_type: open
  name: Google Cloud Monitoring Projects API
  slug: open-google-cloud-monitoring-projects-api
- collection_type: open
  name: Google Cloud Monitoring API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/rules/google-cloud-monitoring-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-monitoring-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/rules/google-cloud-monitoring-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-monitoring-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/json-ld/google-cloud-monitoring-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-monitoring-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/vocabulary/google-cloud-monitoring-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-monitoring-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/data-model/google-cloud-monitoring-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-monitoring-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/conventions/google-cloud-monitoring-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-monitoring-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/lifecycle/google-cloud-monitoring-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-monitoring-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/errors/google-cloud-monitoring-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-monitoring-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/conformance/google-cloud-monitoring-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-monitoring-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-monitoring/llms/google-cloud-monitoring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-monitoring-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-monitoring/well-known/google-cloud-monitoring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-monitoring-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-monitoring/hosts/google-cloud-monitoring-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-monitoring-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-monitoring/packages/google-cloud-monitoring-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-monitoring-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-monitoring/packages/google-cloud-monitoring-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-monitoring-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1105075889:1794450213899094
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/cpp/docs/reference/netapp/2.34.0
- group: auth
  href: https://artifacts.apis.io/google-cloud-monitoring/scopes/google-cloud-monitoring-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-monitoring-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-monitoring/authentication/google-cloud-monitoring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-monitoring-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-monitoring/plans/google-cloud-monitoring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-monitoring-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-monitoring/rate-limits/google-cloud-monitoring-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-monitoring-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-monitoring/finops/google-cloud-monitoring-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-monitoring-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-monitoring/capabilities/google-cloud-monitoring-capability-edges.yml
  title: Google Cloud Monitoring Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-monitoring-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/monitoring
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-monitoring/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-monitoring/agentic-access/google-cloud-monitoring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-monitoring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-monitoring/security/google-cloud-monitoring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-monitoring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-monitoring/security/google-cloud-monitoring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-monitoring-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/monitoring
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/monitoring/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/monitoring/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/monitoring/pricing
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
  url: https://cloud.google.com/monitoring/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-monitoring/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-monitoring/terms/google-cloud-monitoring-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-monitoring-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-monitoring/eligibility/google-cloud-monitoring-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-monitoring-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-monitoring/data-license/google-cloud-monitoring-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-monitoring-data-license.yml
created: '2026-03-13'
description: Google Cloud Monitoring provides comprehensive monitoring and observability for cloud infrastructure and applications. It collects metrics, events, and metadata from Google Cloud services, hosted uptime probes, and application instrumentation, enabling dashboards, alerting, uptime monitoring, and service level objective tracking.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Monitoring Finops
  primary_unit: million samples
  service_category: ''
  slug: google-cloud-monitoring-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-monitoring.png
json_schemas:
- name: Empty
  property_count: 0
  slug: google-cloud-monitoring-empty
- name: ListServiceLevelObjectivesResponse
  property_count: 2
  slug: google-cloud-monitoring-list-service-level-objectives-response
- name: ListServicesResponse
  property_count: 2
  slug: google-cloud-monitoring-list-services-response
- name: ListTimeSeriesResponse
  property_count: 5
  slug: google-cloud-monitoring-list-time-series-response
- name: ListUptimeCheckIpsResponse
  property_count: 2
  slug: google-cloud-monitoring-list-uptime-check-ips-response
- name: ServiceLevelObjective
  property_count: 7
  slug: google-cloud-monitoring-service-level-objective
- name: Service
  property_count: 15
  slug: google-cloud-monitoring-service
jsonld:
- class_count: 120
  name: Google Cloud Monitoring Context
  property_count: 271
  slug: google-cloud-monitoring-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Monitoring
nav: Providers
network: true
overview: 'Google Cloud Monitoring publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Projects API, Cloud Monitoring Folders API, Cloud Monitoring Organizations API, and 2 more. Tagged areas include Alerting, Dashboards, Google Cloud, Metrics, and Monitoring.


  The Google Cloud Monitoring catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Monitoring''s developer surface includes sandbox, changelog, engineering blog, API reference, authentication, developer portal, getting-started guide, and 38 more developer resources.'
plans:
- name: Google Cloud Monitoring Plans Pricing
  plan_count: 16
  slug: google-cloud-monitoring-plans-pricing
- name: Google Cloud Monitoring Price Estimates
  plan_count: 0
  slug: google-cloud-monitoring-price-estimates
random_paper: 36
rate_limits:
- limit_count: 7
  name: Google Cloud Monitoring Rate Limits
  slug: google-cloud-monitoring-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Monitoring — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-monitoring-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Google Cloud Monitoring API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 5
  slug: google-cloud-monitoring-rules
scopes:
- name: Google Cloud Monitoring Scopes
  scope_count: 4
  slug: google-cloud-monitoring-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.3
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
    base: 66.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.35
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 59.3
    discoverability: 73.2
    operational_transparency: 71.4
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/google-cloud-monitoring/google-cloud-monitoring-2026-06-20T182121.png
security:
- kind: authentication
  name: Google Cloud Monitoring Authentication
  slug: google-cloud-monitoring-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Monitoring Domain Security
  slug: google-cloud-monitoring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Monitoring Vulnerability Disclosure
  slug: google-cloud-monitoring-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-monitoring
tags:
- Alerting
- Dashboards
- Google Cloud
- Metrics
- Monitoring
- Observability
- SLO
- Uptime
website: https://cloud.google.com/monitoring
---
