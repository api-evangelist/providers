---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ninety.io Agentic Access
  operation_count: 25
  slug: ninetyio-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Issues API from Ninety.io — 3 operation(s) for issues.
  name: Ninety.io Issues API
  phrasing_intents:
  - id: PublicIssueController_queryIssues
    intent: Search issues across teams
    question: How do I find issues in a specific time interval?
  - id: PublicIssueController_getIssue
    intent: Get an issue by id
    question: How do I read one issue's title, description and comments?
  - id: PublicIssueController_updateIssue
    intent: Update an issue
    question: How do I mark an issue as completed?
  - id: PublicIssueController_deleteIssue
    intent: Delete an issue
    question: How do I permanently delete an issue?
  - id: PublicIssueController_createIssue
    intent: Create an issue for a team
    question: How do I create a new issue for a team?
  phrasing_ops: 5
  slug: ninetyio-issues-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Milestones API from Ninety.io — 2 operation(s) for milestones.
  name: Ninety.io Milestones API
  phrasing_intents:
  - id: PublicMilestoneController_findOne
    intent: Get a milestone by id
    question: How do I look up a milestone by its id?
  - id: PublicMilestoneController_update
    intent: Update a milestone
    question: Can I change a milestone's title or due date?
  - id: PublicMilestoneController_create
    intent: Create a milestone on a rock
    question: How do I add a milestone to a rock?
  phrasing_ops: 3
  slug: ninetyio-milestones-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Rocks API from Ninety.io — 3 operation(s) for rocks.
  name: Ninety.io Rocks API
  phrasing_intents:
  - id: PublicRockController_queryRocks
    intent: Search and list Rocks
    question: Which Rocks are on track versus off track across my team?
  - id: PublicRockController_findOne
    intent: Get a Rock by id
    question: What are the details of one Rock?
  - id: PublicRockController_update
    intent: Update a Rock
    question: Can I change a Rock's status or due date?
  - id: PublicRockController_delete
    intent: Delete a Rock
    question: Can I delete a Rock?
  - id: PublicRockController_create
    intent: Create a Rock
    question: How do I create a new Rock in my account?
  phrasing_ops: 5
  slug: ninetyio-rocks-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Scorecard API from Ninety.io — 5 operation(s) for scorecard.
  name: Ninety.io Scorecard API
  phrasing_intents:
  - id: PublicScorecardController_queryKpis
    intent: Search public scorecard measurables
    question: Which public scorecard measurables are assigned to a given owner?
  - id: PublicScorecardController_putScore
    intent: Score a public measurable for a period
    question: How do I enter a score for a public measurable?
  - id: PublicScorecardController_putNote
    intent: Add or update a public measurable note
    question: Can I add a note to a public measurable?
  - id: PublicScorecardController_deleteScore
    intent: Delete a public measurable score
    question: How do I remove a score from a public measurable?
  - id: PublicScorecardController_deleteNote
    intent: Delete a public measurable note
    question: Can I delete a note from a public measurable?
  phrasing_ops: 5
  slug: ninetyio-scorecard-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Teams API from Ninety.io — 1 operation(s) for teams.
  name: Ninety.io Teams API
  phrasing_intents:
  - id: PublicTeamController_findAll
    intent: List teams I belong to
    question: Which teams does the signed-in user belong to?
  phrasing_ops: 1
  slug: ninetyio-teams-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The To-Dos API from Ninety.io — 3 operation(s) for to-dos.
  name: Ninety.io To-Dos API
  phrasing_intents:
  - id: PublicTodoController_create
    intent: Create a to-do
    question: How do I create a to-do for a teammate?
  - id: PublicTodoController_queryTodos
    intent: Search to-dos
    question: Which to-dos are overdue or past due?
  - id: PublicTodoController_findOne
    intent: Get a to-do
    question: What is the title and due date of a to-do?
  - id: PublicTodoController_update
    intent: Update a to-do
    question: How do I mark a to-do as completed?
  - id: PublicTodoController_delete
    intent: Delete a to-do
    question: How do I permanently delete a to-do?
  phrasing_ops: 5
  slug: ninetyio-to-dos-api
- baseURL: https://api.public.ninety.io/v1
  baseurl_source: declared
  description: The Users API from Ninety.io — 1 operation(s) for users.
  name: Ninety.io Users API
  phrasing_intents:
  - id: PublicUserController_findOne
    intent: Get a user by ID
    question: How do I look up a user's profile by their ID?
  phrasing_ops: 1
  slug: ninetyio-users-api
arazzos:
- description: Resolve a team, create a quarterly Rock, and attach a Milestone to it.
  name: Create a Ninety Rock with Milestones
  slug: ninetyio-create-rock-with-milestones
- description: Resolve a team, create an Issue on its list, then mark it solved.
  name: Log and Solve a Ninety Issue
  slug: ninetyio-log-and-solve-issue
artifact_total: 28
collections:
- collection_type: open
  name: Ninety Public Issues API
  slug: open-ninetyio-issues-api
- collection_type: open
  name: Ninety Public Issues Milestones API
  slug: open-ninetyio-milestones-api
- collection_type: open
  name: Ninety Public Issues Rocks API
  slug: open-ninetyio-rocks-api
- collection_type: open
  name: Ninety Public Issues Scorecard API
  slug: open-ninetyio-scorecard-api
- collection_type: open
  name: Ninety Public Issues Teams API
  slug: open-ninetyio-teams-api
- collection_type: open
  name: Ninety Public Issues To-Dos API
  slug: open-ninetyio-to-dos-api
- collection_type: open
  name: Ninety Public Issues Users API
  slug: open-ninetyio-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/ninetyio/plans/ninetyio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninetyio-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ninety.io/eos/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ninety.io/eos/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/ninetyio/capabilities/ninetyio-capability-edges.yml
  title: Ninety.io Business Capability Map
  type: CapabilityMap
  url: capabilities/ninetyio-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ninety.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ninety.io/en/articles/15505694-api-reference-and-access
- group: docs
  title: ''
  type: APIReference
  url: https://api.public.ninety.io/v1/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ninety.io/en/articles/15505694-api-reference-and-access
- group: operate
  title: ''
  type: Support
  url: https://help.ninety.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ninety.io/
- group: operate
  title: ''
  type: Community
  url: https://community.ninety.io/
- group: company
  title: ''
  type: Blog
  url: https://www.ninety.io/updates
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ninety.io/product-updates
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ninety.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.ninety.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.ninety.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ninety.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ninety.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.ninety.io/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ninety.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ninety.io/
- group: auth
  href: https://artifacts.apis.io/ninetyio/authentication/ninetyio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ninetyio-authentication.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/conventions/ninetyio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ninetyio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/errors/ninetyio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ninetyio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/lifecycle/ninetyio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ninetyio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/conformance/ninetyio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ninetyio-conformance.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/data-model/ninetyio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ninetyio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ninetyio/changelog/ninetyio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ninetyio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ninetyio/mcp/ninetyio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ninetyio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ninetyio/llms/ninetyio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ninetyio-llms.txt
- group: other
  href: https://artifacts.apis.io/ninetyio/overlays/ninetyio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ninetyio-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ninetyio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/arazzo/ninetyio-create-rock-with-milestones.yml
  title: Create a Ninety Rock with Milestones
  type: Arazzo
  url: arazzo/ninetyio-create-rock-with-milestones.yml
- group: design
  href: https://artifacts.apis.io/ninetyio/arazzo/ninetyio-log-and-solve-issue.yml
  title: Log and Solve a Ninety Issue
  type: Arazzo
  url: arazzo/ninetyio-log-and-solve-issue.yml
- group: agent
  href: https://artifacts.apis.io/ninetyio/agentic-access/ninetyio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ninetyio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ninetyio/security/ninetyio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninetyio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ninetyio/terms/ninetyio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ninetyio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ninetyio/privacy/ninetyio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ninetyio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ninetyio/compliance/ninetyio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ninetyio-compliance.yml
- group: other
  href: https://artifacts.apis.io/ninetyio/eligibility/ninetyio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ninetyio-eligibility.yml
created: '2026-07-17'
description: Ninety.io (Ninety) is a software platform for implementing the Entrepreneurial Operating System (EOS). It gives founders and leadership teams purpose-built tools for the Accountability Chart, the Vision/Traction Organizer (V/TO), quarterly Rocks, the weekly Scorecard, To-Dos, the Issues List, and EOS meeting rhythms such as the Level 10 meeting. Ninety exposes a REST Public API (v1) at api.public.ninety.io authenticated with per-user Personal Access Tokens, giving programmatic create/read/update/delete access to To-Dos, Issues, Rocks, Milestones, Scorecard measurables (KPIs, scores, notes), Teams, and Users.
finops:
- has_sources: true
  method: derived
  name: Ninety.io Finops
  primary_unit: user
  service_category: ''
  slug: ninetyio-finops
  template: false
image: https://www.ninety.io/hubfs/LI_Thumb_Home.jpg
layout: provider
modified: '2026-10-06'
name: Ninety.io
nav: Providers
network: true
overview: 'Ninety.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Issues API, Milestones API, Rocks API, and 4 more. Tagged areas include Company, EOS, Entrepreneurial Operating System, Business Management, and Meetings.


  The Ninety.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Ninety.io''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Ninety.io Plans Pricing
  plan_count: 4
  slug: ninetyio-plans-pricing
- name: Ninety.io Price Estimates
  plan_count: 0
  slug: ninetyio-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Ninety.io API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 4
  slug: ninetyio-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 50.8
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/ninetyio/ninetyio-2026-08-07T185322.png
security:
- kind: authentication
  name: Ninety.io Authentication
  slug: ninetyio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ninety.io Domain Security
  slug: ninetyio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ninety.io Trust Center
  slug: ninetyio-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Manage Ninety Issues
  slug: ninetyio-manage-issues
  url: https://artifacts.apis.io/ninetyio/skills/ninetyio-manage-issues.md
- name: Manage Ninety Rocks and Milestones
  slug: ninetyio-manage-rocks-milestones
  url: https://artifacts.apis.io/ninetyio/skills/ninetyio-manage-rocks-milestones.md
- name: Manage Ninety To-Dos
  slug: ninetyio-manage-todos
  url: https://artifacts.apis.io/ninetyio/skills/ninetyio-manage-todos.md
- name: Update Ninety Scorecard
  slug: ninetyio-update-scorecard
  url: https://artifacts.apis.io/ninetyio/skills/ninetyio-update-scorecard.md
slug: ninetyio
tags:
- Company
- EOS
- Entrepreneurial Operating System
- Business Management
- Meetings
- Productivity
- Scorecards
- Team Management
- Goal Tracking
website: https://www.ninety.io/
---
