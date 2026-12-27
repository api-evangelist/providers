---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: 15Five Agentic Access
  operation_count: 66
  slug: 15five-agentic-access
  summary_line: 66 operations · 24 acting
api_count: 1
apis:
- description: RESTful API for reading and modifying 15Five account data, including users, groups, objectives (OKRs), check-ins, review cycles, and performance data. Supports bulk list fetches with pagination and us
  name: 15Five Public API
  slug: 15five-public-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage 1-on-1s.
  name: 15Five 1 On 1 API
  slug: 15five-1-on-1-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Retrieve check-in answers.
  name: 15Five Answer API
  slug: 15five-answer-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Import users in bulk.
  name: 15Five Bulk User Operations API
  slug: 15five-bulk-user-operations-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage check-ins.
  name: 15Five Check In API
  slug: 15five-check-in-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: The Company Management API from 15Five, for company management.
  name: 15Five Company Management API
  slug: 15five-company-management-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: The Company Vacation API from 15Five, for company vacation.
  name: 15Five Company Vacation API
  slug: 15five-company-vacation-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage company departments.
  name: 15Five Department API
  slug: 15five-department-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Check feature statuses.
  name: 15Five Feature API
  slug: 15five-feature-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage company groups.
  name: 15Five Group API
  slug: 15five-group-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage company group types.
  name: 15Five Group Type API
  slug: 15five-group-type-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage high fives.
  name: 15Five High Five API
  slug: 15five-high-five-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Welcome to the 15Five API. Our API allows you to access the functionality of 15Five platform and integrate it into your own applications. The documentation is designed to help developers quickly and e
  name: 15Five Introduction API
  slug: 15five-introduction-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage key results.
  name: 15Five Key Result API
  slug: 15five-key-result-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage objectives.
  name: 15Five Objective API
  slug: 15five-objective-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: The Objective History API from 15Five, for objective history.
  name: 15Five Objective History API
  slug: 15five-objective-history-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage people attributes.
  name: 15Five People Attribute API
  slug: 15five-people-attribute-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage people attribute values.
  name: 15Five People Attribute Value API
  slug: 15five-people-attribute-value-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage priorities.
  name: 15Five Priority API
  slug: 15five-priority-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Retrieve pulse data.
  name: 15Five Pulse API
  slug: 15five-pulse-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage check-in questions.
  name: 15Five Question API
  slug: 15five-question-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Retrieve review cycle data. Reviews data access is limited to API key creators who have cycle administrator access
  name: 15Five Review Cycle API
  slug: 15five-review-cycle-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Retrieve security audit events.
  name: 15Five Security Audit API
  slug: 15five-security-audit-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: Manage company users.
  name: 15Five User API
  slug: 15five-user-api
- baseURL: https://my.15five.com/
  baseurl_source: declared
  description: The User Vacation API from 15Five, for user vacation.
  name: 15Five User Vacation API
  slug: 15five-user-vacation-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/15five/agentic-access/15five-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/15five-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/15five/rules/15five-rules.yml
  title: ''
  type: Spectral
  url: rules/15five-rules.yml
- group: design
  href: https://artifacts.apis.io/15five/json-ld/15five-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/15five-context.jsonld
- group: design
  href: https://artifacts.apis.io/15five/vocabulary/15five-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/15five-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.15five.com/
- group: design
  href: https://artifacts.apis.io/15five/errors/15five-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/15five-problem-types.yml
- group: design
  href: https://artifacts.apis.io/15five/conformance/15five-conformance.yml
  title: ''
  type: Conformance
  url: conformance/15five-conformance.yml
- group: agent
  href: https://artifacts.apis.io/15five/mcp/15five-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/15five-mcp.yml
- group: agent
  href: https://artifacts.apis.io/15five/well-known/15five-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/15five-well-known.yml
- group: other
  href: https://artifacts.apis.io/15five/hosts/15five-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/15five-hosts.yml
- group: build
  href: https://artifacts.apis.io/15five/integrations/15five-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/15five-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/15five/vendors/15five-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/15five-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.15five.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.15five.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.15five.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.15five.com/press/
- group: auth
  href: https://artifacts.apis.io/15five/authentication/15five-authentication.yml
  title: ''
  type: Authentication
  url: authentication/15five-authentication.yml
- group: auth
  href: https://artifacts.apis.io/15five/security/15five-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/15five-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/15five/security/15five-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/15five-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.15five.com/
- group: docs
  title: ''
  type: Documentation
  url: https://my.15five.com/api/public/
- group: operate
  title: ''
  type: HelpCenter
  url: https://success.15five.com/hc/en-us/articles/360002699631-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/15five
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/15five
- group: other
  title: ''
  type: X
  url: https://x.com/15Five
- group: company
  title: ''
  type: Blog
  url: https://www.15five.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.15five.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.15five.com/
- group: commercial
  href: https://artifacts.apis.io/15five/plans/15five-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/15five-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/15five/rate-limits/15five-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/15five-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/15five/finops/15five-finops.yml
  title: ''
  type: FinOps
  url: finops/15five-finops.yml
- group: design
  href: https://artifacts.apis.io/15five/json-ld/15five-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/15five-context.jsonld
- group: docs
  title: ''
  type: APIReference
  url: https://my.15five.com/api/public/
created: '2026-06-12'
description: 15Five is a continuous performance management platform that enables organizations to manage employee check-ins, OKRs, 1-on-1 meetings, pulse surveys, and manager effectiveness data. The platform provides a REST API that allows IT admins and developers to read and modify 15Five account data via custom-built integrations. Authentication is handled via API keys using HTTP Basic Auth, and requests are rate-limited to 5 per second per IP address. The API supports reading user and organizational data, objectives, review cycles, and group management, and is available to customers on applicable subscription plans.
finops:
- has_sources: false
  method: generated
  name: 15Five Finops
  primary_unit: ''
  service_category: ''
  slug: 15five-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/15five.png
jsonld:
- class_count: 18
  name: 15Five Context
  property_count: 7
  slug: 15five-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.15five.com over HTTP.
  name: 15Five MCP Server
  slug: 15five
modified: '2026-06-12'
name: 15Five
nav: Providers
network: true
overview: '15Five publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including 1 On 1 API, Answer API, Bulk User Operations API, and 22 more. Tagged areas include Performance Management, Employee Engagement, OKRs, Check-in, and Human Resources.


  The 15Five catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  15Five''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, and 28 more developer resources.'
plans:
- name: 15Five Plans Pricing
  plan_count: 3
  slug: 15five-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: 15Five Rate Limits
  slug: 15five-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: 15Five API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 13
  slug: 15five-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 18.8
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.3
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 34.9
    discoverability: 70.0
    operational_transparency: 33.3
  previous_composite: 19.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/15five/15five-2026-06-20T162310.png
security:
- kind: authentication
  name: 15Five Authentication
  slug: 15five-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 15Five Domain Security
  slug: 15five-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: 15Five Trust Center
  slug: 15five-trust-center
  summary_line: SOC 2, GDPR
slug: 15five
tags:
- Performance Management
- Employee Engagement
- OKRs
- Check-in
- Human Resources
- 1-on-1 Meetings
- Pulse Surveys
website: https://www.15five.com/
---
