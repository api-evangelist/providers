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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Lassare Agentic Access
  operation_count: 18
  slug: lassare-com-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Admin API from Lassare — 3 operation(s) for admin.
  name: Lassare Admin API
  slug: lassare-com-admin-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Decision API from Lassare — 1 operation(s) for decision.
  name: Lassare Decision API
  slug: lassare-com-decision-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Health API from Lassare — 2 operation(s) for health.
  name: Lassare Health API
  slug: lassare-com-health-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Logs API from Lassare — 1 operation(s) for logs.
  name: Lassare Logs API
  slug: lassare-com-logs-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Settings API from Lassare — 4 operation(s) for settings.
  name: Lassare Settings API
  slug: lassare-com-settings-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Slack API from Lassare — 3 operation(s) for slack.
  name: Lassare Slack API
  slug: lassare-com-slack-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Teams API from Lassare — 2 operation(s) for teams.
  name: Lassare Teams API
  slug: lassare-com-teams-api
- baseURL: https://api.lassare.com
  baseurl_source: declared
  description: The Webhook Decisions API from Lassare — 1 operation(s) for webhook decisions.
  name: Lassare Webhook Decisions API
  slug: lassare-com-webhook-decisions-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lassare-com/agentic-access/lassare-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lassare-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lassare-com/rules/lassare-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lassare-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lassare-com/json-ld/lassare-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lassare-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lassare-com/vocabulary/lassare-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lassare-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lassare-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lassare-com/data-model/lassare-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lassare-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lassare-com/authentication/lassare-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lassare-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lassare-com/errors/lassare-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lassare-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lassare-com/conformance/lassare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lassare-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lassare-com/llms/lassare-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lassare-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lassare-com/hosts/lassare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lassare-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lassare-com/vendors/lassare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lassare-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lassare.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lassare-hq
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lassare.com/
- group: company
  title: ''
  type: Blog
  url: https://lassare.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: auth
  href: https://artifacts.apis.io/lassare-com/security/lassare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lassare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lassare.com/
- group: other
  href: https://artifacts.apis.io/lassare-com/Lassare provides an MCP server that enables AI coding assistants like Claude Code, Cursor, Gemini CLI, and Copilot to route decision‑point questions to Slack, allowing developers to approve or reject actions from their phone. It offers a free tier with 2,000 requests per month and paid plans for higher usage, emphasizing privacy (no code or data is stored) and easy Slack integration.
  title: ''
  type: Description
  url: Lassare provides an MCP server that enables AI coding assistants like Claude Code, Cursor, Gemini CLI, and Copilot to route decision‑point questions to Slack, allowing developers to approve or reject actions from their phone. It offers a free tier with 2,000 requests per month and paid plans for higher usage, emphasizing privacy (no code or data is stored) and easy Slack integration.
- group: other
  href: https://artifacts.apis.io/lassare-com/AI, MCP, Slack, CodingAssistant, RemoteControl
  title: ''
  type: Tags
  url: AI, MCP, Slack, CodingAssistant, RemoteControl
- group: docs
  title: ''
  type: Documentation
  url: https://lassare.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lassare.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lassare.com/en/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lassare.com
created: '2026-11-14'
description: Lassare offers an MCP (Model Context Protocol) server that connects AI coding assistants such as Claude Code, Cursor, Gemini CLI, and Copilot with Slack. When an agent reaches a decision point, Lassare routes the question to a Slack direct message, allowing developers to respond from their phone and resume the task. The service targets developers who use AI coding agents and need human‑in‑the‑loop interaction to keep their pipelines moving.
image: https://lassare.com/images/og-default.png
json_schemas:
- name: CompanySettings
  property_count: 8
  slug: lassare-com-company-settings
- name: GatewayStats
  property_count: 4
  slug: lassare-com-gateway-stats
- name: ProjectSettings
  property_count: 9
  slug: lassare-com-project-settings
- name: ValidateSlackResponse
  property_count: 5
  slug: lassare-com-validate-slack-response
- name: WebhookDecisionRequest
  property_count: 5
  slug: lassare-com-webhook-decision-request
- name: WorkspaceStatusResponse
  property_count: 5
  slug: lassare-com-workspace-status-response
jsonld:
- class_count: 30
  name: Lassare Com Context
  property_count: 62
  slug: lassare-com-context
layout: provider
modified: '2026-11-14'
name: Lassare
nav: Providers
network: true
overview: 'Lassare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Decision API, Health API, and 5 more. Tagged areas include Human-in-the-loop, MCP Protocol, Remote agent control, and Developer Tools.


  The Lassare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lassare''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Lassare API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 3
  slug: lassare-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.3
    developer_ergonomics: 45.8
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lassare-com/lassare-com-2026-12-08T223949.png
security:
- kind: authentication
  name: Lassare Authentication
  slug: lassare-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lassare Domain Security
  slug: lassare-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lassare-com
tags:
- Human-in-the-loop
- MCP Protocol
- Remote agent control
- Developer Tools
website: https://lassare.com/
---
