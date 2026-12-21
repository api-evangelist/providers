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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: Provides endpoints for alerts, positions and orders automation. Documentation at the Nyria docs site.
  name: Nyria REST API
  slug: nyria-rest-api
- baseURL: https://trades.nyria.io
  baseurl_source: declared
  description: Nyria API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Nyria API
  slug: nyria-io-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/nyria-io/mcp/nyria-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nyria-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/nyria-io/plans/nyria-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyria-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/rules/nyria-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nyria-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/json-ld/nyria-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nyria-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nyria-io/vocabulary/nyria-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nyria-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/data-model/nyria-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nyria-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nyria-io/changelog/nyria-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nyria-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/nyria-io/sandbox/nyria-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nyria-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nyria-io/authentication/nyria-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyria-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/conformance/nyria-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nyria-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nyria-io/llms/nyria-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyria-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyria-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyria-io/hosts/nyria-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyria-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyria-io/vendors/nyria-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyria-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nyria.io/signals/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyria.io/terms
- group: operate
  title: ''
  type: Support
  url: https://nyria.io/support
- group: auth
  title: ''
  type: Security
  url: https://nyria.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyria.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nyria.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://nyria.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://nyria.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://nyria.io/guides/tradier-api-tradingview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nyria.io\
- group: auth
  href: https://artifacts.apis.io/nyria-io/security/nyria-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nyria-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nyria-io/security/nyria-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyria-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyria.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nyria.io/rest-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nyria.io/rest-api
coverage:
  checked: '2026-12-15'
  detail: Provider documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found.
  evidence:
  - status: 200
    url: https://docs.nyria.io/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: Nyria provides a trading‑alert automation platform that converts alerts from sources such as TradingView, Discord, Telegram, MCP or webhooks into executable orders with supported broker integrations. Users can test strategies in a free paper account before live trading, and the service offers API endpoints for alerts, positions and orders, enabling developers to build custom trading automation solutions.
image: https://nyria.io/opengraph-image?24622e474356ca3c
json_schemas:
- name: PostV1AlertsRequest
  property_count: 1
  slug: nyria-io-post-v1-alerts-request
jsonld:
- class_count: 1
  name: Nyria Io Context
  property_count: 1
  slug: nyria-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nyria.io requiring an API key.
  name: Nyria MCP Server
  slug: nyria-io-mcp-yml
modified: '2026-12-09'
name: Nyria
nav: Providers
network: true
overview: 'Nyria is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Automation, Alerts, and Brokerage.


  The Nyria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nyria''s developer surface includes changelog, sandbox, authentication, support, pricing, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: Nyria Plans Pricing
  plan_count: 3
  slug: nyria-io-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Nyria API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: nyria-io-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.2
    developer_ergonomics: 60.5
    discoverability: 78.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nyria Authentication
  slug: nyria-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Nyria Domain Security
  slug: nyria-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nyria Vulnerability Disclosure
  slug: nyria-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nyria-io
tags:
- Company
- Trading
- Automation
- Alerts
- Brokerage
website: https://nyria.io
---
