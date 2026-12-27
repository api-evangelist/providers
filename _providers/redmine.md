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
- acting_count: 16
  human_in_the_loop: 0
  name: Redmine Agentic Access
  operation_count: 32
  slug: redmine-agentic-access
  summary_line: 32 operations · 16 acting
api_count: 1
apis:
- description: REST API for Redmine providing JSON and XML access to issues, projects, users, time entries, wiki pages, attachments, versions, and other entities. Authentication uses HTTP Basic credentials or a per-
  name: Redmine REST API
  slug: rest-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Attachments API from Redmine — 1 operation(s) for attachments.
  name: Redmine Attachments API
  phrasing_intents:
  - id: getAttachments{id}Json
    intent: Get an attachment
    question: How do I download a file attached to a Redmine issue?
  - id: deleteAttachments{id}Json
    intent: Delete an attachment
    question: How do I remove a file attached to an issue?
  phrasing_ops: 2
  slug: redmine-attachments-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Custom Fields.json API from Redmine — 1 operation(s) for custom fields.json.
  name: Redmine Custom Fields.json API
  phrasing_intents:
  - id: getCustomFieldsJson
    intent: List custom fields
    question: What custom fields are defined in Redmine?
  phrasing_ops: 1
  slug: redmine-custom-fields-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Groups.json API from Redmine — 1 operation(s) for groups.json.
  name: Redmine Groups.json API
  phrasing_intents:
  - id: getGroupsJson
    intent: List user groups
    question: Which user groups exist in Redmine?
  - id: postGroupsJson
    intent: Create a user group
    question: How do I create a new group for users?
  phrasing_ops: 2
  slug: redmine-groups-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Issue Statuses.json API from Redmine — 1 operation(s) for issue statuses.json.
  name: Redmine Issue Statuses.json API
  phrasing_intents:
  - id: getIssueStatusesJson
    intent: List issue statuses
    question: What issue statuses are available for tracking issues?
  phrasing_ops: 1
  slug: redmine-issue-statuses-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Issues API from Redmine — 1 operation(s) for issues.
  name: Redmine Issues API
  phrasing_intents:
  - id: getIssues{id}Json
    intent: Show an issue
    question: How do I view the details of one issue?
  - id: putIssues{id}Json
    intent: Update an issue
    question: How do I change the status or assignee of an issue?
  - id: deleteIssues{id}Json
    intent: Delete an issue
    question: How do I delete an issue?
  phrasing_ops: 3
  slug: redmine-issues-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Issues.json API from Redmine — 1 operation(s) for issues.json.
  name: Redmine Issues.json API
  phrasing_intents:
  - id: getIssuesJson
    intent: List issues in a project
    question: How do I list all issues in a Redmine project?
  - id: postIssuesJson
    intent: Create an issue
    question: How do I create a new issue in a Redmine project?
  phrasing_ops: 2
  slug: redmine-issues-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The My API from Redmine — 1 operation(s) for my.
  name: Redmine My API
  phrasing_intents:
  - id: getMyAccountJson
    intent: Get my own Redmine account
    question: How do I see my own user account details in Redmine?
  phrasing_ops: 1
  slug: redmine-my-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Projects API from Redmine — 1 operation(s) for projects.
  name: Redmine Projects API
  phrasing_intents:
  - id: getProjects{id}Json
    intent: Show a project
    question: How do I look up a project by its id?
  - id: putProjects{id}Json
    intent: Update a project
    question: How do I rename or change a project's settings?
  - id: deleteProjects{id}Json
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 3
  slug: redmine-projects-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Projects.json API from Redmine — 1 operation(s) for projects.json.
  name: Redmine Projects.json API
  phrasing_intents:
  - id: getProjectsJson
    intent: List projects
    question: Which projects exist in my Redmine instance?
  - id: postProjectsJson
    intent: Create a project
    question: How do I create a new project?
  phrasing_ops: 2
  slug: redmine-projects-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Roles.json API from Redmine — 1 operation(s) for roles.json.
  name: Redmine Roles.json API
  phrasing_intents:
  - id: getRolesJson
    intent: List roles
    question: What roles are available for assigning users in Redmine?
  phrasing_ops: 1
  slug: redmine-roles-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Time Entries API from Redmine — 1 operation(s) for time entries.
  name: Redmine Time Entries API
  phrasing_intents:
  - id: getTimeEntries{id}Json
    intent: Show a time entry
    question: How do I look up one time entry by ID?
  - id: putTimeEntries{id}Json
    intent: Update a time entry
    question: Can I correct the hours on a time entry?
  - id: deleteTimeEntries{id}Json
    intent: Delete a time entry
    question: How do I remove a time entry?
  phrasing_ops: 3
  slug: redmine-time-entries-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Time Entries.json API from Redmine — 1 operation(s) for time entries.json.
  name: Redmine Time Entries.json API
  phrasing_intents:
  - id: getTimeEntriesJson
    intent: List time entries
    question: How do I see all time entries logged on my Redmine projects?
  - id: postTimeEntriesJson
    intent: Log a time entry
    question: How do I record hours worked on a Redmine issue?
  phrasing_ops: 2
  slug: redmine-time-entries-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Trackers.json API from Redmine — 1 operation(s) for trackers.json.
  name: Redmine Trackers.json API
  phrasing_intents:
  - id: getTrackersJson
    intent: List issue trackers
    question: What issue trackers are available in my Redmine project?
  phrasing_ops: 1
  slug: redmine-trackers-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Uploads.json API from Redmine — 1 operation(s) for uploads.json.
  name: Redmine Uploads.json API
  phrasing_intents:
  - id: postUploadsJson
    intent: Upload a file to Redmine
    question: How do I attach a file to a ticket or issue in Redmine?
  phrasing_ops: 1
  slug: redmine-uploads-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Users API from Redmine — 1 operation(s) for users.
  name: Redmine Users API
  phrasing_intents:
  - id: getUsers{id}Json
    intent: Get a user
    question: How do I look up a user by ID?
  - id: putUsers{id}Json
    intent: Update a user
    question: Can I change a user's name or email?
  - id: deleteUsers{id}Json
    intent: Delete a user
    question: How do I remove a user from Redmine?
  phrasing_ops: 3
  slug: redmine-users-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Users.json API from Redmine — 1 operation(s) for users.json.
  name: Redmine Users.json API
  phrasing_intents:
  - id: getUsersJson
    intent: List users
    question: Who are the users in my Redmine instance?
  - id: postUsersJson
    intent: Create a user
    question: How do I add a new user to Redmine?
  phrasing_ops: 2
  slug: redmine-users-json-api
- baseURL: https://<your-redmine-host>
  baseurl_source: declared
  description: The Wiki Pages.json API from Redmine — 1 operation(s) for wiki pages.json.
  name: Redmine Wiki Pages.json API
  phrasing_intents:
  - id: getWikiPagesJson
    intent: List wiki pages
    question: What pages exist in a project's wiki?
  - id: postWikiPagesJson
    intent: Create a wiki page
    question: How do I create a new page in a wiki?
  phrasing_ops: 2
  slug: redmine-wiki-pages-json-api
artifact_total: 40
collections:
- collection_type: open
  name: Redmine REST Attachments API
  slug: open-redmine-attachments-api
- collection_type: open
  name: Redmine REST Attachments Custom Fields.json API
  slug: open-redmine-custom-fields-json-api
- collection_type: open
  name: Redmine REST Attachments Groups.json API
  slug: open-redmine-groups-json-api
- collection_type: open
  name: Redmine REST Attachments Issue Statuses.json API
  slug: open-redmine-issue-statuses-json-api
- collection_type: open
  name: Redmine REST Attachments Issues API
  slug: open-redmine-issues-api
- collection_type: open
  name: Redmine REST Attachments Issues.json API
  slug: open-redmine-issues-json-api
- collection_type: open
  name: Redmine REST Attachments My API
  slug: open-redmine-my-api
- collection_type: open
  name: Redmine REST Attachments Projects API
  slug: open-redmine-projects-api
- collection_type: open
  name: Redmine REST Attachments Projects.json API
  slug: open-redmine-projects-json-api
- collection_type: open
  name: Redmine REST Attachments Roles.json API
  slug: open-redmine-roles-json-api
- collection_type: open
  name: Redmine REST Attachments Time Entries API
  slug: open-redmine-time-entries-api
- collection_type: open
  name: Redmine REST Attachments Time Entries.json API
  slug: open-redmine-time-entries-json-api
- collection_type: open
  name: Redmine REST Attachments Trackers.json API
  slug: open-redmine-trackers-json-api
- collection_type: open
  name: Redmine REST Attachments Uploads.json API
  slug: open-redmine-uploads-json-api
- collection_type: open
  name: Redmine REST Attachments Users API
  slug: open-redmine-users-api
- collection_type: open
  name: Redmine REST Attachments Users.json API
  slug: open-redmine-users-json-api
- collection_type: open
  name: Redmine REST Attachments Wiki Pages.json API
  slug: open-redmine-wiki-pages-json-api
- collection_type: open
  name: Redmine REST API
  slug: open-redmine
common:
- group: other
  href: https://artifacts.apis.io/redmine/capabilities/redmine-capability-edges.yml
  title: Redmine Business Capability Map
  type: CapabilityMap
  url: capabilities/redmine-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/redmine/agentic-access/redmine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redmine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/redmine/security/redmine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redmine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/redmine/authentication/redmine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redmine-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.redmine.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.redmine.org/guide
- group: docs
  title: ''
  type: API Documentation
  url: https://www.redmine.org/projects/redmine/wiki/rest_api
- group: other
  title: ''
  type: Download
  url: https://www.redmine.org/projects/redmine/wiki/Download
- group: build
  title: ''
  type: Source Code
  url: https://www.redmine.org/projects/redmine/repository
- group: build
  title: ''
  type: GitHub Mirror
  url: https://github.com/redmine/redmine
- group: company
  title: ''
  type: Blog
  url: https://www.redmine.org/news.atom
- group: build
  title: ''
  type: Plugins
  url: https://www.redmine.org/plugins
- group: operate
  title: ''
  type: Forums
  url: https://www.redmine.org/projects/redmine/boards
- group: operate
  title: ''
  type: Issue Tracker
  url: https://www.redmine.org/projects/redmine/issues
- group: commercial
  title: ''
  type: License
  url: https://www.redmine.org/projects/redmine/wiki/Redmine_License
created: '2026-05-11'
description: Redmine is a flexible open source project management web application written in Ruby on Rails that supports multiple projects, issue tracking, Gantt charts, wikis, forums, time tracking, and SCM integration. The Redmine REST API exposes JSON and XML endpoints for issues, projects, users, time entries, wiki pages, attachments, and more. Authentication is supported via HTTP Basic credentials or per-user API keys, with optional user impersonation for administrator accounts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redmine.png
layout: provider
modified: '2026-05-11'
name: Redmine
nav: Providers
network: true
overview: 'Redmine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Attachments API, Custom Fields.json API, Groups.json API, and 15 more. Tagged areas include Project Management, Issue Tracking, Open Source, Ruby on Rails, and Bug Tracking.


  The Redmine catalog on APIs.io includes 1 Spectral governance ruleset.


  Redmine''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Redmine API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: redmine-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 47.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/redmine/redmine-2026-06-20T192728.png
security:
- kind: authentication
  name: Redmine Authentication
  slug: redmine-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Redmine Domain Security
  slug: redmine-domain-security
  summary_line: TLSv1.3
slug: redmine
tags:
- Project Management
- Issue Tracking
- Open Source
- Ruby on Rails
- Bug Tracking
- Time Tracking
website: https://www.redmine.org
---
