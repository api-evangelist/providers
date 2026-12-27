---
access_model:
  confidence: high
  label: Free sandbox + 7-day trial
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://tickwire.io/docs/sandbox/
  - https://tickwire.io/pricing/
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tickwire Agentic Access
  operation_count: 1
  slug: tickwire-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.tickwire.io
  baseurl_source: declared
  description: Tickwire API providing MetaTrader 4/5 REST endpoints and terminal operations.
  name: Tickwire API
  slug: tickwire-api
- description: Hosted remote MetaTrader MCP server for AI apps and agents, reached over streamable HTTP with Tickwire OAuth sign-in or a scoped agent key; also published as a stdio package on PyPI.
  name: Tickwire MCP Server
  slug: tickwire-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Tickwire Io Webhooks
  slug: tickwire-io-webhooks
common:
- group: start
  href: https://artifacts.apis.io/tickwire-io/sandbox/tickwire-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tickwire-io-sandbox.yml
- group: build
  href: https://artifacts.apis.io/tickwire-io/mcp/tickwire-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tickwire-io-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/tickwire-io/finops/tickwire-io-finops.yml
  title: ''
  type: FinOps
  url: finops/tickwire-io-finops.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/json-ld/tickwire-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickwire-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickwire-io/data-model/tickwire-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickwire-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/errors/tickwire-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickwire-io-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/tickwire-io/well-known/tickwire-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickwire-io-status-security.txt
- group: auth
  href: https://artifacts.apis.io/tickwire-io/well-known/tickwire-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickwire-io-security.txt
- group: auth
  href: https://artifacts.apis.io/tickwire-io/well-known/tickwire-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickwire-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/tickwire-io/well-known/tickwire-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickwire-io-api-security.txt
- group: build
  href: https://artifacts.apis.io/tickwire-io/integrations/tickwire-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tickwire-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/tickwire-io/packages/tickwire-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tickwire-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tickwire-io/packages/tickwire-io-packages.yml
  title: ''
  type: Packages
  url: packages/tickwire-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/tickwire-io/security/tickwire-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickwire-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tickwire-io/agentic-access/tickwire-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickwire-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tickwire-io/plans/tickwire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickwire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/rules/tickwire-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tickwire-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/vocabulary/tickwire-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickwire-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/asyncapi/tickwire-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tickwire-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/tickwire-io/cli/tickwire-io-cli.yml
  title: ''
  type: CLI
  url: cli/tickwire-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/tickwire-io/changelog/tickwire-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tickwire-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/conventions/tickwire-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tickwire-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/conventions/tickwire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickwire-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tickwire.io/security/
- group: auth
  href: https://artifacts.apis.io/tickwire-io/authentication/tickwire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickwire-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tickwire.io/docs/versioning/
- group: design
  href: https://artifacts.apis.io/tickwire-io/lifecycle/tickwire-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tickwire-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickwire-io/conformance/tickwire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickwire-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickwire-io/llms/tickwire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickwire-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tickwire-io/well-known/tickwire-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickwire-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickwire-io/hosts/tickwire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tickwire-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickwire-io/vendors/tickwire-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tickwire-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickwire.io/legal/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tickwire.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.tickwire.io/signup
- group: auth
  title: ''
  type: Security
  url: https://tickwire.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickwire.io/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tickwire.io/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tickwire.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://tickwire.io/docs/reference/
- group: auth
  href: https://artifacts.apis.io/tickwire-io/security/tickwire-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tickwire-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tickwire-io/security/tickwire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickwire-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickwire.io
- group: docs
  title: ''
  type: Documentation
  url: https://tickwire.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://tickwire.io/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://tickwire.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://tickwire.io/blog/
- group: start
  title: ''
  type: Login
  url: https://app.tickwire.io/login
- group: commercial
  href: https://artifacts.apis.io/tickwire-io/terms/tickwire-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickwire-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickwire-io/privacy/tickwire-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickwire-io-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/tickwire-io/deprecation/tickwire-io-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tickwire-io-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/tickwire-io/eligibility/tickwire-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tickwire-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tickwire-io/ai-preferences/tickwire-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tickwire-io-ai-preferences.yml
created: '2026-10-26'
description: Tickwire provides a hosted MetaTrader 4 and 5 API, offering real MT4/MT5 terminals per account with REST, WebSocket, and an MCP server for AI agents. It includes idempotent order handling, per‑account health checks, signed webhooks, and a free sandbox. Pricing starts at $12 per account per month with a 7‑day trial.
finops:
- has_sources: true
  method: derived
  name: Tickwire Finops
  primary_unit: subscription
  service_category: ''
  slug: tickwire-io-finops
  template: false
image: https://tickwire.io/og.png
json_schemas:
- name: AccountInformation
  property_count: 21
  slug: tickwire-io-account-information
- name: LinkedAccount
  property_count: 19
  slug: tickwire-io-linked-account
- name: NewTradingAccount
  property_count: 26
  slug: tickwire-io-new-trading-account
- name: Order
  property_count: 24
  slug: tickwire-io-order
- name: Position
  property_count: 23
  slug: tickwire-io-position
- name: TradingAccount
  property_count: 22
  slug: tickwire-io-trading-account
jsonld:
- class_count: 55
  name: Tickwire Io Context
  property_count: 231
  slug: tickwire-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tickwire.io requiring OAuth; 24 tools listed.
  name: Tickwire MCP server
  slug: tickwire-mcp-server
modified: '2026-12-23'
name: Tickwire
nav: Providers
network: true
overview: 'Tickwire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Finance, Trading, and Meta Trader.


  The Tickwire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tickwire''s developer surface includes sandbox, CLI, changelog, authentication, signup flow, API reference, documentation, and 46 more developer resources.'
plans:
- name: Tickwire Plans Pricing
  plan_count: 4
  slug: tickwire-io-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tickwire API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 8
  slug: tickwire-io-rules
score:
  band: exemplar
  composite: 75.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 20.6
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.09
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.8
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 87.9
    developer_ergonomics: 69.8
    discoverability: 83.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tickwire-io/tickwire-io-2026-11-03T144740.png
security:
- kind: authentication
  name: Tickwire Authentication
  slug: tickwire-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Tickwire Domain Security
  slug: tickwire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tickwire Vulnerability Disclosure
  slug: tickwire-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tickwire Trust Center
  slug: tickwire-io-trust-center
  summary_line: trust center published
slug: tickwire-io
tags:
- Company
- Finance
- Trading
- Meta Trader
website: https://tickwire.io
---
