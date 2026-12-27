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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://findyourcareer.io/api/v1
  baseurl_source: declared
  description: REST API over HTTPS that searches live job postings collected from employer career pages and applicant tracking systems. It returns structured jobs (title, company, location, salary, remote scope, eli
  name: Find Your Career Job Search API
  slug: job-search-api
- description: 'Remote MCP server (streamable HTTP) that lets AI assistants such as Claude and ChatGPT search current job openings by role, country, remote work and visa sponsorship and read full job details through '
  name: Find Your Career MCP Server
  slug: mcp
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/findyourcareer-io/vendors/findyourcareer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/findyourcareer-io-vendors.yml
- group: operate
  href: https://artifacts.apis.io/findyourcareer-io/rate-limits/findyourcareer-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/findyourcareer-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/findyourcareer-io/plans/findyourcareer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findyourcareer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/rules/findyourcareer-io-rules.yml
  title: ''
  type: Spectral
  url: rules/findyourcareer-io-rules.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/json-ld/findyourcareer-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findyourcareer-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/vocabulary/findyourcareer-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findyourcareer-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/findyourcareer-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/data-model/findyourcareer-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findyourcareer-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/conventions/findyourcareer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/findyourcareer-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/findyourcareer-io/sandbox/findyourcareer-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/findyourcareer-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/findyourcareer-io/authentication/findyourcareer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findyourcareer-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/findyourcareer-io/scopes/findyourcareer-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/findyourcareer-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/lifecycle/findyourcareer-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/findyourcareer-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/errors/findyourcareer-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/findyourcareer-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/findyourcareer-io/conformance/findyourcareer-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findyourcareer-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findyourcareer-io/well-known/findyourcareer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findyourcareer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/findyourcareer-io/hosts/findyourcareer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/findyourcareer-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/findyourcareer-io/integrations/findyourcareer-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/findyourcareer-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/findyourcareer-io/security/findyourcareer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findyourcareer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findyourcareer.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://findyourcareer.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://findyourcareer.io/job-search-api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://findyourcareer.io/job-search-api/docs
- group: company
  title: ''
  type: Blog
  url: https://findyourcareer.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://findyourcareer.io/job-search-api#pricing
- group: start
  title: ''
  type: Login
  url: https://findyourcareer.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://findyourcareer.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findyourcareer.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findyourcareer.io/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@findyourcareer.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://findyourcareer.io/legal/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://findyourcareer.io/mcp
  - status: 200
    url: https://findyourcareer.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Find Your Career (findyourcareer.io) is a job board and jobs data company operated by VNDCK Consulting BV in Belgium. It collects live job postings directly from company career pages, the applicant tracking systems behind them (Workday, Greenhouse, Lever, Ashby, Personio and others) and public employment services such as EURES, deduplicates them and returns each job as a structured record with salary, remote eligibility, visa sponsorship, skills and a ghost-job score. Developers reach the data through the Job Search API, a credit-metered REST/JSON API authenticated with an API key, and AI assistants reach it through a remote MCP server protected by OAuth.
image: https://findyourcareer.io/share/home
json_schemas:
- name: GetChangesResponse
  property_count: 3
  slug: findyourcareer-io-get-changes-response
- name: GetFiltersResponse
  property_count: 2
  slug: findyourcareer-io-get-filters-response
- name: GetJobsIdResponse
  property_count: 3
  slug: findyourcareer-io-get-jobs-id-response
- name: GetJobsResponse
  property_count: 6
  slug: findyourcareer-io-get-jobs-response
- name: GetUsageResponse
  property_count: 2
  slug: findyourcareer-io-get-usage-response
jsonld:
- class_count: 7
  name: Findyourcareer Io Context
  property_count: 12
  slug: findyourcareer-io-context
layout: provider
mcp_servers:
- description: Search current job openings by role, country, remote and visa sponsorship; read full job details.
  name: Find Your Career MCP Server
  slug: io-findyourcareer-jobs
modified: '2026-12-25'
name: Find Your Career
nav: Providers
network: true
overview: 'Find Your Career is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Job Search API, and 1 more. Tagged areas include Company, Job, Job Search, Recruiting, and Labor Market Data.


  The Find Your Career catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Find Your Career''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Find Your Career Plans Pricing
  plan_count: 5
  slug: findyourcareer-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 13
  name: Find Your Career Rate Limits
  slug: findyourcareer-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Find Your Career API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: findyourcareer-io-rules
scopes:
- name: Find Your Career Scopes
  scope_count: 2
  slug: findyourcareer-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 43.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 52.9
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Find Your Career Authentication
  slug: findyourcareer-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Find Your Career Domain Security
  slug: findyourcareer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: search-jobs
  slug: findyourcareer-io-search-jobs
  url: https://artifacts.apis.io/findyourcareer-io/skills/findyourcareer-io-search-jobs.md
- name: sync-jobs
  slug: findyourcareer-io-sync-jobs
  url: https://artifacts.apis.io/findyourcareer-io/skills/findyourcareer-io-sync-jobs.md
slug: findyourcareer-io
tags:
- Company
- Job
- Job Search
- Recruiting
- Labor Market Data
- MCP
website: https://findyourcareer.io/
---
