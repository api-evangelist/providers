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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: FinDefend Agentic Access
  operation_count: 7
  slug: findefend-com-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: The Alerts API from FinDefend — 2 operation(s) for alerts.
  name: FinDefend Alerts API
  slug: findefend-com-alerts-api
- description: The Export API from FinDefend — 1 operation(s) for export.
  name: FinDefend Export API
  slug: findefend-com-export-api
- description: The Health API from FinDefend — 1 operation(s) for health.
  name: FinDefend Health API
  slug: findefend-com-health-api
- description: The Summary API from FinDefend — 1 operation(s) for summary.
  name: FinDefend Summary API
  slug: findefend-com-summary-api
- description: The Vendors API from FinDefend — 2 operation(s) for vendors.
  name: FinDefend Vendors API
  slug: findefend-com-vendors-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/findefend-com/agentic-access/findefend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/findefend-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/findefend-com/rules/findefend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/findefend-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/findefend-com/changelog/findefend-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/findefend-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/findefend-com/errors/findefend-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/findefend-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/findefend-com/conformance/findefend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findefend-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findefend-com/llms/findefend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findefend-com-llms.txt
- group: other
  href: https://artifacts.apis.io/findefend-com/a2a/findefend-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/findefend-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/findefend-com/mcp/findefend-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/findefend-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/findefend-com/mcp/findefend-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findefend-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/findefend-com/well-known/findefend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findefend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findefend-com/hosts/findefend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findefend-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findefend.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.findefend.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findefend.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findefend.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.findefend.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.findefend.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.findefend.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.findefend.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/findefend-com/authentication/findefend-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findefend-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/findefend-com/security/findefend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findefend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findefend.com/
created: '2026-11-08'
description: FinDefend provides a SaaS platform that helps businesses identify and cancel recurring subscription charges they no longer need. By importing CSV bank statements or connecting financial data, the service automatically detects recurring vendor payments, alerts users to price hikes, and offers step‑by‑step cancellation guidance. It targets founders, small agencies, and any organization looking to reduce wasteful software spend, delivering weekly or daily scans and a clear savings projection. The platform emphasizes data privacy, processing transactions in memory without storing credentials, and promises easy opt‑out at any time.
image: https://www.findefend.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.findefend.com.
  name: FinDefend MCP Server
  slug: findefend-com-mcp-yml
modified: '2026-11-08'
name: FinDefend
nav: Providers
network: true
overview: 'FinDefend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Export API, Health API, and 2 more. Tagged areas include Fintech, Software-as-a-Service, Subscription Management, Expense Tracking, and Automation.


  The FinDefend catalog on APIs.io includes 1 Spectral governance ruleset.


  FinDefend''s developer surface includes changelog, pricing, engineering blog, API reference, authentication, and 17 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: FinDefend API Rules
  rule_count: 29
  severity_counts:
    error: 25
    hint: 0
    info: 3
    warn: 1
  slug: findefend-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 45.1
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FinDefend Authentication
  slug: findefend-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FinDefend Domain Security
  slug: findefend-com-domain-security
  summary_line: TLSv1.3
slug: findefend-com
tags:
- Fintech
- Software-as-a-Service
- Subscription Management
- Expense Tracking
- Automation
website: https://findefend.com/
---
