---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 235
  human_in_the_loop: 9
  name: Firstrade Securities Inc. Agentic Access
  operation_count: 350
  slug: firstrade-agentic-access
  summary_line: 350 operations · 235 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: 'Access to Firstrade account data is available through the Plaid financial data aggregation platform. Plaid supports four product categories for Firstrade: Assets (consolidated balance summaries and as'
  name: Firstrade Account Data API (via Plaid)
  slug: firstrade-account-data-api-via-plaid
- baseURL: https://production.plaid.com
  baseurl_source: declared
  description: The Plaid API
  name: Firstrade Plaid API
  slug: firstrade-plaid-api
artifact_total: 25
asyncapis:
- description: ''
  name: Firstrade Webhooks
  slug: firstrade-webhooks
collections:
- collection_type: open
  name: Firstrade Unofficial Account API
  slug: open-firstrade-account-api
- collection_type: open
  name: Firstrade Unofficial Account Authentication API
  slug: open-firstrade-authentication-api
- collection_type: open
  name: Firstrade Unofficial Account Market Data API
  slug: open-firstrade-market-data-api
- collection_type: open
  name: Firstrade Unofficial Account Orders API
  slug: open-firstrade-orders-api
- collection_type: open
  name: Firstrade Unofficial Account Watchlist API
  slug: open-firstrade-watchlist-api
common:
- group: commercial
  href: https://artifacts.apis.io/firstrade/plans/firstrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firstrade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firstrade/rules/firstrade-rules.yml
  title: ''
  type: Spectral
  url: rules/firstrade-rules.yml
- group: design
  href: https://artifacts.apis.io/firstrade/json-ld/firstrade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firstrade-context.jsonld
- group: design
  href: https://artifacts.apis.io/firstrade/vocabulary/firstrade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firstrade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firstrade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firstrade/asyncapi/firstrade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/firstrade-webhooks.yml
- group: design
  href: https://artifacts.apis.io/firstrade/data-model/firstrade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firstrade-data-model.yml
- group: operate
  href: https://artifacts.apis.io/firstrade/changelog/firstrade-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/firstrade-changelog.yml
- group: design
  href: https://artifacts.apis.io/firstrade/conventions/firstrade-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/firstrade-conventions.yml
- group: design
  href: https://artifacts.apis.io/firstrade/conventions/firstrade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firstrade-conventions.yml
- group: start
  href: https://artifacts.apis.io/firstrade/sandbox/firstrade-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/firstrade-sandbox.yml
- group: design
  href: https://artifacts.apis.io/firstrade/errors/firstrade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firstrade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firstrade/conformance/firstrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstrade-conformance.yml
- group: auth
  href: https://artifacts.apis.io/firstrade/well-known/firstrade-help-firstrade-info-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firstrade-help-firstrade-info-security.txt
- group: agent
  href: https://artifacts.apis.io/firstrade/well-known/firstrade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firstrade-well-known.yml
- group: other
  href: https://artifacts.apis.io/firstrade/hosts/firstrade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstrade-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstrade/vendors/firstrade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firstrade-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signup.firstrade.com/apply/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.firstrade.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.firstrade.info/en/articles/15771131-getting-started-with-mobile-trading
- group: docs
  title: ''
  type: Documentation
  url: https://help.en-us.firstrade.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firstrade
- group: auth
  href: https://artifacts.apis.io/firstrade/scopes/firstrade-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/firstrade-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/firstrade/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: commercial
  href: https://artifacts.apis.io/firstrade/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/firstrade/capabilities/firstrade-capability-edges.yml
  title: Firstrade Business Capability Map
  type: CapabilityMap
  url: capabilities/firstrade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firstrade/agentic-access/firstrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firstrade-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firstrade/security/firstrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstrade-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/firstrade/authentication/firstrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firstrade-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.firstrade.com/
- group: other
  title: ''
  type: Trading
  url: https://www.firstrade.com/trading
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firstrade.com/trading/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.firstrade.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstrade.com/content/en-us/aboutus/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstrade.com/content/en-us/aboutus/termsofuse
- group: company
  title: ''
  type: PressCenter
  url: https://www.firstrade.com/press
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/firstrade-invest-trade/id405325225
- group: other
  title: ''
  type: OpenBankingTracker
  url: https://www.openbankingtracker.com/provider/firstrade
- group: build
  title: ''
  type: PlaidIntegration
  url: https://plaid.com/institutions/firstrade/
- group: commercial
  href: https://artifacts.apis.io/firstrade/terms/firstrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firstrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firstrade/privacy/firstrade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firstrade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firstrade/eligibility/firstrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firstrade-eligibility.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract extraction.
  evidence:
  - status: 200
    url: https://www.firstrade.com/resources/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Firstrade Securities is a commission-free online brokerage offering trading in stocks, ETFs, options, mutual funds, and fixed income securities with no account minimums and no inactivity fees. Firstrade does not publish an official public REST API; programmatic account access is available through the Plaid financial data aggregator, which supports account balance retrieval, transaction history, investment holdings, and asset reports for Firstrade accounts. Community-developed unofficial Python SDKs also exist for session- based automation but are not affiliated with or endorsed by Firstrade.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firstrade.png
json_schemas:
- name: BetaPartnerCustomerV1CreateRequest
  property_count: 17
  slug: firstrade-beta-partner-customer-v1-create-request
- name: CraReportCreateRequest
  property_count: 13
  slug: firstrade-cra-report-create-request
- name: LinkTokenCreateRequest
  property_count: 48
  slug: firstrade-link-token-create-request
- name: PartnerCustomerCreateRequest
  property_count: 18
  slug: firstrade-partner-customer-create-request
- name: SignalEvaluateRequest
  property_count: 14
  slug: firstrade-signal-evaluate-request
- name: TransferAuthorizationCreateRequest
  property_count: 27
  slug: firstrade-transfer-authorization-create-request
jsonld:
- class_count: 120
  name: Firstrade Context
  property_count: 259
  slug: firstrade-context
layout: provider
modified: '2026-06-13'
name: Firstrade Securities Inc.
nav: Providers
network: true
overview: 'Firstrade Securities Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Firstrade Plaid API, and 1 more. Tagged areas include Brokerage, Commission-Free Trading, Stocks, ETFs, and Options.


  The Firstrade Securities Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Firstrade Securities Inc.''s developer surface includes changelog, sandbox, signup flow, engineering blog, getting-started guide, documentation, authentication, and 35 more developer resources.'
plans:
- name: Firstrade Securities Inc. Plans Pricing
  plan_count: 1
  slug: firstrade-plans-pricing
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Firstrade Securities Inc. API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 13
  slug: firstrade-rules
scopes:
- name: Firstrade Securities Inc. Scopes
  scope_count: 11
  slug: firstrade-scopes
  summary_line: 11 scopes · clientCredentials
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.4
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.1
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 50.6
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/firstrade/firstrade-2026-06-20T181243.png
security:
- kind: authentication
  name: Firstrade Securities Inc. Authentication
  slug: firstrade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Firstrade Securities Inc. Domain Security
  slug: firstrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: firstrade-asset-report-create-and-retrieve
  slug: firstrade-asset-report-create-and-retrieve
  url: https://artifacts.apis.io/firstrade/skills/firstrade-asset-report-create-and-retrieve.md
slug: firstrade
tags:
- Brokerage
- Commission-Free Trading
- Stocks
- ETFs
- Options
- Mutual Funds
- Fixed Income
- Retirement
- IRA
- Investing
- Finance
- Open Banking
- Financial Services
website: https://www.firstrade.com/
---
