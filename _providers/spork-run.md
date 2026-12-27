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
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: Spork Agentic Access
  operation_count: 52
  slug: spork-run-agentic-access
  summary_line: 52 operations · 33 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Live wallet balance, expiry timestamp, tool pricing catalog, single/batch workload cost estimates, and 30-day usage.
  name: Spork Account & Pricing API
  slug: spork-run-account-pricing-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Owner-only API and static-MCP key management with per-tool allowlists, spend caps, and expiry.
  name: Spork API Keys API
  slug: spork-run-api-keys-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Owner-only Stripe Checkout credit packs (2K / 11K / 25K / 150K), stacked monthly subscriptions, and Customer Billing Portal.
  name: Spork Billing API
  slug: spork-run-billing-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Inspect prior jobs, mint fresh 24h signed URLs, or stream raw outputs (0 credits).
  name: Spork Jobs API
  slug: spork-run-jobs-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Owner-only Hosted OAuth 2.1 MCP client connection listing, per-tool allowlists, and revocation.
  name: Spork MCP Connections API
  slug: spork-run-mcp-connections-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Unauthenticated health check, llms.txt index, and SKILL.md integration guide.
  name: Spork System API
  slug: spork-run-system-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Free unlimited workspace seats, 5-role member management, and single-use email invitations.
  name: Spork Team API
  slug: spork-run-team-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Core web and media utility endpoints sharing one credit balance.
  name: Spork Tools API
  slug: spork-run-tools-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Zero-auth 10-credit no-account sandbox (7 core tools, 15m attachment URLs, ASN-fenced).
  name: Spork Try Sandbox API
  slug: spork-run-try-sandbox-api
- baseURL: https://api.spork.run
  baseurl_source: declared
  description: Per-account HMAC-SHA256 signing secrets, test pings, and delivery audit logs.
  name: Spork Webhooks API
  slug: spork-run-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Spork Run Webhooks
  slug: spork-run-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/spork-run/agentic-access/spork-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spork-run-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spork-run/rate-limits/spork-run-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spork-run-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spork-run/plans/spork-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spork-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spork-run/rules/spork-run-rules.yml
  title: ''
  type: Spectral
  url: rules/spork-run-rules.yml
- group: design
  href: https://artifacts.apis.io/spork-run/json-ld/spork-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spork-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/spork-run/vocabulary/spork-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spork-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spork-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spork-run/asyncapi/spork-run-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spork-run-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spork-run/data-model/spork-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spork-run-data-model.yml
- group: build
  href: https://artifacts.apis.io/spork-run/cli/spork-run-cli.yml
  title: ''
  type: CLI
  url: cli/spork-run-cli.yml
- group: design
  href: https://artifacts.apis.io/spork-run/conventions/spork-run-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spork-run-conventions.yml
- group: design
  href: https://artifacts.apis.io/spork-run/conventions/spork-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spork-run-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spork-run/authentication/spork-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spork-run-authentication.yml
- group: design
  href: https://artifacts.apis.io/spork-run/errors/spork-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spork-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spork-run/conformance/spork-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spork-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spork-run/llms/spork-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spork-run-llms.txt
- group: build
  href: https://artifacts.apis.io/spork-run/mcp/spork-run-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/spork-run-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spork-run/mcp/spork-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spork-run-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spork-run/well-known/spork-run-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spork-run-security.txt
- group: agent
  href: https://artifacts.apis.io/spork-run/well-known/spork-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spork-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/spork-run/hosts/spork-run-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spork-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/spork-run/vendors/spork-run-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spork-run-vendors.yml
- group: build
  href: https://artifacts.apis.io/spork-run/packages/spork-run-packages.yml
  title: ''
  type: Packages
  url: packages/spork-run-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spork.run/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://spork.run/status
- group: auth
  title: ''
  type: Security
  url: https://spork.run/legal/security
- group: build
  title: ''
  type: SDKs
  url: https://spork.run/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spork.run/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://spork.run/pricing
- group: start
  title: ''
  type: Login
  url: https://spork.run/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://spork.run/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://spork.run/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/spork-run/security/spork-run-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spork-run-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spork-run/security/spork-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spork-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spork.run/
- group: docs
  title: ''
  type: Documentation
  url: https://spork.run/docs/api
created: '2026-12-20'
description: Spork provides a suite of pay‑as‑you‑go web and media utility APIs, including website screenshots, URL‑to‑Markdown, HTML‑to‑PDF, image generation, background removal, and audio transcription, plus a remote MCP server for AI agents. The platform offers generous free credits and transparent pricing, targeting developers building content‑rich applications.
image: https://spork.run/og-default.png
json_schemas:
- name: AccountExportResponse
  property_count: 6
  slug: spork-run-account-export-response
- name: BillingPacksResponse
  property_count: 8
  slug: spork-run-billing-packs-response
- name: EstimateCostResponse
  property_count: 10
  slug: spork-run-estimate-cost-response
- name: GetJobResponse
  property_count: 17
  slug: spork-run-get-job-response
- name: HtmlToPdfRequest
  property_count: 30
  slug: spork-run-html-to-pdf-request
- name: ScreenshotWebsiteRequest
  property_count: 30
  slug: spork-run-screenshot-website-request
jsonld:
- class_count: 62
  name: Spork Run Context
  property_count: 229
  slug: spork-run-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.spork.run requiring OAuth.
  name: Spork MCP Server
  slug: spork-run-mcp-yml
modified: '2026-12-20'
name: Spork
nav: Providers
network: true
overview: 'Spork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account & Pricing API, API Keys API, Billing API, and 7 more. Tagged areas include Company, Media, and Artificial Intelligence.


  The Spork catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spork''s developer surface includes CLI, authentication, pricing, changelog, getting-started guide, documentation, and 30 more developer resources.'
plans:
- name: Spork Plans Pricing
  plan_count: 8
  slug: spork-run-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Spork Rate Limits
  slug: spork-run-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Spork API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 7
  slug: spork-run-rules
score:
  band: strong
  composite: 63.9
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
    base: 62.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.92
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.7
    developer_ergonomics: 50.6
    discoverability: 76.7
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spork Authentication
  slug: spork-run-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Spork Domain Security
  slug: spork-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spork Vulnerability Disclosure
  slug: spork-run-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: spork-run-agent
  slug: spork-run-agent
  url: https://artifacts.apis.io/spork-run/skills/spork-run-agent.md
slug: spork-run
tags:
- Company
- Media
- Artificial Intelligence
website: https://spork.run/
---
