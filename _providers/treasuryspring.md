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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: TreasurySpring Agentic Access
  operation_count: 31
  slug: treasuryspring-agentic-access
  summary_line: 31 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get Calendar information
  name: TreasurySpring Calendar API
  slug: treasuryspring-calendar-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about Cells
  name: TreasurySpring Cells API
  slug: treasuryspring-cells-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about Entities
  name: TreasurySpring Entities API
  slug: treasuryspring-entities-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Server-managed cursors for stateless event stream consumers. In most cases, checkpoints are not needed. If your system can persist data locally (e.g. in a database, file, or key-value store), store th
  name: TreasurySpring Event Checkpoints API
  slug: treasuryspring-event-checkpoints-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Stream of normalised events for integration and reconciliation
  name: TreasurySpring Events API
  slug: treasuryspring-events-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about holdings. For how subscriptions become holdings and how holdings move through their lifecycle, see the FTF Lifecycle section.
  name: TreasurySpring Holdings API
  slug: treasuryspring-holdings-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about Indications
  name: TreasurySpring Indications API
  slug: treasuryspring-indications-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about Obligors
  name: TreasurySpring Obligor Exposure API
  slug: treasuryspring-obligor-exposure-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: FTF Subscriptions
  name: TreasurySpring Subscriptions API
  slug: treasuryspring-subscriptions-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Get information about Pending Tasks
  name: TreasurySpring Tasks API
  slug: treasuryspring-tasks-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Integrate with webhooks to receive notifications
  name: TreasurySpring Webhooks API
  slug: treasuryspring-webhooks-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: OAuth 2.0 endpoint to exchange your Client Credentials for a token. This token can then be used to access the API.
  name: TreasurySpring O Auth API
  slug: treasuryspring-oauth-api
- baseURL: https://api.treasuryspring.com/api/v1
  baseurl_source: declared
  description: Check the status of the API
  name: TreasurySpring Health Check API
  slug: treasuryspring-health-check-api
artifact_total: 35
asyncapis:
- description: ''
  name: Treasuryspring Events Webhooks
  slug: treasuryspring-events-webhooks
collections:
- collection_type: open
  name: TreasurySpring Public Calendar API
  slug: open-treasuryspring-calendar-api
- collection_type: open
  name: TreasurySpring Public Calendar Cells API
  slug: open-treasuryspring-cells-api
- collection_type: open
  name: TreasurySpring Public Calendar Entities API
  slug: open-treasuryspring-entities-api
- collection_type: open
  name: TreasurySpring Public Calendar Event Checkpoints API
  slug: open-treasuryspring-event-checkpoints-api
- collection_type: open
  name: TreasurySpring Public Calendar Events API
  slug: open-treasuryspring-events-api
- collection_type: open
  name: TreasurySpring Public Calendar Healthcheck API
  slug: open-treasuryspring-healthcheck-api
- collection_type: open
  name: TreasurySpring Public Calendar Holdings API
  slug: open-treasuryspring-holdings-api
- collection_type: open
  name: TreasurySpring Public Calendar Indications API
  slug: open-treasuryspring-indications-api
- collection_type: open
  name: TreasurySpring Public Calendar OAuth API
  slug: open-treasuryspring-oauth-api
- collection_type: open
  name: TreasurySpring Public Calendar Obligor Exposure API
  slug: open-treasuryspring-obligor-exposure-api
- collection_type: open
  name: TreasurySpring Public Calendar Subscriptions API
  slug: open-treasuryspring-subscriptions-api
- collection_type: open
  name: TreasurySpring Public Calendar Tasks API
  slug: open-treasuryspring-tasks-api
- collection_type: open
  name: TreasurySpring Public Calendar Webhooks API
  slug: open-treasuryspring-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/treasuryspring/capabilities/treasuryspring-capability-edges.yml
  title: TreasurySpring Business Capability Map
  type: CapabilityMap
  url: capabilities/treasuryspring-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/treasuryspring/openapi/_original/treasuryspring-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/treasuryspring-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/treasuryspring/authentication/treasuryspring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treasuryspring-authentication.yml
- group: agent
  href: https://artifacts.apis.io/treasuryspring/mcp/treasuryspring-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/treasuryspring-mcp.yml
- group: agent
  href: https://artifacts.apis.io/treasuryspring/well-known/treasuryspring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/treasuryspring-well-known.yml
- group: agent
  href: https://artifacts.apis.io/treasuryspring/llms/treasuryspring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/treasuryspring-llms.txt
- group: other
  href: https://artifacts.apis.io/treasuryspring/overlays/treasuryspring-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/treasuryspring-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/treasuryspring/conformance/treasuryspring-conformance.yml
  title: ''
  type: Conformance
  url: conformance/treasuryspring-conformance.yml
- group: design
  href: https://artifacts.apis.io/treasuryspring/errors/treasuryspring-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/treasuryspring-problem-types.yml
- group: design
  href: https://artifacts.apis.io/treasuryspring/lifecycle/treasuryspring-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/treasuryspring-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.treasuryspring.com/
- group: design
  href: https://artifacts.apis.io/treasuryspring/conventions/treasuryspring-conventions.yml
  title: ''
  type: Conventions
  url: conventions/treasuryspring-conventions.yml
- group: start
  href: https://artifacts.apis.io/treasuryspring/sandbox/treasuryspring-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/treasuryspring-sandbox.yml
- group: design
  href: https://artifacts.apis.io/treasuryspring/data-model/treasuryspring-data-model.yml
  title: ''
  type: DataModel
  url: data-model/treasuryspring-data-model.yml
- group: design
  href: https://artifacts.apis.io/treasuryspring/asyncapi/treasuryspring-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/treasuryspring-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/treasuryspring/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/treasuryspring/agentic-access/treasuryspring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/treasuryspring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/treasuryspring/security/treasuryspring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treasuryspring-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.treasuryspring.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.treasuryspring.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.treasuryspring.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.treasuryspring.com/
- group: company
  title: ''
  type: Blog
  url: https://treasuryspring.com/insights
- group: start
  title: ''
  type: SignUp
  url: https://app.treasuryspring.com/auth/login
- group: start
  title: ''
  type: Login
  url: https://app.treasuryspring.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://treasuryspring.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://treasuryspring.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:api-support@treasuryspring.com
created: '2026-07-17'
description: TreasurySpring is a digital platform for institutional cash management that helps organisations holding large excess cash balances minimise risk, maximise return and optimise time by diversifying across secure counterparties via standardised Fixed Term Funds (FTFs). Its Public API (OpenAPI 3.1) gives an authorised user programmatic access to their entities, fund cells, obligor exposures, indications, subscriptions, holdings, tasks and a normalised event stream — the full FTF lifecycle from subscription to live holding — with OAuth 2.0 auth, offset and cursor pagination, webhooks, and a published, read-only Model Context Protocol (MCP) server for AI agents.
image: https://treasuryspring.com/hubfs/cropped-TS_Icon_Master_01-32x32.png
layout: provider
mcp_servers:
- description: TreasurySpring's MCP server lets AI agents (Claude, ChatGPT, Cursor and other MCP-compatible clients) access an authorised user's read-only investment data via the Model Context Protocol. It is a thin
  name: TreasurySpring MCP Server
  slug: treasuryspring
modified: '2026-07-21'
name: TreasurySpring
nav: Providers
network: true
overview: 'TreasurySpring publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Calendar API, Cells API, Entities API, and 10 more. Tagged areas include Company, Fintech, Cash Management, Treasury, and Investment.


  The TreasurySpring catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TreasurySpring''s developer surface includes authentication, sandbox, getting-started guide, engineering blog, signup flow, support, and 22 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: TreasurySpring API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 12
  slug: treasuryspring-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 18.2
    contract_quality: 72.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/treasuryspring/treasuryspring-2026-08-17T082431.png
security:
- kind: authentication
  name: TreasurySpring Authentication
  slug: treasuryspring-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: TreasurySpring Domain Security
  slug: treasuryspring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate and list holdings
  slug: treasuryspring-authenticate-and-list-holdings
  url: https://artifacts.apis.io/treasuryspring/skills/treasuryspring-authenticate-and-list-holdings.md
- name: Reconcile holdings via the event stream and webhooks
  slug: treasuryspring-reconcile-via-events
  url: https://artifacts.apis.io/treasuryspring/skills/treasuryspring-reconcile-via-events.md
- name: Subscribe to a Fixed Term Fund
  slug: treasuryspring-subscribe-to-an-ftf
  url: https://artifacts.apis.io/treasuryspring/skills/treasuryspring-subscribe-to-an-ftf.md
slug: treasuryspring
tags:
- Company
- Fintech
- Cash Management
- Treasury
- Investment
- Financial Services
- Fixed Term Funds
- Payments
- MCP
website: https://www.treasuryspring.com/
---
