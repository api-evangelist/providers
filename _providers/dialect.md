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
  - sandbox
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Dialect Agentic Access
  operation_count: 40
  slug: dialect-agentic-access
  summary_line: 40 operations · 22 acting
api_count: 3
apis:
- baseURL: https://api.dial.to
  baseurl_source: contract
  description: The Blink API from Dialect — 2 operation(s) for blink.
  name: Dialect Blink API
  slug: dialect-blink-api
- baseURL: https://api.dial.to
  baseurl_source: contract
  description: The Blink Data Table API from Dialect — 1 operation(s) for blink data table.
  name: Dialect Blink Data Table API
  slug: dialect-blink-data-table-api
- baseURL: https://api.dial.to
  baseurl_source: contract
  description: The Blink Lists API from Dialect — 1 operation(s) for blink lists.
  name: Dialect Blink Lists API
  slug: dialect-blink-lists-api
- baseURL: https://api.dial.to
  baseurl_source: contract
  description: The Blink Preview API from Dialect — 1 operation(s) for blink preview.
  name: Dialect Blink Preview API
  slug: dialect-blink-preview-api
- baseURL: https://alerts-api.dial.to
  baseurl_source: declared
  description: The Channels API from Dialect — 7 operation(s) for channels.
  name: Dialect Channels API
  slug: dialect-channels-api
- baseURL: https://alerts-api.dial.to
  baseurl_source: declared
  description: The Inbox API from Dialect — 17 operation(s) for inbox.
  name: Dialect Inbox API
  slug: dialect-inbox-api
- baseURL: https://markets.dial.to/api
  baseurl_source: contract
  description: The Markets API from Dialect — 3 operation(s) for markets.
  name: Dialect Markets API
  slug: dialect-markets-api
- baseURL: https://markets.dial.to/api
  baseurl_source: contract
  description: The Positions API from Dialect — 3 operation(s) for positions.
  name: Dialect Positions API
  slug: dialect-positions-api
- baseURL: https://alerts-api.dial.to
  baseurl_source: declared
  description: The Send API from Dialect — 4 operation(s) for send.
  name: Dialect Send API
  slug: dialect-send-api
artifact_total: 26
asyncapis:
- description: ''
  name: Dialect Webhooks
  slug: dialect-webhooks
collections:
- collection_type: open
  name: Dialect Alerts V2 Blink API
  slug: open-dialect-blink-api
- collection_type: open
  name: Dialect Alerts V2 Blink Blink Data Table API
  slug: open-dialect-blink-data-table-api
- collection_type: open
  name: Dialect Alerts V2 Blink Blink Lists API
  slug: open-dialect-blink-lists-api
- collection_type: open
  name: Dialect Alerts V2 Blink Channels API
  slug: open-dialect-channels-api
- collection_type: open
  name: Dialect Alerts V2 Blink Inbox API
  slug: open-dialect-inbox-api
- collection_type: open
  name: Dialect Alerts V2 Blink Markets API
  slug: open-dialect-markets-api
- collection_type: open
  name: Dialect Alerts V2 Blink Positions API
  slug: open-dialect-positions-api
- collection_type: open
  name: Dialect Alerts V2 Blink Send API
  slug: open-dialect-send-api
common:
- group: build
  href: https://artifacts.apis.io/dialect/packages/dialect-packages.yml
  title: ''
  type: Packages
  url: packages/dialect-packages.yml
- group: build
  href: https://artifacts.apis.io/dialect/packages/dialect-packages.yml
  title: ''
  type: SDKs
  url: packages/dialect-packages.yml
- group: agent
  href: https://artifacts.apis.io/dialect/mcp/dialect-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialect-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dialect/llms/dialect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialect-llms.txt
- group: other
  href: https://artifacts.apis.io/dialect/overlays/dialect-alerts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialect-alerts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dialect/overlays/dialect-blinks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialect-blinks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dialect/overlays/dialect-markets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialect-markets-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dialect/conformance/dialect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialect-conformance.yml
- group: design
  href: https://artifacts.apis.io/dialect/errors/dialect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialect/lifecycle/dialect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialect-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dialect/changelog/dialect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dialect-changelog.yml
- group: design
  href: https://artifacts.apis.io/dialect/conventions/dialect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialect-conventions.yml
- group: design
  href: https://artifacts.apis.io/dialect/components/dialect-components.yml
  title: ''
  type: Components
  url: components/dialect-components.yml
- group: design
  href: https://artifacts.apis.io/dialect/data-model/dialect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialect-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialect/asyncapi/dialect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dialect-webhooks.yml
- group: start
  href: https://artifacts.apis.io/dialect/sandbox/dialect-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dialect-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/dialect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dialect/security/dialect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialect-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dialect/agentic-access/dialect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dialect/authentication/dialect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialect-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dialect.to/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dialect.to/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dialect.to/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dialect.to/api-reference/send-alerts/send-alert
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dialect.to/alerts/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.dialect.to/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dialectlabs
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.dialect.to
- group: start
  title: ''
  type: Login
  url: https://dashboard.dialect.to
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/saydialect
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.dialect.to/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.dialect.to/privacy
- group: commercial
  href: https://artifacts.apis.io/dialect/terms/dialect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dialect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dialect/privacy/dialect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dialect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dialect/eligibility/dialect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dialect-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dialect/data-license/dialect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dialect-data-license.yml
created: '2026-07-17'
description: Dialect is a Web3 UX infrastructure company on Solana that provides onchain transactions and notifications native to any digital experience. Its two flagship products are Blinks (Blockchain Links — one-click, embeddable onchain transactions powered by a Standard Blinks Library of 40+ protocol integrations including Jupiter, Kamino, Drift and DeFiTuna) and the Alerts Stack (real-time, multi-channel notifications across push, email, Telegram and an in-app universal inbox, with event detection for price-change and trending-token signals). Dialect also exposes a Markets & Positions API for real-time DeFi rates, TVL and wallet position tracking, plus a hosted MCP server for agents. The developer surface spans three REST APIs (Alerts V2, Blinks, Markets), TypeScript/React SDKs, a no-code dashboard, and an open-source monitor framework. Backed by Electric Capital and Multicoin Capital.
image: https://www.dialect.to/favicon.ico
layout: provider
mcp_servers:
- description: Official hosted MCP server for Dialect. Gives agents access to Blinks creation, the Standard Blinks Library (40+ protocol integrations), the Markets API (real-time rates, TVL, protocol metrics), the A
  name: Dialect MCP Server
  slug: dialect
modified: '2026-07-18'
name: Dialect
nav: Providers
network: true
overview: 'Dialect publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Blink API, Blink Data Table API, Blink Lists API, and 6 more. Tagged areas include Company, Infrastructure, Web3, Blockchain, and Solana.


  The Dialect catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dialect''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 29 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Dialect API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: dialect-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dialect/dialect-2026-07-25T211909.png
security:
- kind: authentication
  name: Dialect Authentication
  slug: dialect-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Dialect Domain Security
  slug: dialect-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fetch and execute a Dialect Blink
  slug: dialect-execute-blink
  url: https://artifacts.apis.io/dialect/skills/dialect-execute-blink.md
- name: Query Dialect markets and wallet positions
  slug: dialect-query-markets
  url: https://artifacts.apis.io/dialect/skills/dialect-query-markets.md
- name: Send a Dialect alert
  slug: dialect-send-alert
  url: https://artifacts.apis.io/dialect/skills/dialect-send-alert.md
slug: dialect
tags:
- Company
- Infrastructure
- Web3
- Blockchain
- Solana
- Notification
- Messaging
- Alerts
- DeFi
- Payments
- Agents
- MCP
website: https://www.dialect.to/
---
