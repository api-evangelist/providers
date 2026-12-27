---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Browser Use Agentic Access
  operation_count: 78
  slug: browser-use-agentic-access
  summary_line: 78 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Browser Use's hosted remote Model Context Protocol server. An anonymous tools/list returns six real tools — browser_task, monitor_task, list_skills, execute_skill, get_cookies and list_browser_profile
  name: Browser Use MCP Server
  slug: browser-use-mcp
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Browsers API from Browser Use — 3 operation(s) for browsers.
  name: Browser Use Browsers API
  phrasing_intents:
  - id: list_browser_sessions_browsers_get
    intent: List my raw browser sessions
    question: Which standalone browser sessions have I started, and what state are they in?
  - id: create_browser_session_browsers_post
    intent: Start a new cloud browser session
    question: How do I spin up a remote cloud browser I can drive myself without an AI agent?
  - id: get_browser_session_browsers__session_id__get
    intent: Get a browser session's status and URLs
    question: How can I get the live view or CDP URL for a browser session I started?
  - id: update_browser_session_browsers__session_id__patch
    intent: Stop a browser session and refund unused time
    question: How do I shut down a cloud browser session I no longer need?
  - id: list_browser_session_downloads_browsers__session_id__downloads_get
    intent: List files a browser session downloaded
    question: What files did the cloud browser download during my session?
  phrasing_ops: 5
  slug: browser-use-browsers-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Profiles API from Browser Use — 2 operation(s) for profiles.
  name: Browser Use Profiles API
  phrasing_intents:
  - id: list_profiles_profiles_get
    intent: List or search browser profiles
    question: Which saved browser profiles do I have in my project?
  - id: create_profile_profiles_post
    intent: Create a browser profile to keep logins
    question: How do I keep an agent logged in to a site between tasks?
  - id: get_profile_profiles__profile_id__get
    intent: Get a browser profile's details
    question: What name and user ID are attached to a particular browser profile?
  - id: update_profile_profiles__profile_id__patch
    intent: Rename a profile or change its user ID
    question: Can I rename an existing browser profile?
  - id: delete_browser_profile_profiles__profile_id__delete
    intent: Permanently delete a browser profile
    question: How do I remove a saved browser profile and its stored login state?
  phrasing_ops: 5
  slug: browser-use-profiles-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Runs API from Browser Use — 6 operation(s) for runs.
  name: Browser Use Runs API
  phrasing_intents:
  - id: create_run_runs_post
    intent: Start an agent run on a task
    question: How do I start an agent run that works through a browser task for me?
  - id: list_runs_runs_get
    intent: List agent runs
    question: What agent runs have I started recently?
  - id: list_run_attachments_runs__run_id__attachments_get
    intent: List files attached to a run
    question: Which uploaded files were attached to an agent run?
  - id: get_run_runs__run_id__get
    intent: Get a run's full summary and result
    question: How do I get the full result and task text of a finished run?
  - id: get_run_status_runs__run_id__status_get
    intent: Poll a run's status
    question: What's the lightest way to poll whether a run has finished?
  - id: cancel_run_runs__run_id__cancel_post
    intent: Cancel an in-flight run
    question: How do I cancel an agent run so it stops billing my project?
  - id: get_run_events_runs__run_id__events_get
    intent: Read a run's event stream
    question: How can I follow the step-by-step events of an agent run?
  phrasing_ops: 7
  slug: browser-use-runs-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Sessions API from Browser Use — 8 operation(s) for sessions.
  name: Browser Use Sessions API
  phrasing_intents:
  - id: list_sessions_sessions_get
    intent: List AI agent sessions
    question: Which AI agent sessions are currently active in my project?
  - id: purge_session_sessions__session_id__purge_post
    intent: Purge all stored data for a session
    question: How do I immediately wipe screenshots, logs and files for a session on a zero-data-retention project?
  - id: get_session_sessions__session_id__get
    intent: Get an agent session's status and tasks
    question: What's the live URL and current status of my agent session?
  - id: update_session_sessions__session_id__patch
    intent: Stop a session via the update action
    question: Can I stop an agent session and all its running tasks by updating the session with an action?
  - id: delete_session_sessions__session_id__delete
    intent: Delete an agent session and its tasks
    question: How do I delete an agent session together with every task in it?
  - id: queue_session_message_sessions__session_id__queue_post
    intent: Send a follow-up message to a session
    question: How do I give an agent a follow-up instruction while it's still busy?
  - id: list_session_queue_sessions__session_id__queue_get
    intent: View a session's pending message queue
    question: Which of my follow-up messages are still waiting in a session's queue?
  - id: get_session_queue_message_sessions__session_id__queue__message_id__get
    intent: Check one queued message's status
    question: Has the follow-up message I queued been picked up by the agent yet?
  phrasing_ops: 9
  slug: browser-use-sessions-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Workspaces API from Browser Use — 5 operation(s) for workspaces.
  name: Browser Use Workspaces API
  phrasing_intents:
  - id: create_workspace_workspaces_post
    intent: Create a workspace for shared file storage
    question: How do I keep files available to the agent across multiple sessions?
  - id: upload_workspace_files_workspaces__workspace_id__files_upload_post
    intent: Get upload URLs for files in a workspace
    question: How do I upload several files into a workspace at once?
  - id: get_workspace_workspaces__workspace_id__get
    intent: Get a workspace's details
    question: What are the details of a specific workspace?
  - id: update_workspace_workspaces__workspace_id__patch
    intent: Rename a workspace
    question: Can I rename a workspace after creating it?
  - id: delete_workspace_workspaces__workspace_id__delete
    intent: Delete a workspace and all its files
    question: How do I delete a whole workspace including everything stored in it?
  - id: get_workspace_size_workspaces__workspace_id__size_get
    intent: Check a workspace's storage usage
    question: How much storage is a workspace using right now?
  - id: list_workspace_files_workspaces__workspace_id__files_get
    intent: List files in a workspace
    question: What files are stored in my workspace?
  - id: delete_workspace_file_workspaces__workspace_id__files_delete
    intent: Delete one file from a workspace
    question: How do I delete a single file from a workspace without removing the workspace?
  phrasing_ops: 8
  slug: browser-use-workspaces-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Extensions API from Browser Use — 2 operation(s) for extensions.
  name: Browser Use Extensions API
  phrasing_intents:
  - id: upload_extension_extensions_post
    intent: Upload a browser extension
    question: How do I upload a browser extension as a ZIP file?
  - id: list_extensions_extensions_get
    intent: List uploaded browser extensions
    question: Which browser extensions have I uploaded to this project?
  - id: get_extension_extensions__extension_id__get
    intent: Get an uploaded extension
    question: What details are stored for one of my uploaded extensions?
  - id: delete_extension_extensions__extension_id__delete
    intent: Delete an uploaded extension
    question: How do I permanently delete an extension I uploaded?
  phrasing_ops: 4
  slug: browser-use-extensions-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Integrations API from Browser Use — 5 operation(s) for integrations.
  name: Browser Use Integrations API
  phrasing_intents:
  - id: list_integrations_integrations_get
    intent: List integrations with connection status
    question: Which integrations are connected to my project?
  - id: list_categories_integrations_categories_get
    intent: List integration categories
    question: What categories are integrations grouped into?
  - id: authorize_integration_integrations__provider__authorize_post
    intent: Start connecting an integration
    question: How do I connect a new integration to my project?
  - id: get_connection_status_integrations__provider__status_get
    intent: Check if an integration is connected
    question: Has my project finished connecting to an integration?
  - id: disconnect_integration_integrations__provider__delete
    intent: Disconnect an integration
    question: How do I disconnect an integration from my project?
  phrasing_ops: 5
  slug: browser-use-integrations-api
- baseURL: https://api.browser-use.com/api/v4
  baseurl_source: declared
  description: The Wallets API from Browser Use — 2 operation(s) for wallets.
  name: Browser Use Wallets API
  phrasing_intents:
  - id: list_agentcard_wallets_agentcard_wallets_get
    intent: List AgentCard wallets
    question: Which AgentCard wallets does my project have?
  - id: get_stripe_link_status_stripe_link_get
    intent: Get the Stripe Link connection
    question: Is my project connected to Stripe Link?
  phrasing_ops: 2
  slug: browser-use-wallets-api
artifact_total: 23
asyncapis:
- description: ''
  name: Browser Use Webhooks
  slug: browser-use-webhooks
common:
- group: other
  href: https://artifacts.apis.io/browser-use/capabilities/browser-use-capability-edges.yml
  title: Browser Use Business Capability Map
  type: CapabilityMap
  url: capabilities/browser-use-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/browser-use/overlays/browser-use-api-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/browser-use-api-v4-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://browser-use.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://browser-use.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.browser-use.com
- group: docs
  title: ''
  type: APIReference
  url: https://browser-use.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.browser-use.com/cloud/quickstart
- group: operate
  title: ''
  type: Support
  url: https://link.browser-use.com/discord
- group: company
  title: ''
  type: Blog
  url: https://browser-use.com/posts
- group: company
  title: ''
  type: BlogRSS
  url: https://browser-use.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/browser-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/browser-use
- group: commercial
  title: ''
  type: Pricing
  url: https://browser-use.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.browser-use.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://browser-use.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://browser-use.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.browser-use.com
- group: build
  title: ''
  type: Integrations
  url: https://browser-use.com/marketplace
- group: operate
  href: https://artifacts.apis.io/browser-use/changelog/browser-use-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/browser-use-changelog.yml
- group: agent
  href: https://artifacts.apis.io/browser-use/llms/browser-use-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/browser-use-llms.txt
- group: other
  href: https://artifacts.apis.io/browser-use/a2a/browser-use-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/browser-use-a2a.yml
- group: agent
  href: https://artifacts.apis.io/browser-use/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/browser-use/mcp/browser-use-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/browser-use-mcp.yml
- group: build
  href: https://artifacts.apis.io/browser-use/mcp/browser-use-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/browser-use-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/browser-use/well-known/browser-use-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/browser-use-well-known.yml
- group: build
  href: https://artifacts.apis.io/browser-use/packages/browser-use-packages.yml
  title: ''
  type: Packages
  url: packages/browser-use-packages.yml
- group: build
  href: https://artifacts.apis.io/browser-use/packages/browser-use-packages.yml
  title: ''
  type: SDKs
  url: packages/browser-use-packages.yml
- group: build
  href: https://artifacts.apis.io/browser-use/cli/browser-use-cli.yml
  title: ''
  type: CLI
  url: cli/browser-use-cli.yml
- group: design
  href: https://artifacts.apis.io/browser-use/components/browser-use-components.yml
  title: ''
  type: Components
  url: components/browser-use-components.yml
- group: auth
  href: https://artifacts.apis.io/browser-use/authentication/browser-use-authentication.yml
  title: ''
  type: Authentication
  url: authentication/browser-use-authentication.yml
- group: auth
  href: https://artifacts.apis.io/browser-use/scopes/browser-use-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/browser-use-scopes.yml
- group: design
  href: https://artifacts.apis.io/browser-use/conventions/browser-use-conventions.yml
  title: ''
  type: Conventions
  url: conventions/browser-use-conventions.yml
- group: design
  href: https://artifacts.apis.io/browser-use/errors/browser-use-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/browser-use-problem-types.yml
- group: design
  href: https://artifacts.apis.io/browser-use/lifecycle/browser-use-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/browser-use-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/browser-use/conformance/browser-use-conformance.yml
  title: ''
  type: Conformance
  url: conformance/browser-use-conformance.yml
- group: auth
  href: https://artifacts.apis.io/browser-use/conformance/browser-use-conformance.yml
  title: ''
  type: Compliance
  url: conformance/browser-use-conformance.yml
- group: design
  href: https://artifacts.apis.io/browser-use/asyncapi/browser-use-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/browser-use-webhooks.yml
- group: design
  href: https://artifacts.apis.io/browser-use/data-model/browser-use-data-model.yml
  title: ''
  type: DataModel
  url: data-model/browser-use-data-model.yml
- group: operate
  href: https://artifacts.apis.io/browser-use/rate-limits/browser-use-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/browser-use-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/browser-use/plans/browser-use-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/browser-use-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/browser-use/finops/browser-use-finops.yml
  title: ''
  type: FinOps
  url: finops/browser-use-finops.yml
- group: agent
  href: https://artifacts.apis.io/browser-use/agentic-access/browser-use-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/browser-use-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/browser-use/security/browser-use-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browser-use-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/browser-use/terms/browser-use-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/browser-use-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/browser-use/privacy/browser-use-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/browser-use-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/browser-use/eligibility/browser-use-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/browser-use-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/browser-use/ai-preferences/browser-use-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/browser-use-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/browser-use/data-license/browser-use-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/browser-use-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browser-use
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browser-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/macos-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/desktop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/ui-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/video-use
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browsercode
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/open-duet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browser-harness-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/rl-env-use
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browser-harness-tui
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browser-use/browser-worlds-tinker-rl
created: '2026-03-27'
description: Browser Use makes websites accessible to AI agents. It ships two commercial products on one managed browser platform — Browser Use Agents, which take a natural-language goal and return completed web work, and Browser Infrastructure, which rents stealth cloud Chromium browsers over SDK, REST, or CDP to automation you already own. The public Cloud API is versioned (v4 for long-horizon agent runs, v3 for sessions and workspaces, v2 for low-cost step-based tasks), authenticates with an X-Browser-Use-API-Key header, and is complemented by an OAuth-protected remote MCP server, signed webhooks, an A2A agent card, a published agent skill, first-party Python and TypeScript SDKs, and a CLI. The open-source browser-use Python library is a separate developer tool with its own API.
finops:
- has_sources: true
  method: derived
  name: Browser Use Finops
  primary_unit: gb
  service_category: ''
  slug: browser-use-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/browser-use.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.browser-use.com requiring OAuth; 6 tools listed.
  name: Browser Use MCP Server
  slug: browser-use-mcp-yml
modified: '2026-08-29'
name: Browser Use
nav: Providers
network: true
overview: 'Browser Use publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Browsers API, Profiles API, Runs API, and 6 more. Tagged areas include AI Automation, Browser Automation, Web Agents, Web Scraping, and Agent Infrastructure.


  The Browser Use catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Browser Use''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 54 more developer resources.'
plans:
- name: Browser Use Plans Pricing
  plan_count: 8
  slug: browser-use-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 7
  name: Browser Use Rate Limits
  slug: browser-use-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Browser Use API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 10
  slug: browser-use-rules
scopes:
- name: Browser Use Scopes
  scope_count: 1
  slug: browser-use-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.65
  coverage:
    artifact_dirs: 47
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 68.4
    developer_ergonomics: 78.4
    discoverability: 75.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/browser-use/browser-use-2026-06-20T173722.png
security:
- kind: authentication
  name: Browser Use Authentication
  slug: browser-use-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Browser Use Domain Security
  slug: browser-use-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Browser
  slug: browser-use-browser
  url: https://artifacts.apis.io/browser-use/skills/browser-use-browser.md
- name: browser-use-continue-a-conversation
  slug: browser-use-continue-a-conversation
  url: https://artifacts.apis.io/browser-use/skills/browser-use-continue-a-conversation.md
- name: browser-use-rent-a-cloud-browser
  slug: browser-use-rent-a-cloud-browser
  url: https://artifacts.apis.io/browser-use/skills/browser-use-rent-a-cloud-browser.md
- name: browser-use-run-a-web-task
  slug: browser-use-run-a-web-task
  url: https://artifacts.apis.io/browser-use/skills/browser-use-run-a-web-task.md
slug: browser-use
tags:
- AI Automation
- Browser Automation
- Web Agents
- Web Scraping
- Agent Infrastructure
- MCP
- Cloud Browser
- A2A
website: https://browser-use.com
---
