---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 1
  name: Nteli Agentic Access
  operation_count: 177
  slug: nteli-io-agentic-access
  summary_line: 177 operations · 85 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Aftermarket API from Nteli, for aftermarket.
  name: Nteli Aftermarket API
  slug: nteli-io-aftermarket-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Channel API from Nteli, for channel.
  name: Nteli Channel API
  slug: nteli-io-channel-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Configurations API from Nteli, for configurations.
  name: Nteli Configurations API
  slug: nteli-io-configurations-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Deal Desk API from Nteli, for deal desk.
  name: Nteli Deal Desk API
  slug: nteli-io-deal-desk-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Eco API from Nteli, for eco.
  name: Nteli Eco API
  slug: nteli-io-eco-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Events API from Nteli, for events.
  name: Nteli Events API
  slug: nteli-io-events-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Governance API from Nteli, for governance.
  name: Nteli Governance API
  slug: nteli-io-governance-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Insights API from Nteli, for insights.
  name: Nteli Insights API
  slug: nteli-io-insights-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Ledger API from Nteli, for ledger.
  name: Nteli Ledger API
  slug: nteli-io-ledger-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Me API from Nteli, for me.
  name: Nteli Me API
  slug: nteli-io-me-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Models API from Nteli, for models.
  name: Nteli Models API
  slug: nteli-io-models-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Negotiations API from Nteli, for negotiations.
  name: Nteli Negotiations API
  slug: nteli-io-negotiations-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Order Packets API from Nteli, for order packets.
  name: Nteli Order Packets API
  slug: nteli-io-order-packets-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Price Book API from Nteli, for price book.
  name: Nteli Price Book API
  slug: nteli-io-price-book-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Price governance (add-on) API from Nteli, for price governance (add-on).
  name: Nteli Price governance (add-on) API
  slug: nteli-io-price-governance-add-on-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Quotes API from Nteli, for quotes.
  name: Nteli Quotes API
  slug: nteli-io-quotes-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Rebates Commissions API from Nteli, for rebates commissions.
  name: Nteli Rebates Commissions API
  slug: nteli-io-rebates-commissions-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Rule watch API from Nteli, for rule watch.
  name: Nteli Rule watch API
  slug: nteli-io-rule-watch-api
- baseURL: https://quote.nteli.io/api/v1
  baseurl_source: declared
  description: The Add Ons API from Nteli, for add ons.
  name: Nteli Add Ons API
  slug: nteli-io-add-ons-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/nteli-io/agentic-access/nteli-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nteli-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nteli-io/plans/nteli-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nteli-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/rules/nteli-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nteli-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/json-ld/nteli-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nteli-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nteli-io/vocabulary/nteli-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nteli-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/data-model/nteli-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nteli-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/conventions/nteli-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nteli-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/conventions/nteli-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nteli-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/nteli-io/sandbox/nteli-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nteli-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/nteli-io/lifecycle/nteli-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nteli-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/lifecycle/nteli-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nteli-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/errors/nteli-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nteli-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nteli-io/conformance/nteli-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nteli-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nteli-io/overlays/nteli-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nteli-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nteli-io/llms/nteli-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nteli-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nteli-io/a2a/nteli-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nteli-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nteli-io/well-known/nteli-io-quote-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nteli-io-quote-security.txt
- group: agent
  href: https://artifacts.apis.io/nteli-io/well-known/nteli-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nteli-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nteli-io/hosts/nteli-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nteli-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nteli-io/integrations/nteli-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nteli-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nteli-io/vendors/nteli-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nteli-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nteli-io/authentication/nteli-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nteli-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nteli-io/scopes/nteli-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nteli-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nteli-io/security/nteli-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nteli-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nteli.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nteli.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nteli.io/claude
- group: commercial
  title: ''
  type: Pricing
  url: https://nteli.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://nteli.io/support
- group: start
  title: ''
  type: Login
  url: https://quote.nteli.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nteli.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nteli.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nteli.io/llms.txt
created: '2026-12-25'
description: Nteli (Nteli LLC, nteli.io) is a Quote-to-Order company for specialty and configure-to-order manufacturers, selling direct and through dealers and distributors, and a Salesforce Premier Partner based in Austin, TX. Its Nteli Quoting agent pricing engine turns RFQs, specs and emails into sized, standards-checked and priced quotes against a customer's own rules and price book, usable in the web app or as a connector in Claude (remote MCP at quote.nteli.io/mcp) and ChatGPT; Nteli also settles channel claims such as ship-and-debit and offers Salesforce CPQ, Revenue Cloud and quote-to-cash consulting.
image: https://nteli.io/og.png
jsonld:
- class_count: 6
  name: Nteli Io Context
  property_count: 50
  slug: nteli-io-context
layout: provider
modified: '2026-12-25'
name: Nteli
nav: Providers
network: true
overview: 'Nteli publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Aftermarket API, Channel API, Configurations API, and 16 more. Tagged areas include Company, CPQ, Quoting, Manufacturing, and Quote-to-Cash.


  The Nteli catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nteli''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, and 27 more developer resources.'
plans:
- name: Nteli Plans Pricing
  plan_count: 3
  slug: nteli-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Nteli Rate Limits
  slug: nteli-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Nteli API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: nteli-io-rules
scopes:
- name: Nteli Scopes
  scope_count: 22
  slug: nteli-io-scopes
  summary_line: 22 scopes · clientCredentials
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.6
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 59.5
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 16.7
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
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Nteli Authentication
  slug: nteli-io-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nteli Domain Security
  slug: nteli-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nteli-io
tags:
- Company
- CPQ
- Quoting
- Manufacturing
- Quote-to-Cash
- Salesforce
- MCP
- Pricing
- Channel Revenue Management
website: https://nteli.io/
---
