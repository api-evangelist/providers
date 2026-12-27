---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CharlieHR Agentic Access
  operation_count: 13
  slug: charliehr-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://charliehr.com/api/v1
  baseurl_source: declared
  description: Company record, offices, and teams.
  name: CharlieHR Company API
  phrasing_intents:
  - id: getCompany
    intent: Get my company record
    question: What is the name and address of the company I'm authenticated against?
  - id: listOffices
    intent: List offices
    question: Which offices does my company have?
  - id: getOffice
    intent: Get an office
    question: What are the details of one office?
  - id: listTeams
    intent: List teams
    question: Which teams are defined in my company?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  phrasing_ops: 5
  slug: charliehr-company-api
- baseURL: https://charliehr.com/api/v1
  baseurl_source: declared
  description: Leave (time off) requests.
  name: CharlieHR Leave / Absences API
  phrasing_intents:
  - id: listTeamMemberLeaveRequests
    intent: List one team member's leave requests
    question: What leave requests has a particular employee submitted?
  - id: listLeaveRequests
    intent: List all leave requests in the company
    question: Which leave requests have been submitted across the whole company?
  - id: getLeaveRequest
    intent: Get one leave request
    question: How do I look up a single leave request by ID?
  phrasing_ops: 3
  slug: charliehr-leave-absences-api
- baseURL: https://charliehr.com/api/v1
  baseurl_source: declared
  description: Leave allowance balances.
  name: CharlieHR Leave Allowances API
  phrasing_intents:
  - id: getTeamMemberLeaveAllowance
    intent: Get one team member's leave allowance
    question: How many leave days does a specific employee have left?
  - id: listLeaveAllowances
    intent: List leave allowances for all employees
    question: What are the current leave allowances for every team member?
  phrasing_ops: 2
  slug: charliehr-leave-allowances-api
- baseURL: https://charliehr.com/api/v1
  baseurl_source: declared
  description: Company team members and their notes.
  name: CharlieHR Team Members API
  phrasing_intents:
  - id: listTeamMembers
    intent: List team members
    question: Who are the employees in my company?
  - id: getTeamMember
    intent: Get a team member
    question: What are the details of one employee?
  - id: listTeamMemberNotes
    intent: List a team member's notes
    question: What notes have been recorded about an employee?
  phrasing_ops: 3
  slug: charliehr-team-members-api
artifact_total: 18
collections:
- collection_type: open
  name: CharlieHR Company API
  slug: open-charliehr-company-api
- collection_type: open
  name: CharlieHR Company Leave / Absences API
  slug: open-charliehr-leave-absences-api
- collection_type: open
  name: CharlieHR Company Leave Allowances API
  slug: open-charliehr-leave-allowances-api
- collection_type: open
  name: CharlieHR Company Team Members API
  slug: open-charliehr-team-members-api
- collection_type: open
  name: CharlieHR API
  slug: open-charliehr
common:
- group: other
  href: https://artifacts.apis.io/charliehr/capabilities/charliehr-capability-edges.yml
  title: CharlieHR Business Capability Map
  type: CapabilityMap
  url: capabilities/charliehr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/charliehr/agentic-access/charliehr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charliehr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charliehr/security/charliehr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/charliehr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/charliehr/security/charliehr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charliehr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/charliehr/authentication/charliehr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charliehr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/charliehr/scopes/charliehr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/charliehr-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CharlieHR
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charliehr
- group: company
  title: ''
  type: Website
  url: https://www.charliehr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.charliehr.com/api_docs/
- group: commercial
  href: https://artifacts.apis.io/charliehr/plans/charliehr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charliehr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charliehr/rate-limits/charliehr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charliehr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charliehr/finops/charliehr-finops.yml
  title: ''
  type: FinOps
  url: finops/charliehr-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.charliehr.com/blog
- group: other
  href: https://artifacts.apis.io/charliehr/compliance/charliehr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/charliehr-compliance.yml
created: '2026-06-21'
description: CharlieHR is a small-business HR platform that handles people management, time off, onboarding, and employee records. Its REST API exposes a company's team members, leave requests, leave allowances, and company structure (offices and teams) using OAuth 2.0 client credentials over HTTPS.
finops:
- has_sources: true
  method: generated
  name: CharlieHR Finops
  primary_unit: ''
  service_category: Business Applications
  slug: charliehr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charliehr.png
layout: provider
modified: '2026-06-21'
name: CharlieHR
nav: Providers
network: true
overview: 'CharlieHR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company API, Leave / Absences API, Leave Allowances API, and 1 more. Tagged areas include Human Resources, HRIS, People, Leave, and Time Off.


  The CharlieHR catalog on APIs.io includes 1 Spectral governance ruleset.


  CharlieHR''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: CharlieHR Plans Pricing
  plan_count: 4
  slug: charliehr-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: CharlieHR Rate Limits
  slug: charliehr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: CharlieHR API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: charliehr-rules
scopes:
- name: CharlieHR Scopes
  scope_count: 0
  slug: charliehr-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 18.8
      score: 21.7
      weight: 0.15
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/charliehr/charliehr-2026-07-25T205104.png
security:
- kind: authentication
  name: CharlieHR Authentication
  slug: charliehr-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CharlieHR Domain Security
  slug: charliehr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: CharlieHR Trust Center
  slug: charliehr-trust-center
  summary_line: ISO 27001, GDPR
slug: charliehr
tags:
- Human Resources
- HRIS
- People
- Leave
- Time Off
website: https://www.charliehr.com/
---
