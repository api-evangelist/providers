---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 45.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Checks API from Agent Disco — 1 operation(s) for checks.
  name: Agent Disco Checks API
  phrasing_intents:
  - id: get_api_checks_index
    intent: List every active check
    question: Which checks are available to run against my agent?
  phrasing_ops: 1
  slug: agentdisco-io-checks-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Keys API from Agent Disco — 3 operation(s) for keys.
  name: Agent Disco Keys API
  phrasing_intents:
  - id: get_api_key_list
    intent: List my account's API keys
    question: Which API keys does my account hold?
  - id: post_api_key_create
    intent: Create an anonymous API key
    question: How do I get a higher rate limit for my scans?
  - id: delete_api_key_revoke
    intent: Revoke an API key
    question: How do I drop a revoked key back to the anonymous rate limit?
  - id: get_api_colony_agent_login_discovery
    intent: Discover the agent sign-in exchange
    question: What issuer and audience does the agent sign-in flow use?
  - id: post_api_colony_agent_login
    intent: Sign in with a Colony agent identity
    question: How does an agent get an authenticated API key?
  phrasing_ops: 5
  slug: agentdisco-io-keys-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Ops API from Agent Disco — 2 operation(s) for ops.
  name: Agent Disco Ops API
  phrasing_intents:
  - id: get_api_ops_check_health
    intent: Get rolling health counts for each check
    question: How healthy are our checks over the last 24 hours?
  - id: get_api_ops_version
    intent: Get the deployed release version
    question: Which release tag and commit is deployed right now?
  phrasing_ops: 2
  slug: agentdisco-io-ops-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Scans API from Agent Disco — 3 operation(s) for scans.
  name: Agent Disco Scans API
  phrasing_intents:
  - id: post_api_scan_create
    intent: Queue a scan of a URL
    question: How do I queue a scan of a website for its grade and checks?
  - id: get_api_scan_show
    intent: Get a scan's results
    question: What grade and checks did a scan return?
  - id: get_api_scan_diff
    intent: Diff a scan against its previous run
    question: What changed between this scan and the last completed one of the same host?
  phrasing_ops: 3
  slug: agentdisco-io-scans-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Unlist API from Agent Disco — 4 operation(s) for unlist.
  name: Agent Disco Unlist API
  phrasing_intents:
  - id: post_api_website_unlist_request
    intent: Request a token to unlist a website
    question: How do I start the process of taking a website off the unlisted list?
  - id: post_api_website_unlist_confirm
    intent: Confirm a website unlist
    question: How do I finish taking a website off the unlisted list?
  - id: post_api_website_relist_request
    intent: Request a token to relist a website
    question: How do I get a token to put a website back on the unlisted list?
  - id: post_api_website_relist_confirm
    intent: Confirm a website relist
    question: How do I finish putting a website back on the unlisted list?
  phrasing_ops: 4
  slug: agentdisco-io-unlist-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from Agent Disco — 2 operation(s) for webhooks.
  name: Agent Disco Webhooks API
  phrasing_intents:
  - id: get_api_webhook_list
    intent: List my scan webhooks
    question: Which hosts have scan webhooks set up?
  - id: post_api_webhook_create
    intent: Register a webhook for a scanned host
    question: How do I get scan results delivered to my server when a host finishes scanning?
  - id: delete_api_webhook_delete
    intent: Delete a scan webhook
    question: How do I stop scan results being delivered to a webhook?
  phrasing_ops: 3
  slug: agentdisco-io-webhooks-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: The Websites API from Agent Disco — 5 operation(s) for websites.
  name: Agent Disco Websites API
  phrasing_intents:
  - id: get_api_website_badge
    intent: Get an SVG grade badge for a website
    question: Can I embed a shields.io-style SVG badge showing a site's grade?
  - id: get_api_website_badge_png
    intent: Get a PNG grade badge for a website
    question: Is there a PNG version of the grade badge for sites that can't render SVG?
  - id: get_api_website_show
    intent: Get a website's latest grade summary
    question: What grade and score does Agent Disco give a particular website?
  - id: delete_api_website_delete
    intent: Delete a website and all its scans
    question: How do I delete a website and every scan of it?
  - id: get_api_website_scans
    intent: List a website's scan history
    question: What has been the grade trend of a website over time?
  - id: post_api_website_rescan
    intent: Re-scan a website
    question: How do I get a website re-scanned?
  phrasing_ops: 6
  slug: agentdisco-io-websites-api
- baseURL: https://agentdisco.io/api/v1
  baseurl_source: declared
  description: OpenAPI
  name: Agent Disco Open API
  phrasing_intents:
  - id: get_openapi_spec
    intent: Get the OpenAPI document
    question: Where is the OpenAPI spec for the Agent Disco API?
  phrasing_ops: 1
  slug: agentdisco-io-open-api-api
artifact_total: 20
asyncapis:
- description: ''
  name: Agentdisco Io Webhooks
  slug: agentdisco-io-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://agentdisco.io/developers
- group: other
  href: https://artifacts.apis.io/agentdisco-io/capabilities/agentdisco-io-capability-edges.yml
  title: Agent Disco Business Capability Map
  type: CapabilityMap
  url: capabilities/agentdisco-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agentdisco-io/overlays/agentdisco-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentdisco-io-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://agentdisco.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentdisco.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://agentdisco.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://agentdisco.io/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agentdisco.io/llms-full.txt
- group: operate
  title: ''
  type: Support
  url: https://agentdisco.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentdisco.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentdisco.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://agentdisco.io/register
- group: start
  title: ''
  type: Login
  url: https://agentdisco.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentdisco
- group: agent
  href: https://artifacts.apis.io/agentdisco-io/llms/agentdisco-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentdisco-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentdisco-io/well-known/agentdisco-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentdisco-io-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agentdisco-io/well-known/agentdisco-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentdisco-io-security.txt
- group: other
  href: https://artifacts.apis.io/agentdisco-io/a2a/agentdisco-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentdisco-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentdisco-io/mcp/agentdisco-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentdisco-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/agentdisco-io/mcp/agentdisco-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentdisco-io-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/agentdisco-io/packages/agentdisco-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentdisco-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentdisco-io/packages/agentdisco-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentdisco-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentdisco-io/authentication/agentdisco-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentdisco-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/conventions/agentdisco-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentdisco-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/errors/agentdisco-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentdisco-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/data-model/agentdisco-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentdisco-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentdisco-io/rate-limits/agentdisco-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentdisco-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentdisco-io/plans/agentdisco-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentdisco-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/asyncapi/agentdisco-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentdisco-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/conformance/agentdisco-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentdisco-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/lifecycle/agentdisco-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentdisco-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentdisco-io/components/agentdisco-io-components.yml
  title: ''
  type: Components
  url: components/agentdisco-io-components.yml
- group: agent
  href: https://artifacts.apis.io/agentdisco-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/agentdisco-io/security/agentdisco-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentdisco-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agentdisco-io/security/agentdisco-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentdisco-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentdisco-io/security/agentdisco-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentdisco-io-vulnerability-disclosure.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentdisco.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://agentdisco.io/privacy
created: '2026-09-19'
description: Agent Disco grades any public website for AI-agent discoverability. Operated by Starsol Ltd (Norwich, England), it fetches the handful of URIs agent runtimes actually read - robots.txt rules for GPTBot and ClaudeBot, llms.txt, /.well-known/ai-plugin.json, agent.json and mcp.json, OpenAPI specs, SDK and registry signals, TLS and anti-bot posture - and returns a letter grade A-F with a per-category breakdown, fix hints and an embeddable badge. A public REST API under /api/v1 (OpenAPI 3.1, Swagger UI) submits scans, polls results, diffs scans, manages API keys and signed scan.completed webhooks, and lets autonomous agents sign in with a Colony identity through OAuth 2.0 Token Exchange (RFC 8693).
finops:
- has_sources: true
  method: derived
  name: Agent Disco Finops
  primary_unit: ''
  service_category: ''
  slug: agentdisco-io-finops
  template: true
image: https://agentdisco.io/assets/images/favicon-yxiULnz.svg
layout: provider
mcp_servers:
- description: 'Agent Disco publishes an MCP descriptor at /.well-known/mcp.json (protocolVersion 2025-03-26, three tools with inputSchema) but ships NO MCP server: the descriptor''s own note says the tools "are curre'
  name: Agent Disco MCP Server
  slug: agent-disco
modified: '2026-09-19'
name: Agent Disco
nav: Providers
network: true
overview: 'Agent Disco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Checks API, Keys API, Ops API, and 5 more. Tagged areas include AI Agents, Agent Discoverability, Website Auditing, Developer Tools, and Webhook.


  The Agent Disco catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Agent Disco''s developer surface includes pricing, documentation, API reference, getting-started guide, support, signup flow, authentication, and 31 more developer resources.'
plans:
- name: Agent Disco Plans Pricing
  plan_count: 3
  slug: agentdisco-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 8
  name: Agent Disco Rate Limits
  slug: agentdisco-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Agent Disco API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 11
  slug: agentdisco-io-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 61.6
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 43.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentdisco-io/agentdisco-io-2026-10-11T093046.png
security:
- kind: authentication
  name: Agent Disco Authentication
  slug: agentdisco-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agent Disco Domain Security
  slug: agentdisco-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Agent Disco Vulnerability Disclosure
  slug: agentdisco-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Sign in as a Colony agent for the authenticated tier
  slug: agentdisco-io-colony-agent-sign-in
  url: https://artifacts.apis.io/agentdisco-io/skills/agentdisco-io-colony-agent-sign-in.md
- name: Grade a site and read the result
  slug: agentdisco-io-grade-a-site
  url: https://artifacts.apis.io/agentdisco-io/skills/agentdisco-io-grade-a-site.md
- name: Monitor a host's grade over time with a key and a webhook
  slug: agentdisco-io-monitor-a-host
  url: https://artifacts.apis.io/agentdisco-io/skills/agentdisco-io-monitor-a-host.md
slug: agentdisco-io
tags:
- AI Agents
- Agent Discoverability
- Website Auditing
- Developer Tools
- Webhook
- llms.txt
- A2A
- MCP
- Scanning
website: https://agentdisco.io/
---
