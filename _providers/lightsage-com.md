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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 0
  name: Lightsage Agentic Access
  operation_count: 203
  slug: lightsage-com-agentic-access
  summary_line: 203 operations · 86 acting
api_count: 1
apis:
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: See which coding agents, AI bots, and people visit your tracked sites, which pages they read, which pages return errors, and where the visits come from.
  name: Lightsage Agent Analytics API
  slug: lightsage-com-agent-analytics-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Compare your company head-to-head with a tracked competitor. Create a comparison with `POST /v2/agent-preference/evals`, run it with `POST /v2/eval-runs`, then read which company agents recommended.
  name: Lightsage Agent Preference API
  slug: lightsage-com-agent-preference-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: List runnable coding-agent harness and model combinations.
  name: Lightsage Agents API
  slug: lightsage-com-agents-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Query citations, agent visits, eval pass rates and brand picks by day, week, platform, agent and more, from one route over precomputed daily totals. List the metrics first.
  name: Lightsage Analytics API
  slug: lightsage-com-analytics-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: List reusable command-line interfaces without exposing setup commands.
  name: Lightsage CLIs API
  slug: lightsage-com-clis-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: The companies your visibility is compared against. Answers to your prompts are checked for them, so adding or removing one changes how visibility is scored. List the companies answers mention that you
  name: Lightsage Competitors API
  slug: lightsage-com-competitors-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Connect an agent to Lightsage with its OpenAX bundle: the user approves a code in the app, the bundle is imported and the agent gets an API key. No API key needed.'
  name: Lightsage Connect API
  slug: lightsage-com-connect-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Save, edit and publish content records shown on the app's Content page.
  name: Lightsage Content API
  slug: lightsage-com-content-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: List reusable runtime environments without exposing secret values.
  name: Lightsage Environments API
  slug: lightsage-com-environments-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'The Agent Experience Analytics pages, per surface (custom, REST API, SDK, MCP, CLI, skills or docs evals): pass rate, time and tool calls by agent and tool, scores, why runs fail, findings to fix, too'
  name: Lightsage Eval Analytics API
  slug: lightsage-com-eval-analytics-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Review completed eval outcomes and diagnostic details.
  name: Lightsage Eval Results API
  slug: lightsage-com-eval-results-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Start eval runs and inspect their lifecycle state.
  name: Lightsage Eval Runs API
  slug: lightsage-com-eval-runs-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Evals Lightsage suggests for the tools, commands, endpoints and pages your pull requests add. Accepting one creates the eval, as saving it in the app does; it does not run it.
  name: Lightsage Eval Suggestions API
  slug: lightsage-com-eval-suggestions-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Select reusable judges, targets, schedules, metadata, and runtime settings with `POST /v2/eval-templates`, then copy only those settings into prompt-specific evals with `POST /v2/evals/batch`. Templat
  name: Lightsage Eval Templates API
  slug: lightsage-com-eval-templates-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Define eval tasks, judges, subjects, and saved configurations.
  name: Lightsage Evals API
  slug: lightsage-com-evals-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Send feedback about Lightsage, the CLI or the API to the Lightsage team.
  name: Lightsage Feedback API
  slug: lightsage-com-feedback-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Insights and false claims found in your tracked prompts'' runs: what went wrong, how to fix it and the task it became. Problems agents hit in your evals'' runs are `GET /v2/eval-analytics/findings`.'
  name: Lightsage Findings API
  slug: lightsage-com-findings-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Write pages that Lightsage Gateway serves on your own site, in your site's design for people and as markdown for agents. Pages start as drafts; someone publishes them in Lightsage unless the site lets
  name: Lightsage Gateway API
  slug: lightsage-com-gateway-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Track the pages you publish and the redirects you set up: their AI answer citations and agent visits per day, and whether each is helping.'
  name: Lightsage Library API
  slug: lightsage-com-library-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Upload the results of sessions the open-source Lightsage CLI ran on your machine with your own coding agents.
  name: Lightsage Local Runs API
  slug: lightsage-com-local-runs-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'How agents use the MCP servers you track: their tool calls and errors, sessions, the feedback they leave, and what they needed but could not find.'
  name: Lightsage MCP Analytics API
  slug: lightsage-com-mcp-analytics-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: List reusable MCP server integrations without exposing credentials.
  name: Lightsage MCP Servers API
  slug: lightsage-com-mcp-servers-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Read and edit the memory files that shape every fix and article Lightsage writes for your company.
  name: Lightsage Memory API
  slug: lightsage-com-memory-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Check or stop background work you started, such as eval runs, prompt runs, content generation and task generation.
  name: Lightsage Operations API
  slug: lightsage-com-operations-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Review ranked opportunities computed from prompt visibility results.
  name: Lightsage Opportunities API
  slug: lightsage-com-opportunities-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Have Lightsage write a change to your pages, CLI or MCP text for an eval''s runs, test it by running the eval''s agents again, and keep going round by round. Review the results, then publish the change '
  name: Lightsage Optimizations API
  slug: lightsage-com-optimizations-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Download a day''s ChatGPT plugin eval results: every run with and without the plugin, plus its insights report.'
  name: Lightsage Plugin Evals API
  slug: lightsage-com-plugin-evals-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Manage tracked prompts and topics, and inspect their stored runs.
  name: Lightsage Prompts API
  slug: lightsage-com-prompts-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Pull requests whose evals Lightsage ran: the result of each eval, its runs, and the evals suggested for what the pull request adds.'
  name: Lightsage Pull Requests API
  slug: lightsage-com-pull-requests-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Posts the Reddit Monitor found in the subreddits you watch, ranked by how likely each is someone looking for what you sell. List them, read one with its drafted replies, and dismiss it or mark it answ
  name: Lightsage Reddit API
  slug: lightsage-com-reddit-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Manage reusable Git repository workspaces, and re-read the GitHub repositories the Lightsage GitHub App can reach.
  name: Lightsage Repositories API
  slug: lightsage-com-repositories-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: What answer engines say about your company, with the sentiment of each mention.
  name: Lightsage Sentiment API
  slug: lightsage-com-sentiment-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Set-once configuration in sections, starting with your brand: its aliases and owned domains. Lists are replaced whole, and a `version` stops one edit overwriting another. Finding new owned domains sta'
  name: Lightsage Settings API
  slug: lightsage-com-settings-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Review website audit results and page-level findings.
  name: Lightsage Site Audits API
  slug: lightsage-com-site-audits-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: List reusable skills available to workflows and evals.
  name: Lightsage Skills API
  slug: lightsage-com-skills-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Check API availability and validate the calling API key.
  name: Lightsage Status API
  slug: lightsage-com-status-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Surfaces are where agents interact with your product: your docs, MCP server, CLI, API, SDK and skills. Test each one and see where agents get stuck. Evals that don''t test a specific surface are `custo'
  name: Lightsage Surfaces API
  slug: lightsage-com-surfaces-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Manage the persisted action queue and task lifecycle.
  name: Lightsage Tasks API
  slug: lightsage-com-tasks-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: Measure visibility, citations, competitors, and prompt performance across answer platforms.
  name: Lightsage Visibility API
  slug: lightsage-com-visibility-api
- baseURL: https://api.lightsage.com
  baseurl_source: declared
  description: 'Build, publish and run workflows: a trigger and steps that read your Lightsage data and connected apps, ask AI, wait for a person''s review, and post or publish the result. Create one from a descriptio'
  name: Lightsage Workflows API
  slug: lightsage-com-workflows-api
artifact_total: 59
common:
- group: agent
  href: https://artifacts.apis.io/lightsage-com/agentic-access/lightsage-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightsage-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lightsage-com/rate-limits/lightsage-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightsage-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightsage-com/plans/lightsage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightsage-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/rules/lightsage-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lightsage-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/json-ld/lightsage-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightsage-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightsage-com/vocabulary/lightsage-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightsage-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lightsage-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/data-model/lightsage-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightsage-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/lightsage-com/cli/lightsage-com-cli.yml
  title: ''
  type: CLI
  url: cli/lightsage-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/lightsage-com/changelog/lightsage-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightsage-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/conventions/lightsage-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightsage-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lightsage-com/authentication/lightsage-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightsage-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/errors/lightsage-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightsage-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightsage-com/conformance/lightsage-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightsage-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lightsage-com/llms/lightsage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightsage-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightsage-com/mcp/lightsage-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightsage-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightsage-com/well-known/lightsage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightsage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightsage-com/hosts/lightsage-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lightsage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightsage-com/vendors/lightsage-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lightsage-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightsagehq
- group: operate
  title: ''
  type: ChangeLog
  url: https://lightsage.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://lightsage.com/docs/agent-onboarding/lightsage-cli
- group: docs
  title: ''
  type: APIReference
  url: https://lightsage.com/docs/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/lightsage-com/security/lightsage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightsage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightsage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lightsage.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightsage.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightsage.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://lightsage.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://lightsage.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://lightsage.com/blog
- group: company
  title: ''
  type: About
  url: https://lightsage.com/about
- group: company
  title: ''
  type: Careers
  url: https://lightsage.com/careers
created: '2026-12-25'
description: Lightsage provides an agent‑led growth platform that helps software companies discover, recommend, and integrate their products with AI agents. The service includes tools for agent onboarding, analytics, and a public API that enables developers to programmatically access Lightsage features such as status, authentication, and integration endpoints. Lightsage aims to accelerate product adoption by making APIs agent‑friendly and supports rate‑limit headers, API key authentication, and extensive documentation for developers.
image: https://lightsage.com/og.png
json_schemas:
- name: CreateEvalTemplateRequest
  property_count: 15
  slug: lightsage-com-create-eval-template-request
- name: CreateV2EvalRequest
  property_count: 18
  slug: lightsage-com-create-v2-eval-request
- name: CreateV2EvalRunRequest
  property_count: 24
  slug: lightsage-com-create-v2-eval-run-request
- name: EvalTemplate
  property_count: 22
  slug: lightsage-com-eval-template
- name: V2EvalRunDetail
  property_count: 27
  slug: lightsage-com-v2-eval-run-detail
- name: V2PublicTask
  property_count: 32
  slug: lightsage-com-v2-public-task
jsonld:
- class_count: 120
  name: Lightsage Com Context
  property_count: 377
  slug: lightsage-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lightsage.com requiring an API key.
  name: Lightsage MCP Server
  slug: lightsage-com-mcp-yml
modified: '2026-12-25'
name: Lightsage
nav: Providers
network: true
overview: 'Lightsage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Agent Analytics API, Agent Preference API, Agents API, and 37 more. Tagged areas include Company, Agents, Growth, Platform, and Software-as-a-Service.


  The Lightsage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lightsage''s developer surface includes CLI, changelog, authentication, getting-started guide, API reference, documentation, support, and 26 more developer resources.'
plans:
- name: Lightsage Plans Pricing
  plan_count: 4
  slug: lightsage-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Lightsage Rate Limits
  slug: lightsage-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Lightsage API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 13
  slug: lightsage-com-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 81.4
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Lightsage Authentication
  slug: lightsage-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lightsage Domain Security
  slug: lightsage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: lightsage-com-cancel-operation
  slug: lightsage-com-cancel-operation
  url: https://artifacts.apis.io/lightsage-com/skills/lightsage-com-cancel-operation.md
- name: lightsage-com-create-and-poll-connect
  slug: lightsage-com-create-and-poll-connect
  url: https://artifacts.apis.io/lightsage-com/skills/lightsage-com-create-and-poll-connect.md
- name: lightsage-com-create-and-publish-hosted-page
  slug: lightsage-com-create-and-publish-hosted-page
  url: https://artifacts.apis.io/lightsage-com/skills/lightsage-com-create-and-publish-hosted-page.md
- name: lightsage-com-create-and-retrieve-task
  slug: lightsage-com-create-and-retrieve-task
  url: https://artifacts.apis.io/lightsage-com/skills/lightsage-com-create-and-retrieve-task.md
- name: lightsage-com-repositories-crud
  slug: lightsage-com-repositories-crud
  url: https://artifacts.apis.io/lightsage-com/skills/lightsage-com-repositories-crud.md
slug: lightsage-com
tags:
- Company
- Agents
- Growth
- Platform
- Software-as-a-Service
website: https://lightsage.com/
---
