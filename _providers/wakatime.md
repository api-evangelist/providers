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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: WakaTime Agentic Access
  operation_count: 51
  slug: wakatime-agentic-access
  summary_line: 51 operations · 11 acting
api_count: 20
apis:
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Per-project commits enriched with coding time.
  name: WakaTime Commits API
  phrasing_intents:
  - id: listProjectCommits
    intent: List commits with coding time for a project
    question: How much time did my team spend coding on each commit in a project?
  - id: getProjectCommit
    intent: Get one commit with coding time
    question: How much time did I spend coding on a specific commit?
  phrasing_ops: 2
  slug: wakatime-commits-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: User and organization custom-rule definitions for time attribution.
  name: WakaTime Custom Rules API
  phrasing_intents:
  - id: listCustomRules
    intent: List my custom attribution rules
    question: What custom time-attribution rules have I set up?
  - id: putCustomRules
    intent: Create or update custom attribution rules
    question: How do I add a custom rule to attribute time to a project?
  - id: deleteCustomRule
    intent: Delete a custom attribution rule
    question: How do I remove a custom rule I no longer use?
  - id: getCustomRulesProgress
    intent: Check custom rules reprocessing progress
    question: Is my custom rules reprocessing job still running?
  - id: abortCustomRulesProgress
    intent: Abort custom rules reprocessing
    question: How do I stop a custom rules reprocessing job that's taking too long?
  phrasing_ops: 5
  slug: wakatime-custom-rules-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Full data exports.
  name: WakaTime Data Dumps API
  phrasing_intents:
  - id: listDataDumps
    intent: List my data exports
    question: Which data exports have I requested?
  - id: createDataDump
    intent: Request a new data export
    question: How do I get a copy of my WakaTime data?
  phrasing_ops: 2
  slug: wakatime-data-dumps-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Continuous time-on-task spans derived from heartbeats.
  name: WakaTime Durations API
  phrasing_intents:
  - id: listDurations
    intent: Get daily coding time by project
    question: How much time did I spend coding on a project today?
  phrasing_ops: 1
  slug: wakatime-durations-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Available editor plugins and versions.
  name: WakaTime Editors API
  phrasing_intents:
  - id: listEditors
    intent: List available editor plugins
    question: Which editor plugins and versions does WakaTime support?
  phrasing_ops: 1
  slug: wakatime-editors-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Non-IDE activity durations created via the API.
  name: WakaTime External Durations API
  phrasing_intents:
  - id: listExternalDurations
    intent: List external durations for a day
    question: How much time did I spend on a meeting or design tool today?
  - id: createExternalDuration
    intent: Record a meeting or design tool session
    question: How do I log time spent in a meeting that wasn't in my editor?
  - id: createExternalDurationsBulk
    intent: Log many external durations at once
    question: Can I send up to 1,000 external durations in one request?
  - id: deleteExternalDurationsBulk
    intent: Delete external durations by id and date
    question: How do I remove external durations I recorded by mistake?
  phrasing_ops: 4
  slug: wakatime-external-durations-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: User coding goals and their progress.
  name: WakaTime Goals API
  phrasing_intents:
  - id: listGoals
    intent: List my coding goals
    question: What coding goals have I set?
  - id: getGoal
    intent: Get one goal's progress
    question: How far am I toward a specific goal?
  phrasing_ops: 2
  slug: wakatime-goals-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Coding-activity pings sent by editor plugins.
  name: WakaTime Heartbeats API
  phrasing_intents:
  - id: listHeartbeats
    intent: List my daily heartbeats
    question: What did I code on a given day?
  - id: createHeartbeat
    intent: Send a single heartbeat from my editor
    question: How does my editor plugin send a heartbeat?
  - id: createHeartbeatsBulk
    intent: Send many heartbeats in one request
    question: Can I send several heartbeats at once?
  - id: deleteHeartbeatsBulk
    intent: Delete many heartbeats at once
    question: How do I delete several heartbeats by date?
  phrasing_ops: 4
  slug: wakatime-heartbeats-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Curated analytics views (weekdays, days, projects, languages, editors, machines, operating systems, AI days, best day, daily average).
  name: WakaTime Insights API
  phrasing_intents:
  - id: getInsight
    intent: Get a time-tracking insight
    question: How much time did I spend on a language last week?
  phrasing_ops: 1
  slug: wakatime-insights-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: Programming languages.
  name: WakaTime Languages API
  phrasing_intents:
  - id: listLanguages
    intent: List all languages WakaTime recognizes
    question: Which programming languages does WakaTime recognize?
  - id: listProgramLanguages
    intent: List programming-language metadata
    question: What metadata is available for each programming language?
  - id: listUserLanguages
    intent: List languages I've logged time in
    question: Which languages have I logged time in?
  phrasing_ops: 3
  slug: wakatime-languages-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: Public and private leaderboard rankings.
  name: WakaTime Leaderboards API
  phrasing_intents:
  - id: listLeaders
    intent: Get the public WakaTime leaderboard
    question: Who is on the public WakaTime leaderboard?
  - id: listPrivateLeaderboards
    intent: List my private leaderboards
    question: What private leaderboards have I created?
  - id: listPrivateLeaderboardLeaders
    intent: Get rankings on a private leaderboard
    question: Who is leading on one of my private leaderboards?
  phrasing_ops: 3
  slug: wakatime-leaderboards-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Devices that have sent heartbeats.
  name: WakaTime Machines API
  phrasing_intents:
  - id: listMachineNames
    intent: List devices that sent heartbeats
    question: Which devices have sent heartbeats for my user?
  phrasing_ops: 1
  slug: wakatime-machines-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: WakaTime infrastructure metadata.
  name: WakaTime Meta API
  phrasing_intents:
  - id: getMeta
    intent: Get WakaTime infrastructure metadata
    question: What IP ranges does WakaTime use for its servers?
  phrasing_ops: 1
  slug: wakatime-meta-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Team/organization dashboards and member analytics.
  name: WakaTime Organizations API
  phrasing_intents:
  - id: listOrgs
    intent: List the organizations I belong to
    question: Which organizations does my WakaTime account belong to?
  - id: listOrgCustomRules
    intent: List an organization's custom rules
    question: What custom rules are defined at the organization level?
  - id: putOrgCustomRules
    intent: Replace an organization's custom rules
    question: How do I replace the custom rules for an organization?
  - id: listOrgDashboards
    intent: List the dashboards in an organization
    question: Which dashboards are available in my organization?
  - id: listDashboardMembers
    intent: List the members of an organization dashboard
    question: Who is included in a particular organization dashboard?
  - id: listDashboardSummaries
    intent: Get aggregated daily summaries for an organization dashboard
    question: How much time did my organization spend on a project each day?
  - id: listDashboardMemberSummaries
    intent: Get one member's time summaries for a date range
    question: How much time did a team member spend on the dashboard in a given period?
  - id: listDashboardDurations
    intent: Get daily durations for an organization dashboard
    question: How many hours did my organization spend on a dashboard on a given day?
  phrasing_ops: 9
  slug: wakatime-organizations-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Projects the authenticated user has logged time against.
  name: WakaTime Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my tracked projects
    question: Which projects have I logged time against?
  - id: getProject
    intent: Get a project's details
    question: How do I see the details of one project?
  phrasing_ops: 2
  slug: wakatime-projects-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: User-wide statistics over preset and custom ranges.
  name: WakaTime Stats API
  phrasing_intents:
  - id: getAllTimeSinceTodayCurrent
    intent: Get my all-time coding time
    question: How many hours have I coded since I started using WakaTime?
  - id: getAllTimeSinceToday
    intent: Get another user's all-time coding time
    question: How much has a teammate coded since their account started?
  - id: getStatsForRange
    intent: Get my coding stats for a date range
    question: How much time did I spend coding last month?
  - id: getStatsByRange
    intent: Get my coding stats for a preset range
    question: How many hours did I code last week?
  - id: getStatsAggregated
    intent: Get aggregated coding stats across all users
    question: What's the average coding time across all WakaTime users?
  phrasing_ops: 5
  slug: wakatime-stats-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Cached today-only stats for status-bar displays.
  name: WakaTime Status Bar API
  phrasing_intents:
  - id: getStatusBar
    intent: Get today's status bar stats
    question: How do I get today's time-tracking stats for my editor status bar?
  phrasing_ops: 1
  slug: wakatime-status-bar-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Daily aggregations of coding activity by project, language, editor, OS, machine, branch, and category.
  name: WakaTime Summaries API
  phrasing_intents:
  - id: listSummaries
    intent: Summarize coding activity by project and language
    question: How much time did I spend coding in a given project last month?
  phrasing_ops: 1
  slug: wakatime-summaries-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Editor + OS user-agent inventory.
  name: WakaTime User Agents API
  phrasing_intents:
  - id: listUserAgents
    intent: List the editors and operating systems I've used
    question: Which editors and operating systems have I used?
  phrasing_ops: 1
  slug: wakatime-user-agents-api
- baseURL: https://wakatime.com/api/v1/
  baseurl_source: declared
  description: Authenticated user profile and public user lookups.
  name: WakaTime Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get my own user profile
    question: How do I see my own WakaTime profile?
  - id: getUser
    intent: Get another user's public profile
    question: How do I see another developer's public profile?
  phrasing_ops: 2
  slug: wakatime-users-api
arazzos:
- description: Pull the status-bar today snapshot, then the day's raw heartbeats and computed durations.
  name: WakaTime Daily Activity Audit
  slug: wakatime-daily-activity-audit-workflow
- description: Check for existing data exports, create a new dump when none exist, then re-list to confirm.
  name: WakaTime Data Dump Export
  slug: wakatime-data-dump-export-workflow
- description: List the user's coding goals, then load the detailed progress for the first goal.
  name: WakaTime Goals Review
  slug: wakatime-goals-review-workflow
- description: Read the public leaderboard, resolve the top leader's public profile, and their all-time totals.
  name: WakaTime Leaderboard To User
  slug: wakatime-leaderboard-to-user-workflow
- description: List the user's private leaderboards, load one board's rankings, then resolve the top member.
  name: WakaTime Private Leaderboard Rankings
  slug: wakatime-private-leaderboard-rankings-workflow
- description: Resolve the current user, load a project's details, list its commits, then fetch one commit.
  name: WakaTime Project Deep Dive
  slug: wakatime-project-deep-dive-workflow
- description: Send a single editor heartbeat, then list the day's heartbeats to confirm it landed.
  name: WakaTime Send Heartbeat And Verify
  slug: wakatime-send-heartbeat-and-verify-workflow
- description: Compare a preset named-range stat set against a custom-range stat set and the global aggregate.
  name: WakaTime Stats Range Comparison
  slug: wakatime-stats-range-comparison-workflow
- description: Pull daily summaries over a date range, then drill into a single day's activity durations.
  name: WakaTime Summaries To Durations Drilldown
  slug: wakatime-summaries-to-durations-workflow
- description: Assemble a snapshot of the authenticated user's profile, all-time totals, recent stats, and projects.
  name: WakaTime User Profile Overview
  slug: wakatime-user-profile-overview-workflow
artifact_total: 86
collections:
- collection_type: postman
  name: WakaTime API
  slug: postman-wakatime-api-v1
- collection_type: open
  name: WakaTime API
  slug: open-wakatime-api-v1
- collection_type: open
  name: WakaTime Commits API
  slug: open-wakatime-commits-api
- collection_type: open
  name: WakaTime Commits Custom Rules API
  slug: open-wakatime-custom-rules-api
- collection_type: open
  name: WakaTime Commits Data Dumps API
  slug: open-wakatime-data-dumps-api
- collection_type: open
  name: WakaTime Commits Durations API
  slug: open-wakatime-durations-api
- collection_type: open
  name: WakaTime Commits Editors API
  slug: open-wakatime-editors-api
- collection_type: open
  name: WakaTime Commits External Durations API
  slug: open-wakatime-external-durations-api
- collection_type: open
  name: WakaTime Commits Goals API
  slug: open-wakatime-goals-api
- collection_type: open
  name: WakaTime Commits Heartbeats API
  slug: open-wakatime-heartbeats-api
- collection_type: open
  name: WakaTime Commits Insights API
  slug: open-wakatime-insights-api
- collection_type: open
  name: WakaTime Commits Languages API
  slug: open-wakatime-languages-api
- collection_type: open
  name: WakaTime Commits Leaderboards API
  slug: open-wakatime-leaderboards-api
- collection_type: open
  name: WakaTime Commits Machines API
  slug: open-wakatime-machines-api
- collection_type: open
  name: WakaTime Commits Meta API
  slug: open-wakatime-meta-api
- collection_type: open
  name: WakaTime Commits Organizations API
  slug: open-wakatime-organizations-api
- collection_type: open
  name: WakaTime Commits Projects API
  slug: open-wakatime-projects-api
- collection_type: open
  name: WakaTime Commits Stats API
  slug: open-wakatime-stats-api
- collection_type: open
  name: WakaTime Commits Status Bar API
  slug: open-wakatime-status-bar-api
- collection_type: open
  name: WakaTime Commits Summaries API
  slug: open-wakatime-summaries-api
- collection_type: open
  name: WakaTime Commits User Agents API
  slug: open-wakatime-user-agents-api
- collection_type: open
  name: WakaTime Commits Users API
  slug: open-wakatime-users-api
common:
- group: other
  href: https://artifacts.apis.io/wakatime/vendors/wakatime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wakatime-vendors.yml
- group: design
  href: https://artifacts.apis.io/wakatime/rules/wakatime-rules.yml
  title: ''
  type: Spectral
  url: rules/wakatime-rules.yml
- group: design
  href: https://artifacts.apis.io/wakatime/rules/wakatime-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wakatime-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/wakatime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wakatime/data-model/wakatime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wakatime-data-model.yml
- group: build
  href: https://artifacts.apis.io/wakatime/cli/wakatime-cli.yml
  title: ''
  type: CLI
  url: cli/wakatime-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wakatime.com/legal/data-security
- group: auth
  title: ''
  type: Security
  url: https://wakatime.com/report-a-vulnerability
- group: design
  href: https://artifacts.apis.io/wakatime/conformance/wakatime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wakatime-conformance.yml
- group: other
  href: https://artifacts.apis.io/wakatime/overlays/wakatime-commits-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wakatime-commits-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wakatime/llms/wakatime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wakatime-llms.txt
- group: auth
  href: https://artifacts.apis.io/wakatime/well-known/wakatime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wakatime-security.txt
- group: agent
  href: https://artifacts.apis.io/wakatime/well-known/wakatime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wakatime-well-known.yml
- group: other
  href: https://artifacts.apis.io/wakatime/hosts/wakatime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wakatime-hosts.yml
- group: build
  href: https://artifacts.apis.io/wakatime/integrations/wakatime-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wakatime-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/wakatime/packages/wakatime-packages.yml
  title: ''
  type: Packages
  url: packages/wakatime-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wakatime.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.toggl.com/quickstart-for-guests
- group: agent
  href: https://artifacts.apis.io/wakatime/agentic-access/wakatime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wakatime-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wakatime/security/wakatime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wakatime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wakatime/security/wakatime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wakatime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wakatime/security/wakatime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakatime-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wakatime/authentication/wakatime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wakatime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wakatime/scopes/wakatime-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wakatime-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wakatime/overview
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-daily-activity-audit-workflow.yml
  title: WakaTime Daily Activity Audit
  type: Arazzo
  url: arazzo/wakatime-daily-activity-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-data-dump-export-workflow.yml
  title: WakaTime Data Dump Export
  type: Arazzo
  url: arazzo/wakatime-data-dump-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-goals-review-workflow.yml
  title: WakaTime Goals Review
  type: Arazzo
  url: arazzo/wakatime-goals-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-leaderboard-to-user-workflow.yml
  title: WakaTime Leaderboard To User
  type: Arazzo
  url: arazzo/wakatime-leaderboard-to-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-private-leaderboard-rankings-workflow.yml
  title: WakaTime Private Leaderboard Rankings
  type: Arazzo
  url: arazzo/wakatime-private-leaderboard-rankings-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-project-deep-dive-workflow.yml
  title: WakaTime Project Deep Dive
  type: Arazzo
  url: arazzo/wakatime-project-deep-dive-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-send-heartbeat-and-verify-workflow.yml
  title: WakaTime Send Heartbeat And Verify
  type: Arazzo
  url: arazzo/wakatime-send-heartbeat-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-stats-range-comparison-workflow.yml
  title: WakaTime Stats Range Comparison
  type: Arazzo
  url: arazzo/wakatime-stats-range-comparison-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-summaries-to-durations-workflow.yml
  title: WakaTime Summaries To Durations Drilldown
  type: Arazzo
  url: arazzo/wakatime-summaries-to-durations-workflow.yml
- group: design
  href: https://artifacts.apis.io/wakatime/arazzo/wakatime-user-profile-overview-workflow.yml
  title: WakaTime User Profile Overview
  type: Arazzo
  url: arazzo/wakatime-user-profile-overview-workflow.yml
- group: commercial
  href: https://artifacts.apis.io/wakatime/plans/wakatime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wakatime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wakatime/rate-limits/wakatime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wakatime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wakatime/finops/wakatime-finops.yml
  title: ''
  type: FinOps
  url: finops/wakatime-finops.yml
- group: design
  href: https://artifacts.apis.io/wakatime/vocabulary/wakatime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wakatime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wakatime/rules/wakatime-rules.yml
  title: ''
  type: SpectralRules
  url: rules/wakatime-rules.yml
- group: design
  href: https://artifacts.apis.io/wakatime/json-ld/wakatime-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/wakatime-context.jsonld
- group: build
  href: https://artifacts.apis.io/wakatime/examples/
  title: ''
  type: Examples
  url: examples/
- group: company
  title: ''
  type: Website
  url: https://wakatime.com
- group: docs
  title: ''
  type: Documentation
  url: https://wakatime.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://wakatime.com/developers
- group: start
  title: ''
  type: Signup
  url: https://wakatime.com/signup
- group: start
  title: ''
  type: Login
  url: https://wakatime.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://wakatime.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wakatime.com/blog
- group: company
  title: ''
  type: BlogContent
  url: https://github.com/wakatime/wakatime-blog
- group: operate
  title: ''
  type: StatusRepo
  url: https://github.com/wakatime/statuspage
- group: operate
  title: ''
  type: Support
  url: https://wakatime.com/help
- group: operate
  title: ''
  type: ContactSupport
  url: https://wakatime.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wakatime.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wakatime.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://github.com/wakatime/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wakatime
- group: company
  title: ''
  type: TwitterAccount
  url: https://twitter.com/wakatime
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  title: ''
  type: Leaderboards
  url: https://wakatime.com/leaders
- group: other
  title: ''
  type: Embeddable
  url: https://wakatime.com/share
- group: build
  title: ''
  type: Integrations
  url: https://wakatime.com/integrations
- group: build
  title: wakatime-cli (Go, shared by all editor plugins)
  type: CLI
  url: https://github.com/wakatime/wakatime-cli
- group: build
  title: wakatime (Python wrapper for wakatime-cli)
  type: CLI
  url: https://pypi.org/project/wakatime/
- group: build
  title: WakaTime CLI Homebrew Tap
  type: Tools
  url: https://github.com/wakatime/homebrew-tap
- group: build
  title: wakadump (CLI data dump converter)
  type: Tools
  url: https://github.com/wakatime/wakadump
- group: build
  title: WakaQ (Python background job queue used internally by WakaTime)
  type: Tools
  url: https://github.com/wakatime/wakaq
- group: build
  title: WakaQ TypeScript (TypeScript port of WakaQ)
  type: Tools
  url: https://github.com/wakatime/wakaq-ts
- group: build
  title: Crackboard.dev (daily productivity leaderboard built on WakaTime)
  type: Tools
  url: https://github.com/wakatime/crackboard.dev
- group: build
  title: wakatime.io documentation site
  type: Tools
  url: https://github.com/wakatime/wakatime.io
- group: build
  title: Visual Studio Code Plugin
  type: Plugin
  url: https://github.com/wakatime/vscode-wakatime
- group: build
  title: JetBrains IDEs Plugin (IntelliJ, PyCharm, RubyMine, PhpStorm, GoLand, Rider, WebStorm, AppCode, AndroidStudio)
  type: Plugin
  url: https://github.com/wakatime/jetbrains-wakatime
- group: build
  title: Vim Plugin
  type: Plugin
  url: https://github.com/wakatime/vim-wakatime
- group: build
  title: Neovim/Vim Plugin (vim-wakatime)
  type: Plugin
  url: https://github.com/wakatime/vim-wakatime
- group: build
  title: Emacs Plugin (wakatime-mode)
  type: Plugin
  url: https://github.com/wakatime/wakatime-mode
- group: build
  title: Sublime Text Plugin
  type: Plugin
  url: https://github.com/wakatime/sublime-wakatime
- group: build
  title: Atom Plugin
  type: Plugin
  url: https://github.com/wakatime/atom-wakatime
- group: build
  title: Xcode Plugin
  type: Plugin
  url: https://github.com/wakatime/xcode-wakatime
- group: build
  title: Visual Studio Plugin
  type: Plugin
  url: https://github.com/wakatime/visualstudio-wakatime
- group: build
  title: Eclipse Plugin
  type: Plugin
  url: https://github.com/wakatime/eclipse-wakatime
- group: build
  title: NetBeans Plugin
  type: Plugin
  url: https://github.com/wakatime/netbeans-wakatime
- group: build
  title: Zed Plugin
  type: Plugin
  url: https://github.com/wakatime/zed-wakatime
- group: build
  title: Notepad++ Plugin
  type: Plugin
  url: https://github.com/wakatime/notepadpp-wakatime
- group: build
  title: Brackets Plugin
  type: Plugin
  url: https://github.com/wakatime/brackets-wakatime
- group: build
  title: TextMate Plugin
  type: Plugin
  url: https://github.com/wakatime/textmate-wakatime
- group: build
  title: Komodo Plugin
  type: Plugin
  url: https://github.com/wakatime/komodo-wakatime
- group: build
  title: Geany Plugin
  type: Plugin
  url: https://github.com/wakatime/geany-wakatime
- group: build
  title: Gedit Plugin
  type: Plugin
  url: https://github.com/wakatime/gedit-wakatime
- group: build
  title: Kate Plugin
  type: Plugin
  url: https://github.com/wakatime/kate-wakatime
- group: build
  title: Nova Plugin
  type: Plugin
  url: https://github.com/wakatime/WakaTime.novaextension
- group: build
  title: Micro Plugin
  type: Plugin
  url: https://github.com/wakatime/micro-wakatime
- group: build
  title: Kakoune Plugin
  type: Plugin
  url: https://github.com/wakatime/kakoune-wakatime
- group: build
  title: SQL Server Management Studio (SSMS) Plugin
  type: Plugin
  url: https://github.com/wakatime/ssms-wakatime
- group: build
  title: Office Add-ins Plugin
  type: Plugin
  url: https://github.com/wakatime/office-wakatime
- group: build
  title: Delphi Plugin
  type: Plugin
  url: https://github.com/wakatime/delphi-wakatime
- group: build
  title: Coda Plugin
  type: Plugin
  url: https://github.com/wakatime/coda-wakatime
- group: build
  title: Cloud9 Plugin
  type: Plugin
  url: https://github.com/wakatime/c9-wakatime
- group: build
  title: Wing IDE Plugin
  type: Plugin
  url: https://github.com/wakatime/wing-wakatime
- group: build
  title: SlickEdit Plugin
  type: Plugin
  url: https://github.com/wakatime/se_wakatime
- group: build
  title: IDA Pro Plugin
  type: Plugin
  url: https://github.com/wakatime/ida-wakatime-py
- group: build
  title: Eric IDE Plugin
  type: Plugin
  url: https://github.com/wakatime/eric6-wakatime
- group: build
  title: macOS System Tray (tracks Xcode, Figma, Postman, etc.)
  type: Plugin
  url: https://github.com/wakatime/macos-wakatime
- group: build
  title: Windows & Linux Desktop System Tray
  type: Plugin
  url: https://github.com/wakatime/desktop-wakatime
- group: build
  title: Chrome / browser extension
  type: Plugin
  url: https://github.com/wakatime/browser-wakatime
- group: build
  title: Figma Plugin
  type: Plugin
  url: https://github.com/wakatime/figma-wakatime
- group: build
  title: Sketch Plugin
  type: Plugin
  url: https://github.com/wakatime/sketch-wakatime
- group: build
  title: Adobe XD Plugin
  type: Plugin
  url: https://github.com/wakatime/adobe-xd-wakatime
- group: build
  title: Blender Plugin
  type: Plugin
  url: https://github.com/wakatime/blender-wakatime
- group: build
  title: Godot Plugin
  type: Plugin
  url: https://github.com/wakatime/godot-wakatime
- group: build
  title: Unity Plugin
  type: Plugin
  url: https://github.com/wakatime/wakatime-unity
- group: build
  title: Roblox Studio Plugin
  type: Plugin
  url: https://github.com/wakatime/roblox-studio-wakatime
- group: build
  title: Obsidian Plugin
  type: Plugin
  url: https://github.com/wakatime/obsidian-wakatime
- group: build
  title: JupyterLab Plugin
  type: Plugin
  url: https://github.com/wakatime/jupyterlab-wakatime
- group: build
  title: Zotero Plugin
  type: Plugin
  url: https://github.com/wakatime/zotero-wakatime
- group: build
  title: Discord BetterDiscord Plugin
  type: Plugin
  url: https://github.com/wakatime/discord-wakatime
- group: build
  title: Discord Vencord Plugin
  type: Plugin
  url: https://github.com/wakatime/vencord-wakatime
- group: build
  title: Python REPL Plugin (repl-python-wakatime)
  type: Plugin
  url: https://github.com/wakatime/repl-python-wakatime
- group: build
  title: Processing 3 Plugin
  type: Plugin
  url: https://github.com/wakatime/processing-wakatime
- group: build
  title: TeXstudio Plugin
  type: Plugin
  url: https://github.com/wakatime/texstudio-wakatime
- group: build
  title: ReclassEx Plugin
  type: Plugin
  url: https://github.com/wakatime/reclassex-wakatime
- group: build
  title: Codex Plugin
  type: Plugin
  url: https://github.com/wakatime/codex-wakatime
- group: build
  title: Claude Code Plugin (track Claude Code AI coding time)
  type: Plugin
  url: https://github.com/wakatime/claude-code-wakatime
- group: build
  title: Camunda Modeler Plugin
  type: Plugin
  url: https://github.com/wakatime/camunda-modeler-wakatime-plugin
- group: build
  title: WakaTime Mobile (dashboard viewer)
  type: Tools
  url: https://github.com/wakatime/wakatime-mobile
- group: build
  title: WakaTime + Slack chat relay demo
  type: Integrations
  url: https://github.com/wakatime/slack-demo-chat
- group: other
  title: Wakapi (self-hosted WakaTime-compatible backend)
  type: SimilarAPIs
  url: https://github.com/muety/wakapi
- group: other
  title: Code::Stats
  type: SimilarAPIs
  url: https://codestats.net/
- group: other
  title: Toggl Track
  type: SimilarAPIs
  url: https://toggl.com/track/
- group: build
  title: MCP Server (geeknees, Node.js, third-party)
  type: Tools
  url: https://github.com/geeknees/wakatime-mcp
- group: build
  title: MCP Server (geeknees Ruby implementation, third-party)
  type: Tools
  url: https://github.com/geeknees/wakatime-mcp-rb
- group: build
  title: MCP Server (dpshde, third-party)
  type: Tools
  url: https://github.com/dpshde/wakatime-mcp
- group: build
  title: MCP Server (pipeworx-io, third-party)
  type: Tools
  url: https://github.com/pipeworx-io/mcp-wakatime
- group: commercial
  href: https://artifacts.apis.io/wakatime/terms/wakatime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wakatime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wakatime/privacy/wakatime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wakatime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wakatime/compliance/wakatime-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wakatime-compliance.yml
- group: other
  href: https://artifacts.apis.io/wakatime/eligibility/wakatime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wakatime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wakatime/ai-preferences/wakatime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wakatime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wakatime/data-license/wakatime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wakatime-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: Documentation is served as a JavaScript‑rendered site (docs.toggl.com) with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.toggl.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: WakaTime is an automated time-tracking and productivity analytics service for software developers. IDE plugins (VS Code, JetBrains, Vim, Emacs, Sublime, Xcode, Visual Studio, Eclipse, and many more) send heartbeats describing the file, project, language, branch, and editor a developer is working in, and the WakaTime API v1 aggregates that data into dashboards, summaries, stats, goals, leaderboards, and team/organization dashboards. WakaTime also offers private leaderboards, code-time-on-commit enrichment for GitHub/GitLab/Bitbucket, embeddable charts, and a full data export.
examples:
- key_count: 2
  name: WakaTime Create Heartbeat Example
  slug: wakatime-create-heartbeat-example
- key_count: 2
  name: WakaTime Get Stats Last 7 Days Example
  slug: wakatime-get-stats-last-7-days-example
- key_count: 2
  name: WakaTime List Leaders Example
  slug: wakatime-list-leaders-example
- key_count: 2
  name: WakaTime List Summaries Example
  slug: wakatime-list-summaries-example
finops:
- has_sources: true
  method: derived
  name: WakaTime Finops
  primary_unit: developer
  service_category: ''
  slug: wakatime-finops
  template: false
image: https://wakatime.com/static/img/wakatime.svg
json_schemas:
- name: AllTimeSinceToday
  property_count: 7
  slug: wakatime-all-time-since-today
- name: Commit
  property_count: 23
  slug: wakatime-commit
- name: CustomRuleInput
  property_count: 4
  slug: wakatime-custom-rule-input
- name: CustomRule
  property_count: 6
  slug: wakatime-custom-rule
- name: DataDump
  property_count: 10
  slug: wakatime-data-dump
- name: Duration
  property_count: 10
  slug: wakatime-duration
- name: ExternalDurationInput
  property_count: 10
  slug: wakatime-external-duration-input
- name: ExternalDuration
  property_count: 14
  slug: wakatime-external-duration
- name: Goal
  property_count: 22
  slug: wakatime-goal
- name: Heartbeat
  property_count: 21
  slug: wakatime-heartbeat
- name: Project
  property_count: 12
  slug: wakatime-project
- name: Stats
  property_count: 31
  slug: wakatime-stats
- name: SummaryDay
  property_count: 11
  slug: wakatime-summary
- name: User
  property_count: 27
  slug: wakatime-user
json_structures:
- name: WakaTime Heartbeat Structure
  property_count: 21
  slug: wakatime-heartbeat-structure
jsonld:
- class_count: 0
  name: Wakatime Context
  property_count: 69
  slug: wakatime-context
layout: provider
modified: '2026-05-30'
name: WakaTime
nav: Providers
network: true
overview: 'WakaTime is listed with 20 APIs on the [APIs.io](https://apis.io/) network, including Commits API, Custom Rules API, Data Dumps API, and 17 more. Tagged areas include Developer Productivity, Developer Tools, Time Tracking, Coding Analytics, and Leaderboards.


  The WakaTime catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WakaTime''s developer surface includes CLI, getting-started guide, authentication, code examples, documentation, API reference, signup flow, and 131 more developer resources.'
plans:
- name: WakaTime Plans Pricing
  plan_count: 9
  slug: wakatime-plans-pricing
- name: WakaTime Price Estimates
  plan_count: 0
  slug: wakatime-price-estimates
random_paper: 11
rate_limits:
- limit_count: 5
  name: WakaTime Rate Limits
  slug: wakatime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WakaTime — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wakatime-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: WakaTime API Rules
  rule_count: 51
  severity_counts:
    error: 18
    hint: 0
    info: 7
    warn: 26
  slug: wakatime-rules
scopes:
- name: WakaTime Scopes
  scope_count: 8
  slug: wakatime-scopes
  summary_line: 8 scopes · authorizationCode/implicit
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.76
  coverage:
    artifact_dirs: 49
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 28.6
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 35.7
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 21
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wakatime/wakatime-2026-06-20T201207.png
security:
- kind: authentication
  name: WakaTime Authentication
  slug: wakatime-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: WakaTime Domain Security
  slug: wakatime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WakaTime Vulnerability Disclosure
  slug: wakatime-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: WakaTime Trust Center
  slug: wakatime-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: wakatime-data-dumps-manage
  slug: wakatime-data-dumps-manage
  url: https://artifacts.apis.io/wakatime/skills/wakatime-data-dumps-manage.md
- name: wakatime-external-durations-create-and-list
  slug: wakatime-external-durations-create-and-list
  url: https://artifacts.apis.io/wakatime/skills/wakatime-external-durations-create-and-list.md
slug: wakatime
tags:
- Developer Productivity
- Developer Tools
- Time Tracking
- Coding Analytics
- Leaderboards
- IDE Plugins
- Open Source
- Public APIs
website: https://wakatime.com
---
