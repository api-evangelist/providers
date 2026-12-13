---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Toggl Track Agentic Access
  operation_count: 10
  slug: toggl-agentic-access
  summary_line: 10 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Current REST API for managing time entries, workspaces, projects, clients, tags, tasks, users, and organizations in Toggl Track. Authentication uses HTTP Basic Auth with the API token as username and '
  name: Toggl Track API v9
  slug: track-api-v9
- description: Reporting API for generating detailed, summary, and weekly reports across time entries, with support for filtering, grouping, and export formats (JSON, CSV, PDF).
  name: Toggl Track Reports API v3
  slug: reports-api-v3
- description: Webhooks API for subscribing to events such as time entry creation, updates, deletions, and project changes within a workspace.
  name: Toggl Track Webhooks API
  slug: webhooks-api
- baseURL: https://api.track.toggl.com/api/v9
  baseurl_source: declared
  description: The Me API from Toggl Track — 1 operation(s) for me.
  name: Toggl Track Me API
  phrasing_intents:
  - id: getMe
    intent: Get my own user profile
    question: Which user am I authenticated as in Toggl Track?
  phrasing_ops: 1
  slug: toggl-me-api
- baseURL: https://api.track.toggl.com/api/v9
  baseurl_source: declared
  description: The Reports API from Toggl Track — 3 operation(s) for reports.
  name: Toggl Track Reports API
  phrasing_intents:
  - id: weeklyReport
    intent: Get a weekly report
    question: How do I pull a weekly timesheet report for a workspace?
  - id: summaryReport
    intent: Get a summary report
    question: Can I get a summary of time entries across a workspace?
  - id: detailedReport
    intent: Get a detailed report
    question: How do I get a detailed breakdown of time entries?
  phrasing_ops: 3
  slug: toggl-reports-api
- baseURL: https://api.track.toggl.com/api/v9
  baseurl_source: declared
  description: The Time Entries API from Toggl Track — 5 operation(s) for time entries.
  name: Toggl Track Time Entries API
  phrasing_intents:
  - id: listMyTimeEntries
    intent: List my time entries
    question: How do I see all the time entries I've tracked?
  - id: getCurrentTimeEntry
    intent: Get my current time entry
    question: What time entry is running right now?
  - id: createTimeEntry
    intent: Start a time entry
    question: How do I start tracking time on a task?
  - id: updateTimeEntry
    intent: Update a time entry
    question: How do I edit an existing time entry?
  - id: deleteTimeEntry
    intent: Delete a time entry
    question: How do I delete a time entry I tracked by mistake?
  - id: stopTimeEntry
    intent: Stop a running time entry
    question: How do I stop a time entry that is still running?
  phrasing_ops: 6
  slug: toggl-time-entries-api
artifact_total: 14
collections:
- collection_type: open
  name: Toggl Track Me API
  slug: open-toggl-me-api
- collection_type: open
  name: Toggl Track Me Reports API
  slug: open-toggl-reports-api
- collection_type: open
  name: Toggl Track Me Time Entries API
  slug: open-toggl-time-entries-api
- collection_type: open
  name: Toggl Track API
  slug: open-toggl
common:
- group: agent
  href: https://artifacts.apis.io/toggl/agentic-access/toggl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toggl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toggl/security/toggl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toggl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toggl/authentication/toggl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toggl-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toggl
- group: company
  title: ''
  type: Website
  url: https://toggl.com/track/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://engineering.toggl.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://engineering.toggl.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://toggl.com/track/pricing/
- group: start
  title: ''
  type: Signup
  url: https://toggl.com/track/signup/
- group: start
  title: ''
  type: Login
  url: https://track.toggl.com/login
- group: company
  title: ''
  type: Blog
  url: https://toggl.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.toggl.com/en/
- group: operate
  title: ''
  type: Community
  url: https://community.toggl.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toggl
- group: operate
  title: ''
  type: StatusPage
  url: https://status.toggl.com/
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/toggl/skills
created: '2026-05-11'
description: Toggl Track is a time-tracking and productivity platform for freelancers, teams, and agencies that captures billable hours, project time, and team capacity across web, desktop, mobile, and browser extension clients. The product offers automated tracking, calendar integration, custom reporting, 100+ integrations (Jira, Salesforce, Asana, GitHub), and supports billing, payroll, and project profitability use cases. The Toggl Track API v9 is a REST interface for time entries, workspaces, projects, clients, users, and reports using HTTP Basic Authentication with an API token.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toggl.png
layout: provider
modified: '2026-05-11'
name: Toggl Track
nav: Providers
network: true
overview: 'Toggl Track publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Me API, Reports API, Time Entries API, and 3 more. Tagged areas include Time Tracking, Productivity, Project Management, Billing, and Reporting.


  The Toggl Track catalog on APIs.io includes 1 Spectral governance ruleset.


  Toggl Track''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Toggl Track API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: toggl-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 50.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toggl/toggl-2026-06-20T195434.png
security:
- kind: authentication
  name: Toggl Track Authentication
  slug: toggl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Toggl Track Domain Security
  slug: toggl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toggl
tags:
- Time Tracking
- Productivity
- Project Management
- Billing
- Reporting
- Workforce Management
website: https://toggl.com/track/
---
