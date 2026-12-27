---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Performyard Agentic Access
  operation_count: 27
  slug: performyard-agentic-access
  summary_line: 27 operations · 9 acting
api_count: 1
apis:
- description: PerformYard provides a developer API documented on their website, covering integrations, performance reviews, goal management, and employee engagement features.
  name: PerformYard API
  slug: performyard-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Auth API from Performyard, for auth.
  name: Performyard Auth API
  slug: performyard-auth-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Companies API from Performyard, for companies.
  name: Performyard Companies API
  slug: performyard-companies-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Compensation API from Performyard, for compensation.
  name: Performyard Compensation API
  slug: performyard-compensation-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Employees API from Performyard, for employees.
  name: Performyard Employees API
  slug: performyard-employees-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Goals API from Performyard, for goals.
  name: Performyard Goals API
  slug: performyard-goals-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Health API from Performyard, for health.
  name: Performyard Health API
  slug: performyard-health-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Reporting API from Performyard, for reporting.
  name: Performyard Reporting API
  slug: performyard-reporting-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Review Cycles API from Performyard, for review cycles.
  name: Performyard Review Cycles API
  slug: performyard-review-cycles-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Review Templates API from Performyard, for review templates.
  name: Performyard Review Templates API
  slug: performyard-review-templates-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Reviews API from Performyard, for reviews.
  name: Performyard Reviews API
  slug: performyard-reviews-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Roles API from Performyard, for roles.
  name: Performyard Roles API
  slug: performyard-roles-api
- baseURL: https://api.talent.performyard.com/
  baseurl_source: declared
  description: The Swagger API from Performyard, for swagger.
  name: Performyard Swagger API
  slug: performyard-swagger-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/performyard/agentic-access/performyard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/performyard-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/performyard/plans/performyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/performyard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/performyard/rules/performyard-rules.yml
  title: ''
  type: Spectral
  url: rules/performyard-rules.yml
- group: design
  href: https://artifacts.apis.io/performyard/vocabulary/performyard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/performyard-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/performyard/authentication/performyard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/performyard-authentication.yml
- group: design
  href: https://artifacts.apis.io/performyard/errors/performyard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/performyard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/performyard/conformance/performyard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/performyard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/performyard/llms/performyard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/performyard-llms.txt
- group: agent
  href: https://artifacts.apis.io/performyard/well-known/performyard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/performyard-well-known.yml
- group: other
  href: https://artifacts.apis.io/performyard/hosts/performyard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/performyard-hosts.yml
- group: other
  href: https://artifacts.apis.io/performyard/vendors/performyard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/performyard-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.performyard.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.performyard.com/
- group: auth
  title: ''
  type: Security
  url: https://www.performyard.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.performyard.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.performyard.com/pricing
- group: start
  title: ''
  type: Login
  url: http://talent.performyard.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.performyard.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.performyard.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.performyard.com/
- group: auth
  href: https://artifacts.apis.io/performyard/security/performyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/performyard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.performyard.com
coverage:
  checked: '2026-12-18'
  detail: The public website provides extensive documentation but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://www.performyard.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Performyard provides an AI‑powered performance management platform for HR leaders, enabling continuous feedback, goal tracking, competency management, and employee engagement across SaaS and service‑based companies. The solution supports project‑based reviews, OKR tracking, 360‑degree feedback, and integrates with tools like Slack and Microsoft Teams to help organizations build high‑performance cultures.
layout: provider
modified: '2026-12-18'
name: Performyard
nav: Providers
network: true
overview: 'Performyard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auth API, Companies API, Compensation API, and 10 more. Tagged areas include Human Resources, Performance Management, Artificial Intelligence, Software-as-a-Service, and Employee Engagement.


  The Performyard catalog on APIs.io includes 1 Spectral governance ruleset.


  Performyard''s developer surface includes authentication, support, pricing, API reference, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Performyard Plans Pricing
  plan_count: 2
  slug: performyard-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Performyard API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: performyard-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 18.8
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.8
    catalog_earned_first_party: 8.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Performyard Authentication
  slug: performyard-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Performyard Domain Security
  slug: performyard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: performyard
tags:
- Human Resources
- Performance Management
- Artificial Intelligence
- Software-as-a-Service
- Employee Engagement
- Company
website: https://www.performyard.com
---
