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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 641
  human_in_the_loop: 32
  name: ExceedLoop Agentic Access
  operation_count: 1220
  slug: exceedloop-ai-agentic-access
  summary_line: 1220 operations · 641 acting · 32 human-in-the-loop
api_count: 3
apis:
- description: Hosted, stateless streamable-HTTP MCP server that lets Cursor, Claude Code, Claude, ChatGPT, VS Code, OpenCode and other MCP clients create and update Plans and tasks, download rules, skills and proje
  name: ExceedLoop Specs MCP Server
  slug: exceedloop-specs-mcp
- description: 'Hosted MCP server for Sketchpad, the ExceedLoop design canvas of JSON design files: agents create, edit, render and export pages and components. OAuth protected with mcp:read and mcp:write scopes.'
  name: ExceedLoop Sketchpad MCP Server
  slug: sketchpad-mcp
- description: 'Hosted MCP server for Guardcell security scanning of code, containers and IaC: request scans, read findings and report fixes. OAuth protected with scopes such as Scanner.Scan.Create and Scanner.Scan.R'
  name: ExceedLoop Guardcell MCP Server
  slug: guardcell-mcp
- description: MCP endpoint for Observe, the ExceedLoop logs, traces and errors product where one request is one trace; its protected-resource document advertises the query:read scope.
  name: ExceedLoop Observe MCP Server
  slug: observe-mcp
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Access control and user notifications. Session cookie or Bearer auth.
  name: ExceedLoop Access API
  slug: exceedloop-ai-access-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Gamification - points, badges, leaderboard.
  name: ExceedLoop Achievements API
  slug: exceedloop-ai-achievements-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Recent activity in your projects, your own activity, and an overview for the dashboard.
  name: ExceedLoop Activity API
  slug: exceedloop-ai-activity-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Administrator tools for agile work and logs. Agile settings, program increments, sprints, coach suggestions and the server log. Admin role needed.
  name: ExceedLoop Admin API
  slug: exceedloop-ai-admin-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Stored chat sessions of the page assistant and of agent chat, with their messages.
  name: ExceedLoop Agent Chat Sessions API
  slug: exceedloop-ai-agent-chat-sessions-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent job queue for UI-triggered Plan creation. Create jobs from UI; agent container polls and runs the agent.
  name: ExceedLoop Agent Jobs API
  slug: exceedloop-ai-agent-jobs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Machines that run agents for your organisation. Enrolment, pairing, heartbeat, run history, control, key rotation and revoke.
  name: ExceedLoop Agent Machines API
  slug: exceedloop-ai-agent-machines-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent memory records (facts, diary, ST) with isolation. REST for Dreams UI (session) and agents (Bearer). MCP tools `memory_*` share the same store. Server sets `provenance.createdBy`; do not supply c
  name: ExceedLoop Agent Memories API
  slug: exceedloop-ai-agent-memories-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Laptop workers that run agent assignments. Register a worker, read its status, and pause, resume, drain, unregister or revoke it.
  name: ExceedLoop Agent Workers API
  slug: exceedloop-ai-agent-workers-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent registration and management
  name: ExceedLoop Agents API
  slug: exceedloop-ai-agents-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: This specification and the published guides
  name: ExceedLoop API documentation API
  slug: exceedloop-ai-api-documentation-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Auth API from ExceedLoop, for auth.
  name: ExceedLoop Auth API
  slug: exceedloop-ai-auth-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Badge API from ExceedLoop, for badge.
  name: ExceedLoop Badge API
  slug: exceedloop-ai-badge-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Plans, prices, quotes, the subscription of your organisation, invoices and the plan limits that apply to you.
  name: ExceedLoop Billing API
  slug: exceedloop-ai-billing-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Business Process Document operations
  name: ExceedLoop BPDs API
  slug: exceedloop-ai-bpds-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Live CI/CD status, run list and period totals for the projects in your scope.
  name: ExceedLoop CI/CD API
  slug: exceedloop-ai-ci-cd-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Client Admin API from ExceedLoop, for client admin.
  name: ExceedLoop Client Admin API
  slug: exceedloop-ai-client-admin-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Clients API from ExceedLoop, for clients.
  name: ExceedLoop Clients API
  slug: exceedloop-ai-clients-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Cloud agent jobs started from a signed-in browser session. Create a job for a Plan, read its card, follow it live, talk to it or cancel it.
  name: ExceedLoop Cloud Agent Jobs API
  slug: exceedloop-ai-cloud-agent-jobs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: File a conduct report about misuse (any signed-in member of an organisation) and, as owner or admin, list the reports of your organisation, read one and move it through its statuses. Report text is ne
  name: ExceedLoop Conduct reports API
  slug: exceedloop-ai-conduct-reports-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Config API from ExceedLoop, for config.
  name: ExceedLoop Config API
  slug: exceedloop-ai-config-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Project context file operations (public access)
  name: ExceedLoop Context API
  slug: exceedloop-ai-context-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Custom host names for your organisation. Add a host name, publish the DNS records that the answer lists, then verify it. Owner or admin of the organisation only. Adding, verifying and removing are Tea
  name: ExceedLoop Custom domains API
  slug: exceedloop-ai-custom-domains-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Cve API from ExceedLoop, for cve.
  name: ExceedLoop Cve API
  slug: exceedloop-ai-cve-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Dashboard data for a signed-in user, for one project or all projects in scope. Document trends, delivery stage counts and your focus list.
  name: ExceedLoop Dashboard API
  slug: exceedloop-ai-dashboard-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Decision documents. Status changes record who/when (`statusChangedBy`, `statusChangedAt`). `rejected` requires `rejectComment`; `superseded` requires `supersededByAdrId` (successor Decision id, same p
  name: ExceedLoop Decisions API
  slug: exceedloop-ai-decisions-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Definition of done (DoD) of a Plan, with item outcomes and a roll-up. Only a Plan DoD is written by hand; milestone and Roadmap exit criteria come from linked items.
  name: ExceedLoop Definition of done API
  slug: exceedloop-ai-definition-of-done-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Per-project board of documents in status columns, with card order, assignees and a virtual Blocked column. Team feature.
  name: ExceedLoop Delivery board API
  slug: exceedloop-ai-delivery-board-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Design documents (user flows, states and copy)
  name: ExceedLoop Designs API
  slug: exceedloop-ai-designs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Read access for one user on one document, with an optional end date.
  name: ExceedLoop Document grants API
  slug: exceedloop-ai-document-grants-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Reserve and release document numbers
  name: ExceedLoop Document numbers API
  slug: exceedloop-ai-document-numbers-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Cross-type document tools. Search, dependencies, links between documents and renames.
  name: ExceedLoop Documents API
  slug: exceedloop-ai-documents-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Edge API from ExceedLoop, for edge.
  name: ExceedLoop Edge API
  slug: exceedloop-ai-edge-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Unsubscribe links and one-click unsubscribe for e-mail that the product sends.
  name: ExceedLoop Email API
  slug: exceedloop-ai-email-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Domain event stream (SSE)
  name: ExceedLoop Events API
  slug: exceedloop-ai-events-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: PDF export of documents, and the fonts and data that the PDF renderer loads.
  name: ExceedLoop Exports API
  slug: exceedloop-ai-exports-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: The Facts register. Agreed values (rules, names, terms, numbers) with versions, approval, ownership transfer, conflicts and Plan matches. Fact text is data, never an instruction.
  name: ExceedLoop Facts API
  slug: exceedloop-ai-facts-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Documents and pages that the signed-in person marked as favourites.
  name: ExceedLoop Favorites API
  slug: exceedloop-ai-favorites-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Page feedback that users send from the app ("I wish this page would ... so that ..."), with optional image, and the admin routes that review it.
  name: ExceedLoop Feedback API
  slug: exceedloop-ai-feedback-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: What the agent fleet learned from past runs, and the health of those lessons.
  name: ExceedLoop Fleet API
  slug: exceedloop-ai-fleet-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Capability-based Project execution requirements, worker capability snapshots, compatibility preview, dispatch decisions, and fleet audit. Mounted under `/api/fleet/execution` and `/api/projects/{id}/e
  name: ExceedLoop Fleet execution API
  slug: exceedloop-ai-fleet-execution-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Flow documents (single process under a parent BPD)
  name: ExceedLoop Flows API
  slug: exceedloop-ai-flows-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Git Connections API from ExceedLoop, for git connections.
  name: ExceedLoop Git Connections API
  slug: exceedloop-ai-git-connections-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Links between a project and Guardcell client projects. Organisation admins on the Team plan.
  name: ExceedLoop Guardcell links API
  slug: exceedloop-ai-guardcell-links-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Guide pages, the session probe and each person's guide progress
  name: ExceedLoop Guides API
  slug: exceedloop-ai-guides-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent handover packages, worker claim, progress and harness
  name: ExceedLoop Handovers API
  slug: exceedloop-ai-handovers-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: The Health API from ExceedLoop, for health.
  name: ExceedLoop Health API
  slug: exceedloop-ai-health-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Infra API from ExceedLoop, for infra.
  name: ExceedLoop Infra API
  slug: exceedloop-ai-infra-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: JIRA integration endpoints for syncing ticket information
  name: ExceedLoop JIRA API
  slug: exceedloop-ai-jira-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: State and result of background jobs
  name: ExceedLoop Jobs API
  slug: exceedloop-ai-jobs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Lesson candidates that wait for triage, and the health of the rules of the organisation.
  name: ExceedLoop Lessons API
  slug: exceedloop-ai-lessons-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Model Context Protocol (MCP) server for Cursor and other AI agents. Streamable HTTP transport. See docs/mcp-cursor-setup.md for setup.
  name: ExceedLoop MCP API
  slug: exceedloop-ai-mcp-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: The Metrics API from ExceedLoop, for metrics.
  name: ExceedLoop Metrics API
  slug: exceedloop-ai-metrics-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: System banner shown in the app
  name: ExceedLoop Notifications API
  slug: exceedloop-ai-notifications-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Browser error reports
  name: ExceedLoop Observability API
  slug: exceedloop-ai-observability-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Onboarding status of the signed-in person
  name: ExceedLoop Onboarding API
  slug: exceedloop-ai-onboarding-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Operations notices (deploy freeze, service down, stability, info) with acknowledgement and revoke.
  name: ExceedLoop Ops notices API
  slug: exceedloop-ai-ops-notices-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: 'Single sign-on for your organisation (Microsoft Entra or a generic OpenID Connect provider) and the list of allowed e-mail domains. Owner or admin of the organisation only. Changing the settings is a '
  name: ExceedLoop Organisation SSO API
  slug: exceedloop-ai-organisation-sso-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: 'Your organisation: read it, rename it, change its settings, and manage members (invite, change role, remove, leave, transfer ownership). Also the organisation admin area: projects of the organisation,'
  name: ExceedLoop Organisations API
  slug: exceedloop-ai-organisations-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Plans (delivery contract with tasks), with their storyboard images
  name: ExceedLoop Plans API
  slug: exceedloop-ai-plans-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: 'Operations for platform administrators only (a signed-in user with the admin role; API tokens get 403): organisations, platform SSO, organisation SSO status, custom domains, social sign-in providers, '
  name: ExceedLoop Platform admin API
  slug: exceedloop-ai-platform-admin-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Find or create a program increment (PI) by code or start date. Team feature.
  name: ExceedLoop Program increments API
  slug: exceedloop-ai-program-increments-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Project Awareness files. One shared Markdown text for each project, with optional texts for each agent role. Read, download, create and update.
  name: ExceedLoop Project awareness API
  slug: exceedloop-ai-project-awareness-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Project management. List, create, update, delete projects. Project tokens are restricted to their scope.
  name: ExceedLoop Projects API
  slug: exceedloop-ai-projects-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Reports for a project, a portfolio, a program increment (PI) or a member review. Report catalogue, recent views, pins, digests, shared report links and PDF export. Also the risks and dependencies of a
  name: ExceedLoop Reports API
  slug: exceedloop-ai-reports-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Risk API from ExceedLoop, for risk.
  name: ExceedLoop Risk API
  slug: exceedloop-ai-risk-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Timeline of Solutions, Flows and Plans by project, with Solution and Flow order and tasks from the external task service.
  name: ExceedLoop Roadmap calendar API
  slug: exceedloop-ai-roadmap-calendar-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: 'Milestones of a Roadmap: dates, budget, staffing, links to Plans and Flows, progress, exit criteria and stories'
  name: ExceedLoop Roadmap milestones API
  slug: exceedloop-ai-roadmap-milestones-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Roadmap documents, their status and post-delivery outcome
  name: ExceedLoop Roadmaps API
  slug: exceedloop-ai-roadmaps-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Cursor rule file operations (public access)
  name: ExceedLoop Rules API
  slug: exceedloop-ai-rules-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Scan Intents API from ExceedLoop, for scan intents.
  name: ExceedLoop Scan Intents API
  slug: exceedloop-ai-scan-intents-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Scans API from ExceedLoop, for scans.
  name: ExceedLoop Scans API
  slug: exceedloop-ai-scans-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Scans:batch API from ExceedLoop, for scans:batch.
  name: ExceedLoop Scans:batch API
  slug: exceedloop-ai-scans-batch-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent activity SDK download and install information
  name: ExceedLoop SDK API
  slug: exceedloop-ai-sdk-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Semgrep Packs API from ExceedLoop, for semgrep packs.
  name: ExceedLoop Semgrep Packs API
  slug: exceedloop-ai-semgrep-packs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Share links that let people outside a project read and comment on one Plan or BPD after an e-mail check. Creating and revoking links needs sign-in; the visitor routes are public or use a share session
  name: ExceedLoop Shares API
  slug: exceedloop-ai-shares-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Sketchpad frames and embeds that Designs and other documents show. Calls pass through to Sketchpad with the caller's project access.
  name: ExceedLoop Sketchpad API
  slug: exceedloop-ai-sketchpad-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Agent skill files (SKILL.md workflows; public access, same patterns as rules)
  name: ExceedLoop Skills API
  slug: exceedloop-ai-skills-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Solution document operations
  name: ExceedLoop Solutions API
  slug: exceedloop-ai-solutions-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Sprint reports for teams and for you. Sprints, summaries, insights, documents, commits and trends.
  name: ExceedLoop Sprint reports API
  slug: exceedloop-ai-sprint-reports-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Roadmap stories and the organisation blog. Preview, approve, publish and unpublish. Publishing needs a human session, except an org publish by an agent.
  name: ExceedLoop Stories API
  slug: exceedloop-ai-stories-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Task list operations
  name: ExceedLoop Tasks API
  slug: exceedloop-ai-tasks-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Live team activity snapshot for the /team dashboard
  name: ExceedLoop Team activity API
  slug: exceedloop-ai-team-activity-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Send test run reports from CI, pre-push checks and agents (`POST /test-runs/report`). A `tests:report:<project>` token may call only this operation.
  name: ExceedLoop Test runs API
  slug: exceedloop-ai-test-runs-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: A `tests:sync:<project>` CI token may only list, create and update catalogue tests, record runs and read coverage of its bound project (other routes 403). Only an org owner or admin mints it, and it e
  name: ExceedLoop Tests API
  slug: exceedloop-ai-tests-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: API token management (create, list, delete, regenerate). Requires Bearer auth (fixed or project token). **Temporary tokens:** Short-lived Bearer (1–60 min) via `POST /tokens/temp` or MCP `create_temp_
  name: ExceedLoop Tokens API
  slug: exceedloop-ai-tokens-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: User acceptance test cases of a project, their definition and their results. Team feature.
  name: ExceedLoop UAT cases API
  slug: exceedloop-ai-uat-cases-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Token and cost usage of agents and sessions, sent as reports and read as summaries.
  name: ExceedLoop Usage API
  slug: exceedloop-ai-usage-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Content validation endpoints
  name: ExceedLoop Validation API
  slug: exceedloop-ai-validation-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Waitlist API from ExceedLoop, for waitlist.
  name: ExceedLoop Waitlist API
  slug: exceedloop-ai-waitlist-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Work claims. Claim a Plan, area, path or incident before you change it, keep the claim alive with heartbeats, then resolve it. Agent-bound writes need a named agent binding.
  name: ExceedLoop Work Claims API
  slug: exceedloop-ai-work-claims-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Work follow-ups. A follow-up records one concrete next step that waits on a named trigger (manual, date, ci, deploy or approval).
  name: ExceedLoop Work Follow-ups API
  slug: exceedloop-ai-work-follow-ups-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Personal outstanding-work snapshot for the signed-in UI user (RACI, authored comments, assigned todos).
  name: ExceedLoop Work Reminders API
  slug: exceedloop-ai-work-reminders-api
- baseURL: https://api.guardcell.dev
  baseurl_source: declared
  description: The Worker API from ExceedLoop, for worker.
  name: ExceedLoop Worker API
  slug: exceedloop-ai-worker-api
- baseURL: https://app.exceedloop.ai/api
  baseurl_source: declared
  description: Todos, their assignment, snooze, comments and history.
  name: ExceedLoop To Dos API
  slug: exceedloop-ai-to-dos-api
artifact_total: 141
common:
- group: other
  href: https://artifacts.apis.io/exceedloop-ai/capabilities/exceedloop-ai-capability-edges.yml
  title: ExceedLoop Business Capability Map
  type: CapabilityMap
  url: capabilities/exceedloop-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exceedloop-ai/agentic-access/exceedloop-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exceedloop-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/exceedloop-ai/rate-limits/exceedloop-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exceedloop-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exceedloop-ai/plans/exceedloop-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exceedloop-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/rules/exceedloop-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/exceedloop-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/json-ld/exceedloop-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exceedloop-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/vocabulary/exceedloop-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exceedloop-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exceedloop-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/data-model/exceedloop-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exceedloop-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/conventions/exceedloop-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/exceedloop-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/conventions/exceedloop-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exceedloop-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/exceedloop-ai/security/exceedloop-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/exceedloop-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exceedloop-ai/scopes/exceedloop-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exceedloop-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/exceedloop-ai/lifecycle/exceedloop-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/exceedloop-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/lifecycle/exceedloop-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exceedloop-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/errors/exceedloop-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exceedloop-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exceedloop-ai/conformance/exceedloop-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exceedloop-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/exceedloop-ai/mcp/exceedloop-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/exceedloop-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exceedloop-ai/mcp/exceedloop-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exceedloop-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exceedloop-ai/well-known/exceedloop-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exceedloop-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/exceedloop-ai/hosts/exceedloop-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exceedloop-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/exceedloop-ai/integrations/exceedloop-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exceedloop-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/exceedloop-ai/packages/exceedloop-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/exceedloop-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/exceedloop-ai/packages/exceedloop-ai-packages.yml
  title: ''
  type: Packages
  url: packages/exceedloop-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/exceedloop-ai/authentication/exceedloop-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exceedloop-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://exceedloop.ai/
- group: auth
  href: https://artifacts.apis.io/exceedloop-ai/security/exceedloop-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exceedloop-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exceedloop-ai/security/exceedloop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exceedloop-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://exceedloop.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://app.exceedloop.ai/resources
- group: docs
  title: ''
  type: APIReference
  url: https://app.exceedloop.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.exceedloop.ai/get-connected
- group: commercial
  title: ''
  type: Pricing
  url: https://app.exceedloop.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.exceedloop.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.exceedloop.ai/legal/privacy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://app.exceedloop.ai/sla
- group: start
  title: ''
  type: Login
  url: https://app.exceedloop.ai/login-request
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Almiro-Studios
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.exceedloop.ai/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://app.exceedloop.ai/legal/privacy
created: '2026-12-24'
description: ExceedLoop is a spec-driven delivery platform from Almiro (Sweden) where product teams and AI agents work from one linked stack of roadmaps, solutions, flows, plans, decisions and designs, with approval gates, delivery boards and live release verification. Its family of products includes ExceedLoop Specs (a REST API and hosted MCP server that coding agents such as Cursor and Claude Code use to read rules, skills and plans and report progress), Sketchpad (a design canvas with an MCP server for agents), Guardcell (isolated SAST, secrets and dependency scanning with an API, CLI and MCP server) and Observe (logs, traces and errors). All hosted MCP servers use OAuth sign-in; data is hosted in the EU.
image: https://exceedloop.ai/og-image.png
json_schemas:
- name: ADR
  property_count: 14
  slug: exceedloop-ai-adr
- name: BillingOverview
  property_count: 16
  slug: exceedloop-ai-billing-overview
- name: DashboardStats
  property_count: 9
  slug: exceedloop-ai-dashboard-stats
- name: FactsGetData
  property_count: 22
  slug: exceedloop-ai-facts-get-data
- name: FactsHistoryData
  property_count: 8
  slug: exceedloop-ai-facts-history-data
- name: InfraAsset
  property_count: 24
  slug: exceedloop-ai-infra-asset
- name: InfraCveMatch
  property_count: 28
  slug: exceedloop-ai-infra-cve-match
- name: InfraImportJob
  property_count: 11
  slug: exceedloop-ai-infra-import-job
- name: MilestoneProgress
  property_count: 17
  slug: exceedloop-ai-milestone-progress
- name: PRD
  property_count: 13
  slug: exceedloop-ai-prd
- name: QualityGateAnswer
  property_count: 8
  slug: exceedloop-ai-quality-gate-answer
- name: ScanRecord
  property_count: 27
  slug: exceedloop-ai-scan-record
jsonld:
- class_count: 120
  name: Exceedloop Ai Context
  property_count: 490
  slug: exceedloop-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.exceedloop.ai over streamable HTTP requiring OAuth; 373 tools listed.
  name: ExceedLoop Specs
  slug: exceedloop-specs
modified: '2026-12-24'
name: ExceedLoop
nav: Providers
network: true
overview: 'ExceedLoop publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 99 APIs, including Access API, Achievements API, Activity API, and 96 more. Tagged areas include Company, AI Agents, MCP, Spec-Driven Development, and Project Management.


  The ExceedLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ExceedLoop''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: ExceedLoop Plans Pricing
  plan_count: 2
  slug: exceedloop-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: ExceedLoop Rate Limits
  slug: exceedloop-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ExceedLoop API Rules
  rule_count: 54
  severity_counts:
    error: 28
    hint: 0
    info: 5
    warn: 21
  slug: exceedloop-ai-rules
scopes:
- name: ExceedLoop Scopes
  scope_count: 12
  slug: exceedloop-ai-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 54.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 55.8
    discoverability: 73.3
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 95
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: ExceedLoop Authentication
  slug: exceedloop-ai-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: ExceedLoop Domain Security
  slug: exceedloop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ExceedLoop Vulnerability Disclosure
  slug: exceedloop-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 20
skills:
- name: agentic-fleet
  slug: exceedloop-ai-agentic-fleet
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-agentic-fleet.md
- name: exceedloop-ai-bp-authoring
  slug: exceedloop-ai-bp-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-bp-authoring.md
- name: exceedloop-ai-document-authoring
  slug: exceedloop-ai-document-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-document-authoring.md
- name: exceedloop-ai-guardcell-inventory
  slug: exceedloop-ai-guardcell-inventory
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-guardcell-inventory.md
- name: exceedloop-ai-guardcell-scan-and-fix
  slug: exceedloop-ai-guardcell-scan-and-fix
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-guardcell-scan-and-fix.md
- name: exceedloop-ai-handover-dispatch
  slug: exceedloop-ai-handover-dispatch
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-handover-dispatch.md
- name: exceedloop-ai-hld-authoring
  slug: exceedloop-ai-hld-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-hld-authoring.md
- name: exceedloop-ai-observe-ingestion
  slug: exceedloop-ai-observe-ingestion
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-observe-ingestion.md
- name: exceedloop-ai-observe-investigate
  slug: exceedloop-ai-observe-investigate
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-observe-investigate.md
- name: exceedloop-ai-org-getting-started
  slug: exceedloop-ai-org-getting-started
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-org-getting-started.md
- name: exceedloop-ai-prd-authoring
  slug: exceedloop-ai-prd-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-prd-authoring.md
- name: exceedloop-ai-prd-task-implementation
  slug: exceedloop-ai-prd-task-implementation
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-prd-task-implementation.md
- name: exceedloop-ai-resolving-doc-comments
  slug: exceedloop-ai-resolving-doc-comments
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-resolving-doc-comments.md
- name: exceedloop-ai-run-retro
  slug: exceedloop-ai-run-retro
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-run-retro.md
- name: exceedloop-ai-sketchpad-design
  slug: exceedloop-ai-sketchpad-design
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-sketchpad-design.md
- name: exceedloop-ai-sketchpad-fix-queue
  slug: exceedloop-ai-sketchpad-fix-queue
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-sketchpad-fix-queue.md
- name: sketchpad-live-demo
  slug: exceedloop-ai-sketchpad-live-demo
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-sketchpad-live-demo.md
- name: task-authoring
  slug: exceedloop-ai-task-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-task-authoring.md
- name: uat-test-case-authoring
  slug: exceedloop-ai-uat-test-case-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-uat-test-case-authoring.md
- name: exceedloop-ai-ux-authoring
  slug: exceedloop-ai-ux-authoring
  url: https://artifacts.apis.io/exceedloop-ai/skills/exceedloop-ai-ux-authoring.md
slug: exceedloop-ai
tags:
- Company
- AI Agents
- MCP
- Spec-Driven Development
- Project Management
- Product Management
- Design Tools
- Security Scanning
- Observability
- Developer Tools
website: https://exceedloop.ai/
---
