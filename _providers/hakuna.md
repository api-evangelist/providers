---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Hakuna Agentic Access
  operation_count: 33
  slug: hakuna-agentic-access
  summary_line: 33 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Absence records and absence categories
  name: Hakuna Absences API
  slug: hakuna-absences-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Account-wide settings
  name: Hakuna Company API
  slug: hakuna-company-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Admin-only management of projects, clients and tasks
  name: Hakuna Management API
  slug: hakuna-management-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Organization-wide presence and absence status
  name: Hakuna Organization API
  slug: hakuna-organization-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Aggregate metrics for the authenticated user
  name: Hakuna Overview API
  slug: hakuna-overview-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Active and archived projects
  name: Hakuna Projects API
  slug: hakuna-projects-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Categorization tasks
  name: Hakuna Tasks API
  slug: hakuna-tasks-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Recorded blocks of worked time
  name: Hakuna Time Entries API
  slug: hakuna-time-entries-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: The single running timer for the authenticated user
  name: Hakuna Timer API
  slug: hakuna-timer-api
- baseURL: https://app.hakuna.ch/api/v1
  baseurl_source: declared
  description: Users of the account
  name: Hakuna Users API
  slug: hakuna-users-api
artifact_total: 27
collections:
- collection_type: open
  name: hakuna Time Tracking Absences API
  slug: open-hakuna-absences-api
- collection_type: open
  name: hakuna Time Tracking Absences Company API
  slug: open-hakuna-company-api
- collection_type: open
  name: hakuna Time Tracking Absences Management API
  slug: open-hakuna-management-api
- collection_type: open
  name: hakuna Time Tracking Absences Organization API
  slug: open-hakuna-organization-api
- collection_type: open
  name: hakuna Time Tracking Absences Overview API
  slug: open-hakuna-overview-api
- collection_type: open
  name: hakuna Time Tracking Absences Projects API
  slug: open-hakuna-projects-api
- collection_type: open
  name: hakuna Time Tracking Absences Tasks API
  slug: open-hakuna-tasks-api
- collection_type: open
  name: hakuna Time Tracking Absences Time Entries API
  slug: open-hakuna-time-entries-api
- collection_type: open
  name: hakuna Time Tracking Absences Timer API
  slug: open-hakuna-timer-api
- collection_type: open
  name: hakuna Time Tracking Absences Users API
  slug: open-hakuna-users-api
common:
- group: agent
  href: https://artifacts.apis.io/hakuna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hakuna/overlays/hakuna-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hakuna-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hakuna/llms/hakuna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hakuna-llms.txt
- group: design
  href: https://artifacts.apis.io/hakuna/conformance/hakuna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hakuna-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hakuna/mcp/hakuna-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hakuna-mcp.yml
- group: design
  href: https://artifacts.apis.io/hakuna/data-model/hakuna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hakuna-data-model.yml
- group: design
  href: https://artifacts.apis.io/hakuna/lifecycle/hakuna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hakuna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hakuna/errors/hakuna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hakuna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hakuna/conventions/hakuna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hakuna-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hakuna/rate-limits/hakuna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hakuna-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/hakuna/agentic-access/hakuna-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hakuna-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hakuna/security/hakuna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hakuna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hakuna/authentication/hakuna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hakuna-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.hakuna.ch/api_docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.hakuna.ch/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.hakuna.ch/api_docs
- group: start
  title: ''
  type: SignUp
  url: https://app.hakuna.ch/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.hakuna.ch/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hakuna.ch/preise
- group: operate
  title: ''
  type: Support
  url: https://www.hakuna.ch/kontakt
- group: company
  title: ''
  type: Blog
  url: https://www.hakuna.ch/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hakuna.ch/rechtliches/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hakuna.ch/rechtliches/datenschutz
- group: company
  title: ''
  type: Website
  url: https://www.hakuna.ch
- group: commercial
  href: https://artifacts.apis.io/hakuna/terms/hakuna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hakuna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hakuna/privacy/hakuna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hakuna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hakuna/eligibility/hakuna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hakuna-eligibility.yml
created: '2026-07-17'
description: 'hakuna AG is a Swiss digital time-tracking and personnel-management platform for SMEs. The browser- and mobile-based product centralizes workforce administration: time recording with a running timer, absence and vacation management, expense processing, project and client tracking, task categorization, shift planning, personnel records, and compliance monitoring against Swiss labor-law requirements. hakuna is "100% Swiss" — all data is stored in Switzerland under Swiss data-protection law (DSG) — and requires no additional hardware terminals or badges. It exposes a token-authenticated REST API (X-Auth-Token) over JSON at app.hakuna.ch/api/v1 covering the timer, time entries, absences, projects, tasks, clients, users, company settings, and an organization-wide presence status endpoint, with admin-only management endpoints and a documented 100 requests/minute rate limit.'
image: https://www.hakuna.ch/favicon.ico
layout: provider
modified: '2026-07-19'
name: Hakuna
nav: Providers
network: true
overview: 'Hakuna publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Absences API, Company API, Management API, and 7 more. Tagged areas include Company, Time Tracking, Human Resources, Workforce Management, and Absence Management.


  The Hakuna catalog on APIs.io includes 1 Spectral governance ruleset.


  Hakuna''s developer surface includes authentication, documentation, API reference, signup flow, pricing, support, engineering blog, and 20 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 1
  name: Hakuna Rate Limits
  slug: hakuna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Hakuna API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 2
  slug: hakuna-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.02
      facet: regulatory
      mean: 18.8
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 18.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hakuna/hakuna-2026-07-25T220533.png
security:
- kind: authentication
  name: Hakuna Authentication
  slug: hakuna-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hakuna Domain Security
  slug: hakuna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage hakuna projects and clients
  slug: hakuna-manage-projects
  url: https://artifacts.apis.io/hakuna/skills/hakuna-manage-projects.md
- name: Track time with hakuna
  slug: hakuna-track-time
  url: https://artifacts.apis.io/hakuna/skills/hakuna-track-time.md
slug: hakuna
tags:
- Company
- Time Tracking
- Human Resources
- Workforce Management
- Absence Management
- Project Tracking
- Software-as-a-Service
- Switzerland
- Small Business
website: https://www.hakuna.ch
---
