---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: Sona8 Agentic Access
  operation_count: 113
  slug: sona8-agentic-access
  summary_line: 113 operations · 73 acting
api_count: 1
apis:
- description: Hosted remote MCP server for Sona8. Each tool answers what the REST operation with the same x-mcp-tool name answers, running as the signed-in person. Accepts OAuth only, through the Supabase authoriza
  name: Sona8 MCP Server
  slug: sona8-mcp-server
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Analysis Runs API from Sona8, for analysis runs.
  name: Sona8 Analysis Runs API
  slug: sona8-analysis-runs-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Employees API from Sona8, for employees.
  name: Sona8 Employees API
  slug: sona8-employees-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Interviews API from Sona8, for interviews.
  name: Sona8 Interviews API
  slug: sona8-interviews-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Me API from Sona8, for me.
  name: Sona8 Me API
  slug: sona8-me-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Observations API from Sona8, for observations.
  name: Sona8 Observations API
  slug: sona8-observations-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Opt Outs API from Sona8, for opt outs.
  name: Sona8 Opt Outs API
  slug: sona8-opt-outs-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Organizations API from Sona8, for organizations.
  name: Sona8 Organizations API
  slug: sona8-organizations-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Participants API from Sona8, for participants.
  name: Sona8 Participants API
  slug: sona8-participants-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Projects API from Sona8, for projects.
  name: Sona8 Projects API
  slug: sona8-projects-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Rehearsal Chats API from Sona8, for rehearsal chats.
  name: Sona8 Rehearsal Chats API
  slug: sona8-rehearsal-chats-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Reports API from Sona8, for reports.
  name: Sona8 Reports API
  slug: sona8-reports-api
- baseURL: https://api.sona8.com/v1
  baseurl_source: declared
  description: The Setup Chats API from Sona8, for setup chats.
  name: Sona8 Setup Chats API
  slug: sona8-setup-chats-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/sona8/agentic-access/sona8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sona8-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sona8/rate-limits/sona8-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sona8-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sona8/rules/sona8-rules.yml
  title: ''
  type: Spectral
  url: rules/sona8-rules.yml
- group: agent
  href: https://artifacts.apis.io/sona8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/sona8/changelog/sona8-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sona8-changelog.yml
- group: design
  href: https://artifacts.apis.io/sona8/conventions/sona8-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sona8-conventions.yml
- group: design
  href: https://artifacts.apis.io/sona8/conventions/sona8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sona8-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sona8/security/sona8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sona8-trust-center.yml
- group: design
  href: https://artifacts.apis.io/sona8/lifecycle/sona8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sona8-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sona8/errors/sona8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sona8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sona8/conformance/sona8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sona8-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sona8/llms/sona8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sona8-llms.txt
- group: build
  href: https://artifacts.apis.io/sona8/mcp/sona8-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sona8-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sona8/well-known/sona8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sona8-well-known.yml
- group: other
  href: https://artifacts.apis.io/sona8/hosts/sona8-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sona8-hosts.yml
- group: other
  href: https://artifacts.apis.io/sona8/vendors/sona8-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sona8-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sona8/authentication/sona8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sona8-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sona8/security/sona8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sona8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sona8.com
- group: docs
  title: ''
  type: Documentation
  url: https://sona8.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://api.sona8.com/
- group: start
  title: ''
  type: Login
  url: https://platform.sona8.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sona8.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sona8.com/legal/msa
- group: operate
  title: ''
  type: ChangeLog
  url: https://sona8.com/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://sona8.com/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sona8.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sona8
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sona8.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://sona8.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.sona8.com/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://sona8.com/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://sona8.com/legal/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://sona8.com/legal/msa
- group: other
  title: ''
  type: AITransparency
  url: https://sona8.com/llms.txt
created: '2026-12-23'
description: 'Sona8 (YC F26) runs AI voice interviews with whole organisations: each person talks to an AI interviewer for 10 to 20 minutes, in their own language, by phone, browser or typed chat, and Sona8 turns what people say into themes, process maps, priorities and reports for strategy, transformation, operations, HR, consulting teams and works councils. Its platform publishes a REST API at api.sona8.com/v1 with an OpenAPI 3.1 contract and a hosted, OAuth-protected MCP server at platform.sona8.com/api/mcp whose tools mirror the REST operations one to one.'
image: https://sona8.com/og.png
layout: provider
mcp_servers:
- description: ''
  name: Sona8 MCP Server
  slug: mcp
modified: '2026-12-23'
name: Sona8
nav: Providers
network: true
overview: 'Sona8 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Analysis Runs API, Employees API, Interviews API, and 10 more. Tagged areas include Company, AI Voice Interviews, Employee Listening, Organisational Research, and Process Mining.


  The Sona8 catalog on APIs.io includes 1 Spectral governance ruleset.


  Sona8''s developer surface includes changelog, authentication, documentation, API reference, and 31 more developer resources.'
plans:
- name: Sona8 Plans Pricing
  plan_count: 0
  slug: sona8-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Sona8 Rate Limits
  slug: sona8-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Sona8 API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: sona8-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sona8 Authentication
  slug: sona8-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sona8 Domain Security
  slug: sona8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sona8 Trust Center
  slug: sona8-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: sona8-analyse-interview-results
  slug: sona8-analyse-interview-results
  url: https://artifacts.apis.io/sona8/skills/sona8-analyse-interview-results.md
- name: sona8-erase-a-person
  slug: sona8-erase-a-person
  url: https://artifacts.apis.io/sona8/skills/sona8-erase-a-person.md
- name: sona8-set-up-and-launch-an-interview
  slug: sona8-set-up-and-launch-an-interview
  url: https://artifacts.apis.io/sona8/skills/sona8-set-up-and-launch-an-interview.md
slug: sona8
tags:
- Company
- AI Voice Interviews
- Employee Listening
- Organisational Research
- Process Mining
- Change Management
- HR Technology
- MCP
- Y Combinator
website: https://sona8.com
---
