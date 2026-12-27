---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Areas API from Trail — 1 operation(s) for areas.
  name: Trail Areas API
  phrasing_intents:
  - id: getPublicAreasV1List
    intent: List all my areas
    question: How do I get a list of all the areas in my Trail account?
  phrasing_ops: 1
  slug: trail-areas-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Scores API from Trail — 1 operation(s) for scores.
  name: Trail Scores API
  phrasing_intents:
  - id: postPublicScoresV1Scores
    intent: Get scores over a date range
    question: How do I pull scores for a date range?
  phrasing_ops: 1
  slug: trail-scores-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Sites API from Trail — 2 operation(s) for sites.
  name: Trail Sites API
  phrasing_intents:
  - id: getSites
    intent: List my sites
    question: Which sites do I have access to?
  - id: getPublicSitesV1List
    intent: List public sites
    question: What public sites are open to anyone in Trail?
  phrasing_ops: 2
  slug: trail-sites-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Tags API from Trail — 1 operation(s) for tags.
  name: Trail Tags API
  phrasing_intents:
  - id: getPublicTagsV1List
    intent: List tags for categorizing tasks
    question: What tags exist in my Trail account that I can use to categorize tasks?
  phrasing_ops: 1
  slug: trail-tags-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Task Instances API from Trail — 2 operation(s) for task instances.
  name: Trail Task Instances API
  phrasing_intents:
  - id: postPublicTaskInstancesV1TaskInstances
    intent: Create a task instance from a template
    question: How do I create a new task on a site from an automated task template?
  - id: getPublicTaskInstancesV1TaskInstancesById
    intent: Get a task instance
    question: How do I look up one task instance by its ID?
  phrasing_ops: 2
  slug: trail-task-instances-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Task Reports API from Trail — 4 operation(s) for task reports.
  name: Trail Task Reports API
  phrasing_intents:
  - id: postPublicTaskReportsV1Comments
    intent: Get comments for task instances
    question: How do I pull comments for a batch of task instances?
  - id: postPublicTaskReportsV1Checklists
    intent: Get checklist items for task instances
    question: Where do I get the checklist items for several task instances?
  - id: postPublicTaskReportsV1TaskInstances
    intent: List task instances for templates
    question: Which task instances were completed for certain templates between two dates?
  - id: postPublicTaskReportsV1RecordLogs
    intent: Get record logs for task instances
    question: How do I pull the record logs for a batch of task instances?
  phrasing_ops: 4
  slug: trail-task-reports-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Task Templates API from Trail — 2 operation(s) for task templates.
  name: Trail Task Templates API
  phrasing_intents:
  - id: getTaskTemplates
    intent: List task templates
    question: What task templates are available for my account?
  - id: getPublicTaskTemplatesV1List
    intent: List task templates from the public endpoint
    question: Which task templates can I pull from Trail's public task templates endpoint?
  phrasing_ops: 2
  slug: trail-task-templates-api
- baseURL: https://web.trailapp.com/api
  baseurl_source: declared
  description: The Tasks API from Trail — 1 operation(s) for tasks.
  name: Trail Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks for a template on a date
    question: What tasks are scheduled for a task template at a location on a given day?
  - id: createTask
    intent: Create a task
    question: How do I create a task for a location?
  phrasing_ops: 2
  slug: trail-tasks-api
artifact_total: 25
collections:
- collection_type: open
  name: Areas API
  slug: open-trail-areas-api
- collection_type: open
  name: Areas Scores API
  slug: open-trail-scores-api
- collection_type: open
  name: Areas Sites API
  slug: open-trail-sites-api
- collection_type: open
  name: Areas Tags API
  slug: open-trail-tags-api
- collection_type: open
  name: Areas Task Instances API
  slug: open-trail-task-instances-api
- collection_type: open
  name: Areas Task Reports API
  slug: open-trail-task-reports-api
- collection_type: open
  name: Areas Task Templates API
  slug: open-trail-task-templates-api
- collection_type: open
  name: Areas Tasks API
  slug: open-trail-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/trail/plans/trail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trail-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trail/overlays/trail-areas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trail-areas-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/trail/security/trail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trail/scopes/trail-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trail-scopes.yml
- group: auth
  href: https://artifacts.apis.io/trail/authentication/trail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trail-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://trailapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://web.trailapp.com/api-docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://web.trailapp.com/api-docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://answers.trailapp.com/en/articles/9166997-trail-s-task-reports-api
- group: operate
  title: ''
  type: Support
  url: https://answers.trailapp.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://answers.trailapp.com/
- group: company
  title: ''
  type: Blog
  url: https://trailapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trailapp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.trailapp.com/check-out
- group: start
  title: ''
  type: Login
  url: https://web.trailapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://answers.trailapp.com/en/articles/5797043-trail-part-of-the-access-group-terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trailsuite
- group: operate
  title: ''
  type: StatusPage
  url: https://hospitality-theaccessgroup.statushub.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://answers.trailapp.com/en/collections/19359271-release-notes
- group: operate
  href: https://artifacts.apis.io/trail/changelog/trail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trail-changelog.yml
- group: agent
  href: https://artifacts.apis.io/trail/llms/trail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trail-llms.txt
- group: agent
  href: https://artifacts.apis.io/trail/well-known/trail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trail-well-known.yml
- group: design
  href: https://artifacts.apis.io/trail/errors/trail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trail/lifecycle/trail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trail/conformance/trail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trail-conformance.yml
- group: design
  href: https://artifacts.apis.io/trail/conventions/trail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trail-conventions.yml
- group: operate
  href: https://artifacts.apis.io/trail/rate-limits/trail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trail-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/trail/mcp/trail-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/trail-mcp.yml
- group: design
  href: https://artifacts.apis.io/trail/data-model/trail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trail-data-model.yml
- group: build
  href: https://artifacts.apis.io/trail/examples/trail-examples.yml
  title: ''
  type: Examples
  url: examples/trail-examples.yml
- group: agent
  href: https://artifacts.apis.io/trail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/trail/terms/trail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trail-terms-of-service.yml
created: '2026-07-17'
description: Trail is a digital checklist and work management platform for hospitality and leisure teams, now part of The Access Group (originally Trailsuite Ltd, a Seedcamp portfolio company). Trail digitises daily operations — food safety checks, brand standards, compliance logs and task management — across sites, and publishes a set of API-key-secured public APIs (Task Reports, Task Instances, Task Templates, Sites, Areas, Tags, Scores) plus an OAuth2-secured Evo API, documented with OpenAPI at web.trailapp.com/api-docs.
finops:
- has_sources: true
  method: derived
  name: Trail Finops
  primary_unit: site
  service_category: ''
  slug: trail-finops
  template: false
image: https://cdn.prod.website-files.com/66f405a237adee7cf0668f38/67257ad8aa5f301b38dcd1af_transparent.png
layout: provider
modified: '2026-07-21'
name: Trail
nav: Providers
network: true
overview: 'Trail publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Areas API, Scores API, Sites API, and 5 more. Tagged areas include Company, Hospitality, Checklists, Task Management, and Compliance.


  The Trail catalog on APIs.io includes 1 Spectral governance ruleset.


  Trail''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Trail Plans Pricing
  plan_count: 4
  slug: trail-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Trail Rate Limits
  slug: trail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Trail API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: trail-rules
scopes:
- name: Trail Scopes
  scope_count: 4
  slug: trail-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.06
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 53.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trail/trail-2026-08-17T082424.png
security:
- kind: authentication
  name: Trail Authentication
  slug: trail-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Trail Domain Security
  slug: trail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: trail-pull-task-reports
  slug: trail-pull-task-reports
  url: https://artifacts.apis.io/trail/skills/trail-pull-task-reports.md
- name: trail-trigger-task
  slug: trail-trigger-task
  url: https://artifacts.apis.io/trail/skills/trail-trigger-task.md
slug: trail
tags:
- Company
- Hospitality
- Checklists
- Task Management
- Compliance
- Food Safety
website: https://trailapp.com
---
