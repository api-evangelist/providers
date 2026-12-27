---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 2
  name: Bosco Labs Agentic Access
  operation_count: 41
  slug: boscolabs-dev-agentic-access
  summary_line: 41 operations · 35 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP) exposing the planner, check_counterparty, run_records_plan and free LEI and SEC company lookups; every data tool as its own MCP tool at /mcp?tools=all, a Claude con
  name: Bosco Labs MCP Server
  slug: bosco-labs-mcp-server
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Clinical Trials API from Bosco Labs, for clinical trials.
  name: Bosco Labs Clinical Trials API
  slug: boscolabs-dev-clinical-trials-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Company Accounts API from Bosco Labs, for company accounts.
  name: Bosco Labs Company Accounts API
  slug: boscolabs-dev-company-accounts-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Company Check API from Bosco Labs, for company check.
  name: Bosco Labs Company Check API
  slug: boscolabs-dev-company-check-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Company Hiring Signals API from Bosco Labs, for company hiring signals.
  name: Bosco Labs Company Hiring Signals API
  slug: boscolabs-dev-company-hiring-signals-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Counterparty Check API from Bosco Labs, for counterparty check.
  name: Bosco Labs Counterparty Check API
  slug: boscolabs-dev-counterparty-check-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Credits API from Bosco Labs, for credits.
  name: Bosco Labs Credits API
  slug: boscolabs-dev-credits-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Dod Contract Awards API from Bosco Labs, for dod contract awards.
  name: Bosco Labs Dod Contract Awards API
  slug: boscolabs-dev-dod-contract-awards-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Drug Safety API from Bosco Labs, for drug safety.
  name: Bosco Labs Drug Safety API
  slug: boscolabs-dev-drug-safety-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Dutch Address Lookup API from Bosco Labs, for dutch address lookup.
  name: Bosco Labs Dutch Address Lookup API
  slug: boscolabs-dev-dutch-address-lookup-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Dutch Case Law API from Bosco Labs, for dutch case law.
  name: Bosco Labs Dutch Case Law API
  slug: boscolabs-dev-dutch-case-law-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Esef Annual Reports API from Bosco Labs, for esef annual reports.
  name: Bosco Labs Esef Annual Reports API
  slug: boscolabs-dev-esef-annual-reports-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Eu Law Lookup API from Bosco Labs, for eu law lookup.
  name: Bosco Labs Eu Law Lookup API
  slug: boscolabs-dev-eu-law-lookup-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Eu Rates Inflation API from Bosco Labs, for eu rates inflation.
  name: Bosco Labs Eu Rates Inflation API
  slug: boscolabs-dev-eu-rates-inflation-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Eu Tenders API from Bosco Labs, for eu tenders.
  name: Bosco Labs Eu Tenders API
  slug: boscolabs-dev-eu-tenders-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Health API from Bosco Labs, for health.
  name: Bosco Labs Health API
  slug: boscolabs-dev-health-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Identifier Resolver API from Bosco Labs, for identifier resolver.
  name: Bosco Labs Identifier Resolver API
  slug: boscolabs-dev-identifier-resolver-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Keys API from Bosco Labs, for keys.
  name: Bosco Labs Keys API
  slug: boscolabs-dev-keys-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Me API from Bosco Labs, for me.
  name: Bosco Labs Me API
  slug: boscolabs-dev-me-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The National Law Lookup API from Bosco Labs, for national law lookup.
  name: Bosco Labs National Law Lookup API
  slug: boscolabs-dev-national-law-lookup-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Package Vulns API from Bosco Labs, for package vulns.
  name: Bosco Labs Package Vulns API
  slug: boscolabs-dev-package-vulns-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Plan API from Bosco Labs, for plan.
  name: Bosco Labs Plan API
  slug: boscolabs-dev-plan-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Product Recalls API from Bosco Labs, for product recalls.
  name: Bosco Labs Product Recalls API
  slug: boscolabs-dev-product-recalls-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Run API from Bosco Labs, for run.
  name: Bosco Labs Run API
  slug: boscolabs-dev-run-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sanctions Screening API from Bosco Labs, for sanctions screening.
  name: Bosco Labs Sanctions Screening API
  slug: boscolabs-dev-sanctions-screening-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sec Company Financials API from Bosco Labs, for sec company financials.
  name: Bosco Labs Sec Company Financials API
  slug: boscolabs-dev-sec-company-financials-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sec Company Screen API from Bosco Labs, for sec company screen.
  name: Bosco Labs Sec Company Screen API
  slug: boscolabs-dev-sec-company-screen-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sec Filings Feed API from Bosco Labs, for sec filings feed.
  name: Bosco Labs Sec Filings Feed API
  slug: boscolabs-dev-sec-filings-feed-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sec Insider Trades API from Bosco Labs, for sec insider trades.
  name: Bosco Labs Sec Insider Trades API
  slug: boscolabs-dev-sec-insider-trades-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Sec Ownership API from Bosco Labs, for sec ownership.
  name: Bosco Labs Sec Ownership API
  slug: boscolabs-dev-sec-ownership-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Tariff Lookup API from Bosco Labs, for tariff lookup.
  name: Bosco Labs Tariff Lookup API
  slug: boscolabs-dev-tariff-lookup-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Tools API from Bosco Labs, for tools.
  name: Bosco Labs Tools API
  slug: boscolabs-dev-tools-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Uk New Companies API from Bosco Labs, for uk new companies.
  name: Bosco Labs Uk New Companies API
  slug: boscolabs-dev-uk-new-companies-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Us Federal Awards API from Bosco Labs, for us federal awards.
  name: Bosco Labs Us Federal Awards API
  slug: boscolabs-dev-us-federal-awards-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Us Federal Rules API from Bosco Labs, for us federal rules.
  name: Bosco Labs Us Federal Rules API
  slug: boscolabs-dev-us-federal-rules-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Us House Trades API from Bosco Labs, for us house trades.
  name: Bosco Labs Us House Trades API
  slug: boscolabs-dev-us-house-trades-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Vat Iban Check API from Bosco Labs, for vat iban check.
  name: Bosco Labs Vat Iban Check API
  slug: boscolabs-dev-vat-iban-check-api
- baseURL: https://api.boscolabs.dev
  baseurl_source: declared
  description: The Wallet Screening API from Bosco Labs, for wallet screening.
  name: Bosco Labs Wallet Screening API
  slug: boscolabs-dev-wallet-screening-api
artifact_total: 51
common:
- group: agent
  href: https://artifacts.apis.io/boscolabs-dev/agentic-access/boscolabs-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boscolabs-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/boscolabs-dev/rate-limits/boscolabs-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boscolabs-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boscolabs-dev/plans/boscolabs-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boscolabs-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/rules/boscolabs-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/boscolabs-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/json-ld/boscolabs-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boscolabs-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/vocabulary/boscolabs-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boscolabs-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boscolabs-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/data-model/boscolabs-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boscolabs-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/conventions/boscolabs-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boscolabs-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/boscolabs-dev/security/boscolabs-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boscolabs-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boscolabs-dev/scopes/boscolabs-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boscolabs-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://boscolabs.dev/api.html
- group: operate
  title: ''
  type: StatusPage
  url: https://boscolabs.dev/status.html
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/lifecycle/boscolabs-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boscolabs-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/errors/boscolabs-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/boscolabs-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/errors/boscolabs-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boscolabs-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boscolabs-dev/conformance/boscolabs-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boscolabs-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/boscolabs-dev/overlays/boscolabs-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/boscolabs-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/boscolabs-dev/llms/boscolabs-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boscolabs-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/boscolabs-dev/a2a/boscolabs-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boscolabs-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/boscolabs-dev/mcp/boscolabs-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/boscolabs-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/boscolabs-dev/mcp/boscolabs-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boscolabs-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boscolabs-dev/well-known/boscolabs-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boscolabs-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/boscolabs-dev/hosts/boscolabs-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boscolabs-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/boscolabs-dev/integrations/boscolabs-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boscolabs-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/boscolabs-dev/vendors/boscolabs-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boscolabs-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/boscolabs-dev/packages/boscolabs-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/boscolabs-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/boscolabs-dev/packages/boscolabs-dev-packages.yml
  title: ''
  type: Packages
  url: packages/boscolabs-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/boscolabs-dev/authentication/boscolabs-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boscolabs-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://boscolabs.dev/
- group: auth
  href: https://artifacts.apis.io/boscolabs-dev/security/boscolabs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boscolabs-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://boscolabs.dev/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.boscolabs.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://boscolabs.dev/api.html#key
- group: start
  title: ''
  type: SignUp
  url: https://boscolabs.dev/api.html#key
- group: start
  title: ''
  type: Login
  url: https://boscolabs.dev/account.html
- group: commercial
  title: ''
  type: Pricing
  url: https://boscolabs.dev/api.html
- group: company
  title: ''
  type: Blog
  url: https://boscolabs.dev/blog/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bosco-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Bosco-Labs/bosco-labs-data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boscolabs.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boscolabs.dev/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://boscolabs.dev/privacy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://boscolabs.dev/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://boscolabs.dev/privacy.html
created: '2026-12-24'
description: Bosco Labs is a Netherlands-based provider of official-source data tools for AI agents and analysts. Its HTTP API, remote MCP server, A2A agent and Apify Actors return typed JSON with a source link on every row, covering company checks against national company registers and the LEI record (register status, insolvency, filed accounts, VAT and IBAN), official sanctions lists, SEC EDGAR filings, insider trades, 13F holdings and XBRL financials, EU, UK and Dutch law, EU tenders, US federal awards, ECB rates and euro inflation, clinical trials, drug safety, recalls, tariffs and package vulnerabilities. Calls are paid with prepaid credits or per call in USDC via x402, and a free planner turns a question into the exact call and its maximum price.
image: https://boscolabs.dev/logo-512.png
jsonld:
- class_count: 2
  name: Boscolabs Dev Context
  property_count: 6
  slug: boscolabs-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.boscolabs.dev over streamable HTTP requiring an API key; 6 tools listed.
  name: Bosco Labs data API
  slug: bosco-labs-data-api
modified: '2026-12-24'
name: Bosco Labs
nav: Providers
network: true
overview: 'Bosco Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Clinical Trials API, Company Accounts API, Company Check API, and 35 more. Tagged areas include Company, Official Records, KYB, Sanctions Screening, and SEC EDGAR.


  The Bosco Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bosco Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 38 more developer resources.'
plans:
- name: Bosco Labs Plans Pricing
  plan_count: 5
  slug: boscolabs-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 7
  name: Bosco Labs Rate Limits
  slug: boscolabs-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Bosco Labs API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 8
  slug: boscolabs-dev-rules
scopes:
- name: Bosco Labs Scopes
  scope_count: 1
  slug: boscolabs-dev-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 20.6
      score: 47.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Bosco Labs Authentication
  slug: boscolabs-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Bosco Labs Domain Security
  slug: boscolabs-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bosco Labs Trust Center
  slug: boscolabs-dev-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: counterparty-kyb-check
  slug: boscolabs-dev-counterparty-kyb-check
  url: https://artifacts.apis.io/boscolabs-dev/skills/boscolabs-dev-counterparty-kyb-check.md
- name: plan-and-run-records-query
  slug: boscolabs-dev-plan-and-run-records-query
  url: https://artifacts.apis.io/boscolabs-dev/skills/boscolabs-dev-plan-and-run-records-query.md
- name: sanctions-screening
  slug: boscolabs-dev-sanctions-screening
  url: https://artifacts.apis.io/boscolabs-dev/skills/boscolabs-dev-sanctions-screening.md
slug: boscolabs-dev
tags:
- Company
- Official Records
- KYB
- Sanctions Screening
- SEC EDGAR
- Company Registers
- Legal Data
- MCP
- x402
- AI Agents
- Compliance
website: https://boscolabs.dev/
---
