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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Hive Agentic Access
  operation_count: 72
  slug: hive-agentic-access
  summary_line: 72 operations · 40 acting
api_count: 1
apis:
- description: REST API for the Hive work management platform, providing CRUD access to workspaces, projects, actions (tasks), users, comments, labels, and attachments. Authentication uses workspace-scoped API token
  name: Hive Public API
  slug: public-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Actions API from Hive — 9 operation(s) for actions.
  name: Hive Actions API
  slug: hive-actions-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Agile Sprints API from Hive — 1 operation(s) for agile sprints.
  name: Hive Agile Sprints API
  slug: hive-agile-sprints-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Dashboard Widgets API from Hive — 2 operation(s) for dashboard widgets.
  name: Hive Dashboard Widgets API
  slug: hive-dashboard-widgets-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Form Submissions API from Hive — 1 operation(s) for form submissions.
  name: Hive Form Submissions API
  slug: hive-form-submissions-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Messages API from Hive — 1 operation(s) for messages.
  name: Hive Messages API
  slug: hive-messages-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Projects API from Hive — 6 operation(s) for projects.
  name: Hive Projects API
  slug: hive-projects-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Resource Assignments API from Hive — 2 operation(s) for resource assignments.
  name: Hive Resource Assignments API
  slug: hive-resource-assignments-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Teams API from Hive — 3 operation(s) for teams.
  name: Hive Teams API
  slug: hive-teams-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Users API from Hive — 2 operation(s) for users.
  name: Hive Users API
  slug: hive-users-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Hive — 2 operation(s) for webhooks.
  name: Hive Webhooks API
  slug: hive-webhooks-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Workflows API from Hive — 1 operation(s) for workflows.
  name: Hive Workflows API
  slug: hive-workflows-api
- baseURL: https://app.hive.com/api/v1
  baseurl_source: declared
  description: The Workspaces API from Hive — 15 operation(s) for workspaces.
  name: Hive Workspaces API
  slug: hive-workspaces-api
artifact_total: 30
collections:
- collection_type: open
  name: Hive Public Actions API
  slug: open-hive-actions-api
- collection_type: open
  name: Hive Public Actions Agile Sprints API
  slug: open-hive-agile-sprints-api
- collection_type: open
  name: Hive Public Actions Dashboard Widgets API
  slug: open-hive-dashboard-widgets-api
- collection_type: open
  name: Hive Public Actions Form Submissions API
  slug: open-hive-form-submissions-api
- collection_type: open
  name: Hive Public Actions Messages API
  slug: open-hive-messages-api
- collection_type: open
  name: Hive Public Actions Projects API
  slug: open-hive-projects-api
- collection_type: open
  name: Hive Public Actions Resource Assignments API
  slug: open-hive-resource-assignments-api
- collection_type: open
  name: Hive Public Actions Teams API
  slug: open-hive-teams-api
- collection_type: open
  name: Hive Public Actions Users API
  slug: open-hive-users-api
- collection_type: open
  name: Hive Public Actions Webhooks API
  slug: open-hive-webhooks-api
- collection_type: open
  name: Hive Public Actions Workflows API
  slug: open-hive-workflows-api
- collection_type: open
  name: Hive Public Actions Workspaces API
  slug: open-hive-workspaces-api
- collection_type: open
  name: Hive Public API
  slug: open-hive
common:
- group: other
  href: https://artifacts.apis.io/hive/capabilities/hive-capability-edges.yml
  title: Hive Business Capability Map
  type: CapabilityMap
  url: capabilities/hive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hive/agentic-access/hive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hive/security/hive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hive/authentication/hive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hive-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://hive.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hiveai
- group: company
  title: ''
  type: Website
  url: https://hive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hive.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hive.com/reference/introduction
- group: start
  title: ''
  type: Signup
  url: https://hive.com/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://hive.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.hive.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.hive.com/llms.txt
created: '2026-05-11'
description: Hive (hive.com) is a project management and team collaboration platform that centralizes projects, tasks, time tracking, messaging, and workflow automation across teams, with multiple project views including Kanban, Gantt, Timeline, and Calendar. The Hive Public API gives developers programmatic access to workspaces, projects, actions (tasks), users, comments, and other core resources, authenticated via API tokens scoped to a workspace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hive.png
layout: provider
modified: '2026-05-11'
name: Hive
nav: Providers
network: true
overview: 'Hive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Actions API, Agile Sprints API, Dashboard Widgets API, and 10 more. Tagged areas include Project Management, Task Management, Team Collaboration, Productivity, and Workflow Automation.


  The Hive catalog on APIs.io includes 1 Spectral governance ruleset.


  Hive''s developer surface includes authentication, engineering blog, documentation, API reference, signup flow, pricing, support, and 6 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Hive API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: hive-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hive/hive-2026-06-20T182800.png
security:
- kind: authentication
  name: Hive Authentication
  slug: hive-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hive Domain Security
  slug: hive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hive
tags:
- Project Management
- Task Management
- Team Collaboration
- Productivity
- Workflow Automation
- Time Tracking
website: https://hive.com/
---
