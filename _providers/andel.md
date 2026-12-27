---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Andel Agentic Access
  operation_count: 5
  slug: andel-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.andel.org/exchange/v1
  baseurl_source: declared
  description: The purchases API from Andel — 2 operation(s) for purchases.
  name: Andel Purchases API
  slug: andel-purchases-api
- baseURL: https://api.andel.org/exchange/v1
  baseurl_source: declared
  description: The webhooks API from Andel — 2 operation(s) for webhooks.
  name: Andel Webhooks API
  slug: andel-webhooks-api
artifact_total: 13
asyncapis:
- description: ''
  name: Andel Data Exchange Webhooks
  slug: andel-data-exchange-webhooks
collections:
- collection_type: open
  name: Data Exchange purchases API
  slug: open-andel-purchases-api
- collection_type: open
  name: Data Exchange purchases webhooks API
  slug: open-andel-webhooks-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://build.andel.org
- group: docs
  title: ''
  type: Documentation
  url: https://build.andel.org/home/welcome/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://build.andel.org/dataexchange
- group: start
  title: ''
  type: GettingStarted
  url: https://build.andel.org/dataexchange/overview/overview
- group: company
  title: ''
  type: Blog
  url: https://www.andel.org/blog
- group: operate
  title: ''
  type: Support
  url: https://www.andel.org/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.andel.org/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.andel.org/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.andel.org/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.andel.org
- group: agent
  href: https://artifacts.apis.io/andel/mcp/andel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/andel/llms/andel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andel-llms.txt
- group: auth
  href: https://artifacts.apis.io/andel/authentication/andel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/andel/scopes/andel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/andel-scopes.yml
- group: design
  href: https://artifacts.apis.io/andel/errors/andel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andel/conventions/andel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andel-conventions.yml
- group: design
  href: https://artifacts.apis.io/andel/lifecycle/andel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/andel-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/andel/sandbox/andel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/andel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/andel/data-model/andel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/andel-data-model.yml
- group: design
  href: https://artifacts.apis.io/andel/conformance/andel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andel-conformance.yml
- group: other
  href: https://artifacts.apis.io/andel/overlays/andel-data-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/andel-data-exchange-overlay.yaml
- group: design
  href: https://artifacts.apis.io/andel/asyncapi/andel-data-exchange-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/andel-data-exchange-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/andel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/andel/security/andel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/andel/agentic-access/andel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/andel-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.andel.org
- group: commercial
  href: https://artifacts.apis.io/andel/terms/andel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/andel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/andel/privacy/andel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/andel/eligibility/andel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/andel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/andel/ai-preferences/andel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/andel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/andel/data-license/andel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/andel-data-license.yml
created: '2026-07-17'
description: Andel is a cooperative marketplace for drug affordability that unlocks direct manufacturer pricing on high-spend specialty medications, connecting health plans, PBMs, and members without rebates, spreads, or intermediaries across neurology, immunology, dermatology, oncology, fertility, cardiometabolic, and rare/orphan therapeutic areas. Its Data Exchange API provides real-time, RFC 9457-compliant interchange of member purchase events between Andel and counterparty plans or PBMs, with OAuth 2.0 machine-to-machine authentication via Descope, per-plan authorization, cursor pagination, purchase.created webhooks, and Express Scripts (ESI) CDH accumulator-format compatibility.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andel.png
layout: provider
mcp_servers:
- description: Andel publishes a hosted, remote MCP server for its developer documentation (Fern docs MCP). AI clients (Claude Code, Cursor, etc.) connect to it to search and retrieve Andel Data Exchange API docs. I
  name: Andel MCP Server
  slug: andel-docs
modified: '2026-07-17'
name: Andel
nav: Providers
network: true
overview: 'Andel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Purchases API and Webhooks API. Tagged areas include Company, Healthcare, Pharmacy, Pharmacy Benefits, and Drug Pricing.


  The Andel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Andel''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Andel API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: andel-rules
scopes:
- name: Andel Scopes
  scope_count: 1
  slug: andel-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/andel/andel-2026-07-25T200224.png
security:
- kind: authentication
  name: Andel Authentication
  slug: andel-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Andel Domain Security
  slug: andel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read member purchases from the Andel Data Exchange
  slug: andel-read-purchases
  url: https://artifacts.apis.io/andel/skills/andel-read-purchases.md
- name: Subscribe to Andel purchase webhooks
  slug: andel-subscribe-webhooks
  url: https://artifacts.apis.io/andel/skills/andel-subscribe-webhooks.md
slug: andel
tags:
- Company
- Healthcare
- Pharmacy
- Pharmacy Benefits
- Drug Pricing
- Specialty Medications
- Data Exchange
- Webhook
website: https://www.andel.org
---
