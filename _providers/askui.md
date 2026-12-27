---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: AskUI Agentic Access
  operation_count: 46
  slug: askui-agentic-access
  summary_line: 46 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The access-tokens API from AskUI — 6 operation(s) for access-tokens.
  name: AskUI Access Tokens API
  phrasing_intents:
  - id: create_access_token_api_v1_access_tokens_post
    intent: Create a global access token
    question: How do I generate a new global access token for my account?
  - id: list_access_tokens_api_v1_access_tokens_get
    intent: List global access tokens
    question: Which global access tokens exist across all workspaces?
  - id: delete_access_token_api_v1_access_tokens__token_id__delete
    intent: Delete a global access token
    question: How do I revoke a global access token I no longer need?
  - id: lookup_access_token_api_v1_access_tokens_lookup_post
    intent: Look up a global access token ID
    question: How do I get the stable ID of a global access token I only have the value for?
  - id: create_access_token_api_v1_workspaces__workspace_id__access_tokens_post
    intent: Create an access token in a workspace
    question: How do I create an access token scoped to one workspace?
  - id: list_access_tokens_api_v1_workspaces__workspace_id__access_tokens_get
    intent: List a workspace's access tokens
    question: Which access tokens belong to one workspace?
  - id: delete_access_token_api_v1_workspaces__workspace_id__access_tokens__token_id__delete
    intent: Delete an access token from a workspace
    question: How do I delete an access token from a specific workspace?
  - id: lookup_workspace_access_token_api_v1_workspaces__workspace_id__access_tokens_lookup_post
    intent: Look up a workspace access token ID
    question: How do I find the access_token_id of a workspace-level access token?
  phrasing_ops: 8
  slug: askui-access-tokens-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The agent-executions API from AskUI — 2 operation(s) for agent-executions.
  name: AskUI Agent Executions API
  phrasing_intents:
  - id: create_agent_execution_api_v1_agent_executions_post
    intent: Run an agent on files
    question: How do I run an agent on a PDF or email?
  - id: list_agent_executions_api_v1_agent_executions_get
    intent: List agent executions
    question: Which agent executions ran on a given agent?
  - id: update_agent_execution_api_v1_agent_executions__agent_execution_id__patch
    intent: Update an agent execution
    question: Can I change the state of an agent execution after it starts?
  phrasing_ops: 3
  slug: askui-agent-executions-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The agents API from AskUI — 3 operation(s) for agents.
  name: AskUI Agents API
  phrasing_intents:
  - id: list_agents_api_v1_agents_get
    intent: List agents in a workspace
    question: Which agents exist in my workspace?
  - id: create_agent_api_v1_agents_post
    intent: Create an agent from a template
    question: How do I create an agent that extracts data from uploaded documents?
  - id: update_agent_api_v1_agents__agent_id__patch
    intent: Update an agent
    question: Can I rename an existing agent?
  - id: list_agent_templates_api_v1_agents_templates_get
    intent: List agent templates
    question: What agent templates are available to create from?
  phrasing_ops: 4
  slug: askui-agents-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The analytics API from AskUI — 1 operation(s) for analytics.
  name: AskUI Analytics API
  phrasing_intents:
  - id: identify_api_v1_analytics_identify_post
    intent: Send user traits to analytics
    question: How do I send user traits to AskUI analytics?
  phrasing_ops: 1
  slug: askui-analytics-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The auth API from AskUI — 2 operation(s) for auth.
  name: AskUI Auth API
  phrasing_intents:
  - id: send_verification_email_api_v1_auth_verification_email_post
    intent: Send a verification email to a user
    question: How do I send a verification email to a user who hasn't confirmed their email yet?
  - id: get_job_status_api_v1_auth_jobs__job_id__get
    intent: Check the status of an email verification job
    question: Has the verification email job I started finished?
  phrasing_ops: 2
  slug: askui-auth-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The billing API from AskUI — 4 operation(s) for billing.
  name: AskUI Billing API
  phrasing_intents:
  - id: create_customer_portal_session_api_v1_workspaces__workspace_id__billing_customer_portal_session_post
    intent: Open the billing portal for a workspace
    question: How does a workspace owner open the Stripe billing portal to manage their subscription?
  - id: get_workspace_subscription_api_v1_workspaces__workspace_id__billing_subscription_get
    intent: Get a workspace's subscription details
    question: What subscription plan is my workspace on?
  - id: list_prices_api_v1_workspaces__workspace_id__billing_prices_get
    intent: List subscription prices for a workspace
    question: Which subscription plans can a workspace buy?
  - id: create_checkout_session_api_v1_workspaces__workspace_id__billing_checkout_post
    intent: Start a checkout session for a trial workspace
    question: How does a trial workspace buy a subscription plan?
  phrasing_ops: 4
  slug: askui-billing-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The dashboard API from AskUI — 1 operation(s) for dashboard.
  name: AskUI Dashboard API
  phrasing_intents:
  - id: aggregate_usage_events_api_v1_dashboard_usage_get
    intent: List usage events for workspaces
    question: How do I see usage events for a workspace over a date range?
  phrasing_ops: 1
  slug: askui-dashboard-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The files API from AskUI — 3 operation(s) for files.
  name: AskUI Files API
  phrasing_intents:
  - id: list_files_api_v1_files_get
    intent: List files in a workspace
    question: How do I list the files in one AskUI workspace?
  - id: upload_file_api_v1_files__file_path__put
    intent: Upload a file to a workspace
    question: How do I upload a file into a workspace?
  - id: delete_file_api_v1_files__file_path__delete
    intent: Delete a file
    question: How do I delete a single file by its path?
  - id: set_signed_cookies_api_v1_files_signed_cookies_post
    intent: Set signed cookies for file access
    question: How do I get signed cookies to read files across workspaces?
  phrasing_ops: 4
  slug: askui-files-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The invites API from AskUI — 3 operation(s) for invites.
  name: AskUI Invites API
  phrasing_intents:
  - id: list_user_invites_api_v1_invites_get
    intent: List my pending invites
    question: Which workspace invites have I been sent?
  - id: create_invite_api_v1_workspaces__workspace_id__invites_post
    intent: Invite someone to a workspace
    question: How do I invite a teammate to a workspace?
  - id: list_invites_api_v1_workspaces__workspace_id__invites_get
    intent: List invites sent to a workspace
    question: Who has been invited to my workspace?
  - id: process_invite_api_v1_workspaces__workspace_id__invites__invitation_id__put
    intent: Accept or decline a workspace invite
    question: How do I accept an invite to a workspace?
  - id: revoke_invite_api_v1_workspaces__workspace_id__invites__invitation_id__delete
    intent: Revoke a workspace invite
    question: How do I withdraw an invitation I sent?
  phrasing_ops: 5
  slug: askui-invites-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The runner-jobs API from AskUI — 3 operation(s) for runner-jobs.
  name: AskUI Runner Jobs API
  phrasing_intents:
  - id: lease_api_v1_runner_jobs_lease_post
    intent: Lease a runner job
    question: How do I lease a runner job for a workspace?
  - id: ping_api_v1_runner_jobs_ping_post
    intent: Ping a runner job
    question: How do I ping a runner job to acknowledge it?
  - id: complete_api_v1_runner_jobs_complete_post
    intent: Complete a runner job
    question: How do I mark a runner job as complete?
  phrasing_ops: 3
  slug: askui-runner-jobs-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The runs API from AskUI — 1 operation(s) for runs.
  name: AskUI Runs API
  phrasing_intents:
  - id: list_runs_api_v1_workspaces__workspace_id__runs_get
    intent: List runs in a workspace
    question: What runs have been executed in my workspace?
  phrasing_ops: 1
  slug: askui-runs-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The schedules API from AskUI — 2 operation(s) for schedules.
  name: AskUI Schedules API
  phrasing_intents:
  - id: suspend_schedule_api_v1_workspaces__workspace_id__schedules__schedule_id__suspend_post
    intent: Suspend a schedule
    question: How do I pause a schedule so it stops running?
  - id: create_schedule_api_v1_workspaces__workspace_id__schedules_post
    intent: Create a recurring schedule
    question: How do I schedule workflows to run on a cron schedule?
  phrasing_ops: 2
  slug: askui-schedules-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The tools API from AskUI — 1 operation(s) for tools.
  name: AskUI Tools API
  phrasing_intents:
  - id: extract_data_api_v1_tools_extract_data_post
    intent: Extract data from files into a schema
    question: How do I pull structured data out of my files with AskUI?
  phrasing_ops: 1
  slug: askui-tools-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The workspace-memberships API from AskUI — 3 operation(s) for workspace-memberships.
  name: AskUI Workspace Memberships API
  phrasing_intents:
  - id: list_workspace_membership_api_v1_users__user_id__workspace_memberships_get
    intent: List one user's workspace memberships
    question: Which workspaces is a particular user a member of?
  - id: create_workspace_membership_api_v1_workspace_memberships_post
    intent: Add a user to a workspace
    question: How do I invite a user to a workspace?
  - id: list_workspace_memberships_api_v1_workspace_memberships_get
    intent: List workspace memberships
    question: Who are the members of a specific workspace?
  - id: delete_workspace_membership_api_v1_workspace_memberships__workspace_membership_id__delete
    intent: Remove a user from a workspace
    question: How do I remove someone from a workspace?
  phrasing_ops: 4
  slug: askui-workspace-memberships-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The workspaces API from AskUI — 2 operation(s) for workspaces.
  name: AskUI Workspaces API
  phrasing_intents:
  - id: create_workspace_api_v1_workspaces_post
    intent: Create a workspace
    question: How do I create a new workspace for my team?
  - id: update_workspace_name_api_v1_workspaces__workspace_id__patch
    intent: Rename a workspace
    question: How do I rename an existing workspace?
  - id: delete_workspace_api_v1_workspaces__workspace_id__delete
    intent: Delete a workspace
    question: How do I delete a workspace?
  phrasing_ops: 3
  slug: askui-workspaces-api
artifact_total: 39
collections:
- collection_type: open
  name: AskUI Workspaces access-tokens API
  slug: open-askui-access-tokens-api
- collection_type: open
  name: AskUI Workspaces access-tokens agent-executions API
  slug: open-askui-agent-executions-api
- collection_type: open
  name: AskUI Workspaces access-tokens agents API
  slug: open-askui-agents-api
- collection_type: open
  name: AskUI Workspaces access-tokens analytics API
  slug: open-askui-analytics-api
- collection_type: open
  name: AskUI Workspaces access-tokens auth API
  slug: open-askui-auth-api
- collection_type: open
  name: AskUI Workspaces access-tokens billing API
  slug: open-askui-billing-api
- collection_type: open
  name: AskUI Workspaces access-tokens dashboard API
  slug: open-askui-dashboard-api
- collection_type: open
  name: AskUI Workspaces access-tokens files API
  slug: open-askui-files-api
- collection_type: open
  name: AskUI Workspaces access-tokens invites API
  slug: open-askui-invites-api
- collection_type: open
  name: AskUI Workspaces access-tokens runner-jobs API
  slug: open-askui-runner-jobs-api
- collection_type: open
  name: AskUI Workspaces access-tokens runs API
  slug: open-askui-runs-api
- collection_type: open
  name: AskUI Workspaces access-tokens schedules API
  slug: open-askui-schedules-api
- collection_type: open
  name: AskUI Workspaces access-tokens tools API
  slug: open-askui-tools-api
- collection_type: open
  name: AskUI Workspaces access-tokens workspace-memberships API
  slug: open-askui-workspace-memberships-api
- collection_type: open
  name: AskUI access-tokens workspaces API
  slug: open-askui-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/askui/plans/askui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askui-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.askui.com/blog/index.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.askui.com/rss.xml
- group: other
  href: https://artifacts.apis.io/askui/capabilities/askui-capability-edges.yml
  title: AskUI Business Capability Map
  type: CapabilityMap
  url: capabilities/askui-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/askui/privacy/askui-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askui-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askui/compliance/askui-compliance.yml
  title: ''
  type: Attestations
  url: compliance/askui-compliance.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.askui.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.askui.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.askui.com/04-reference/07-workspace-service
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.askui.com/01-tutorials/tutorials-overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.askui.com/01-tutorials/01-your-first-agent
- group: operate
  title: ''
  type: Support
  url: mailto:support@askui.com
- group: company
  title: ''
  type: Blog
  url: https://www.askui.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/askui
- group: start
  title: ''
  type: SignUp
  url: https://hub.askui.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askui.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askui.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/askui/packages/askui-packages.yml
  title: ''
  type: Packages
  url: packages/askui-packages.yml
- group: build
  href: https://artifacts.apis.io/askui/packages/askui-packages.yml
  title: ''
  type: SDKs
  url: packages/askui-packages.yml
- group: build
  href: https://artifacts.apis.io/askui/cli/askui-cli.yml
  title: ''
  type: CLI
  url: cli/askui-cli.yml
- group: agent
  href: https://artifacts.apis.io/askui/mcp/askui-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/askui-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askui/llms/askui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askui-llms.txt
- group: agent
  href: https://artifacts.apis.io/askui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/askui/agentic-access/askui-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askui-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/askui/authentication/askui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askui-authentication.yml
- group: design
  href: https://artifacts.apis.io/askui/errors/askui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askui/conventions/askui-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askui-conventions.yml
- group: design
  href: https://artifacts.apis.io/askui/data-model/askui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askui-data-model.yml
- group: design
  href: https://artifacts.apis.io/askui/conformance/askui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askui-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.askui.com
- group: other
  href: https://artifacts.apis.io/askui/overlays/askui-workspace-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/askui-workspace-service-overlay.yaml
- group: design
  href: https://artifacts.apis.io/askui/lifecycle/askui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/askui-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.askui.com
- group: operate
  href: https://artifacts.apis.io/askui/changelog/askui-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askui-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.askui.com/05-additional-resources/release-notes/01-askui-suite
- group: auth
  href: https://artifacts.apis.io/askui/security/askui-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/askui-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/askui/security/askui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askui-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.askui.com
created: '2026-07-17'
description: AskUI is a German (Karlsruhe-based) company building agentic test automation and computer-use agents for any interface. Its vision agents observe the screen, reason, and act — clicking, typing, and extracting data without DOM queries or brittle UI selectors — across Windows, macOS, Linux, Android, iOS, and embedded/HMI systems. The platform ships a Python Vision Agent SDK, a TypeScript SDK, the AskUI Suite (AgentOS runtime + AskUI Development Environment PowerShell CLI), and the AskUI Hub management console. Developers drive it programmatically through the AskUI Workspaces API — an OpenAPI 3.1 REST service for workspaces, agents, agent executions, access tokens, schedules, runs, files, usage, and billing. AskUI GmbH is ISO/IEC 27001:2022 certified and GDPR-aligned. Surfaced as a Seedcamp portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: AskUI Finops
  primary_unit: ''
  service_category: ''
  slug: askui-finops
  template: true
image: https://files.askui.com/assets/logo/askui-logo-primary.png
layout: provider
modified: '2026-10-06'
name: AskUI
nav: Providers
network: true
overview: 'AskUI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Access Tokens API, Agent Executions API, Agents API, and 12 more. Tagged areas include Company, Test Automation, UI Automation, AI Agents, and Computer Use.


  The AskUI catalog on APIs.io includes 1 Spectral governance ruleset.


  AskUI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, support, signup flow, and 31 more developer resources.'
plans:
- name: AskUI Plans Pricing
  plan_count: 3
  slug: askui-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: AskUI API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 7
  slug: askui-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/askui/askui-2026-07-25T201426.png
security:
- kind: authentication
  name: AskUI Authentication
  slug: askui-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AskUI Domain Security
  slug: askui-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AskUI Trust Center
  slug: askui-trust-center
  summary_line: ISO/IEC 27001:2022, GDPR
skill_count: 2
skills:
- name: Provision a workspace and mint an access token
  slug: askui-provision-workspace-and-token
  url: https://artifacts.apis.io/askui/skills/askui-provision-workspace-and-token.md
- name: Create an agent and run an execution
  slug: askui-run-agent-execution
  url: https://artifacts.apis.io/askui/skills/askui-run-agent-execution.md
slug: askui
tags:
- Company
- Test Automation
- UI Automation
- AI Agents
- Computer Use
- Vision Agent
- Quality Assurance
- Mobile Testing
- RPA
website: https://www.askui.com
---
