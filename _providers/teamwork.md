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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Teamwork.com Agentic Access
  operation_count: 3
  slug: teamwork-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://{site}.teamwork.com/projects/api/v3
  baseurl_source: declared
  description: The Activity API from Teamwork.com — 1 operation(s) for activity.
  name: Teamwork.com Activity API
  phrasing_intents:
  - id: deleteActivity
    intent: Delete an activity log entry
    question: How do I remove an entry from the project activity log?
  phrasing_ops: 1
  slug: teamwork-activity-api
- baseURL: https://{site}.teamwork.com/projects/api/v3
  baseurl_source: declared
  description: The Projects API from Teamwork.com — 1 operation(s) for projects.
  name: Teamwork.com Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects do I have access to?
  phrasing_ops: 1
  slug: teamwork-projects-api
- baseURL: https://{site}.teamwork.com/projects/api/v3
  baseurl_source: declared
  description: The Tasks API from Teamwork.com — 1 operation(s) for tasks.
  name: Teamwork.com Tasks API
  phrasing_intents:
  - id: listPersonalTasks
    intent: List my personal tasks
    question: What personal tasks are waiting for me?
  phrasing_ops: 1
  slug: teamwork-tasks-api
artifact_total: 11
collections:
- collection_type: open
  name: Teamwork.com Projects API v3 Activity API
  slug: open-teamwork-activity-api
- collection_type: open
  name: Teamwork.com API v3 Activity Projects API
  slug: open-teamwork-projects-api
- collection_type: open
  name: Teamwork.com Projects API v3 Activity Tasks API
  slug: open-teamwork-tasks-api
- collection_type: open
  name: Teamwork.com Projects API v3
  slug: open-teamwork
common:
- group: other
  href: https://artifacts.apis.io/teamwork/capabilities/teamwork-capability-edges.yml
  title: Teamwork.com Business Capability Map
  type: CapabilityMap
  url: capabilities/teamwork-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/teamwork/a2a/teamwork-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/teamwork-a2a.yml
- group: agent
  href: https://artifacts.apis.io/teamwork/agentic-access/teamwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teamwork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teamwork/security/teamwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teamwork/authentication/teamwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamwork-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamwork
- group: company
  title: ''
  type: Website
  url: https://www.teamwork.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.teamwork.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamwork.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.teamwork.com/signup
- group: operate
  title: ''
  type: Support
  url: https://support.teamwork.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamwork.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamwork-com
- group: company
  title: ''
  type: Blog
  url: https://www.teamwork.com/blog/
- group: operate
  title: ''
  type: Contact
  url: mailto:support@teamwork.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teamwork/mcp
created: '2026-05-11'
description: Teamwork.com is a project management and client work platform built for client services, agencies, and professional services teams to manage projects, tasks, time tracking, billing, resource planning, and collaboration in one place. The platform provides product offerings including Projects, Desk, Chat, Spaces, and CRM with deep integrations across the client delivery lifecycle. Teamwork.com offers a comprehensive REST API (v3) for the Projects product allowing programmatic access to projects, tasks, time entries, milestones, people, and reporting, with Bearer Token (OAuth 2.0) and HTTP Basic authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-05-11'
name: Teamwork.com
nav: Providers
network: true
overview: 'Teamwork.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Activity API, Projects API, and Tasks API. Tagged areas include Project Management, Client Services, Task Management, Time Tracking, and Collaboration.


  The Teamwork.com catalog on APIs.io includes 1 Spectral governance ruleset.


  Teamwork.com''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Teamwork.com API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: teamwork-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 37.8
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
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/teamwork/teamwork-2026-06-20T195100.png
security:
- kind: authentication
  name: Teamwork.com Authentication
  slug: teamwork-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Teamwork.com Domain Security
  slug: teamwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamwork
tags:
- Project Management
- Client Services
- Task Management
- Time Tracking
- Collaboration
- Professional Services Automation
- A2A
website: https://www.teamwork.com
---
