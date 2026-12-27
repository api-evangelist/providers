---
access_model:
  confidence: medium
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
  - security
  - '{''url'': ''https://www.reflektive.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.peoplefluent.com:443/products/reflektive/ — a different registrable domain (reflektive.com -> peoplefluent.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Reflektive Agentic Access
  operation_count: 4
  slug: reflektive-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.reflektive.com
  baseurl_source: declared
  description: V1 endpoint for real-time peer feedback between a single sender and recipient.
  name: Reflektive Real-time Feedback (v1) API
  slug: reflektive-real-time-feedback-v1-api
- baseURL: https://api.reflektive.com
  baseurl_source: declared
  description: V2 endpoint for real-time feedback with support for Team Recognition (multiple recipients).
  name: Reflektive Real-time Feedback (v2) API
  slug: reflektive-real-time-feedback-v2-api
- baseURL: https://api.reflektive.com
  baseurl_source: declared
  description: Report generation endpoints that kick off asynchronous jobs and return a task UUID for status polling.
  name: Reflektive Reports API
  slug: reflektive-reports-api
- baseURL: https://api.reflektive.com
  baseurl_source: declared
  description: Asynchronous task objects used to track the status of report generation jobs.
  name: Reflektive Tasks API
  slug: reflektive-tasks-api
artifact_total: 27
collections:
- collection_type: open
  name: Reflektive Real-time Feedback (v1) Real-time Feedback (v1) Real-time Feedback (v1) API
  slug: open-reflektive-real-time-feedback-v1-api
- collection_type: open
  name: Reflektive Real-time Feedback (v1) Real-time Feedback (v1) Real-time Feedback (v2) API
  slug: open-reflektive-real-time-feedback-v2-api
- collection_type: open
  name: Reflektive Real-time Feedback (v1) Real-time Feedback (v1) Reports API
  slug: open-reflektive-reports-api
- collection_type: open
  name: Reflektive Real-time Feedback (v1) Real-time Feedback (v1) Tasks API
  slug: open-reflektive-tasks-api
common:
- group: design
  href: https://artifacts.apis.io/reflektive/rules/reflektive-rules.yml
  title: ''
  type: Spectral
  url: rules/reflektive-rules.yml
- group: design
  href: https://artifacts.apis.io/reflektive/rules/reflektive-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reflektive-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/reflektive/json-ld/reflektive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reflektive-context.jsonld
- group: design
  href: https://artifacts.apis.io/reflektive/data-model/reflektive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reflektive-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ltgplc.com/trust-center/
- group: design
  href: https://artifacts.apis.io/reflektive/errors/reflektive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reflektive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reflektive/conformance/reflektive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reflektive-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reflektive/well-known/reflektive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reflektive-well-known.yml
- group: other
  href: https://artifacts.apis.io/reflektive/hosts/reflektive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reflektive-hosts.yml
- group: build
  href: https://artifacts.apis.io/reflektive/integrations/reflektive-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/reflektive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reflektive/vendors/reflektive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reflektive-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peoplefluent.com:443/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.reflektive.com
- group: auth
  title: ''
  type: Security
  url: https://www.reflektive.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reflektive.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.reflektive.com/company/press/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/reflektive/overview
- group: other
  href: https://artifacts.apis.io/reflektive/capabilities/reflektive-capability-edges.yml
  title: Reflektive Business Capability Map
  type: X-CapabilityMap
  url: capabilities/reflektive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reflektive/agentic-access/reflektive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reflektive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reflektive/security/reflektive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reflektive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reflektive/security/reflektive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflektive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reflektive/authentication/reflektive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reflektive-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.reflektive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.reflektive.com/hc/en-us/articles/19691532062483-Technical-API-Documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/reflektive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reflektive
- group: company
  title: ''
  type: Blog
  url: https://www.peoplefluent.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.capterra.com/p/158192/Reflektive/
- group: operate
  title: ''
  type: StatusPage
  url: https://support.reflektive.com/
- group: other
  title: ''
  type: X
  url: https://x.com/reflektive
- group: commercial
  href: https://artifacts.apis.io/reflektive/plans/reflektive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reflektive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reflektive/rate-limits/reflektive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reflektive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reflektive/finops/reflektive-finops.yml
  title: ''
  type: FinOps
  url: finops/reflektive-finops.yml
- group: other
  href: https://artifacts.apis.io/reflektive/compliance/reflektive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reflektive-compliance.yml
coverage:
  checked: '2026-12-24'
  detail: Documentation exists on support.reflektive.com but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://api.reflektive.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Reflektive is a cloud-based performance management platform that enables organizations to scale constructive, ongoing conversations across their workforce. The platform provides a REST API for managing performance reviews, real-time feedback, goal tracking, and engagement survey data, allowing engineering teams to integrate Reflektive data into their own systems and workflows. The API supports GET, POST, PATCH, and DELETE operations against company data using token-based authentication, with versioned endpoints covering real-time feedback, tasks, reports, goals, and review cycles. Hosted API reference documentation is available via SwaggerHub and a dedicated developer portal, enabling developers to explore and test endpoints interactively. Reflektive is now part of PeopleFluent, a learning and talent management suite operating under the Learning Technologies Group.
examples:
- key_count: 1
  name: Report Generation Response
  slug: report-generation-response
- key_count: 1
  name: Task Completed
  slug: task-completed
- key_count: 1
  name: Task Pending
  slug: task-pending
- key_count: 2
  name: V1 Real Time Feedback List
  slug: v1-real-time-feedback-list
- key_count: 2
  name: V2 Real Time Feedback List
  slug: v2-real-time-feedback-list
finops:
- has_sources: false
  method: generated
  name: Reflektive Finops
  primary_unit: ''
  service_category: ''
  slug: reflektive-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reflektive.png
json_schemas:
- name: Employee
  property_count: 4
  slug: employee
- name: Real-time Feedback (v1)
  property_count: 5
  slug: feedback-v1
- name: Real-time Feedback (v2)
  property_count: 5
  slug: feedback-v2
- name: Task
  property_count: 3
  slug: task
jsonld:
- class_count: 6
  name: Reflektive Context
  property_count: 19
  slug: reflektive-context
layout: provider
modified: '2026-06-13'
name: Reflektive
nav: Providers
network: true
overview: 'Reflektive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Real-time Feedback (v1) API, Real-time Feedback (v2) API, Reports API, and 1 more. Tagged areas include Performance Management, Human Resources, Employee Feedback, Goal Tracking, and Engagement Surveys.


  The Reflektive catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reflektive''s developer surface includes support, authentication, documentation, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Reflektive Plans Pricing
  plan_count: 1
  slug: reflektive-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Reflektive Rate Limits
  slug: reflektive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reflektive — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: reflektive-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Reflektive API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: reflektive-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.51
      facet: regulatory
      mean: 18.8
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.51
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 73.1
    developer_ergonomics: 29.1
    discoverability: 67.9
    operational_transparency: 35.7
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reflektive/reflektive-2026-06-20T192747.png
security:
- kind: authentication
  name: Reflektive Authentication
  slug: reflektive-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reflektive Domain Security
  slug: reflektive-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Reflektive Trust Center
  slug: reflektive-trust-center
  summary_line: SOC 2, ISO 27001
slug: reflektive
tags:
- Performance Management
- Human Resources
- Employee Feedback
- Goal Tracking
- Engagement Surveys
- Reviews
- People Analytics
- REST API
website: https://www.reflektive.com/
---
