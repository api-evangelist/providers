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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Paper and Beyond Agentic Access
  operation_count: 33
  slug: edgrapi-agentic-access
  summary_line: 33 operations · 4 acting
api_count: 1
apis:
- description: The activist API from Paper and Beyond — 1 operation(s) for activist.
  name: Paper and Beyond Activist API
  phrasing_intents:
  - id: activist_stakes_v1_activist__identifier__get
    intent: List 13D/13G activist stakes
    question: Which activist investors have filed 13D or 13G stakes in a company?
  phrasing_ops: 1
  slug: edgrapi-activist-api
- description: 8-K material events with parsed item codes.
  name: Paper and Beyond Events API
  phrasing_intents:
  - id: events_restatements_v1_events_restatements_get
    intent: Get 8-K restatement events
    question: Which companies filed 8-K item 4.02 recently?
  - id: events_auditor_changes_v1_events_auditor_changes_get
    intent: Get 8-K auditor change events
    question: Which companies changed auditors recently?
  - id: material_events_v1_events__ticker__get
    intent: Get a company's 8-K material events
    question: What material events has a company filed, like earnings or cyber incidents?
  phrasing_ops: 3
  slug: edgrapi-events-api
- description: Filing history & 10-K/10-Q sections.
  name: Paper and Beyond Filings API
  phrasing_intents:
  - id: filings_v1_filings__ticker__get
    intent: List a company's SEC filings
    question: What has a company filed with the SEC, 10-K, 10-Q, 8-K and Form 4?
  - id: filing_sections_v1_sections__ticker__get
    intent: Get narrative sections of a 10-K or 10-Q
    question: What does the Management's Discussion and Analysis of a company's latest 10-K say?
  - id: download_filing_v1_download_get
    intent: Download an EDGAR filing document
    question: How do I download an SEC filing without hitting the SEC's servers?
  - id: formd_latest_v1_formd_latest_get
    intent: List recent private placements (Form D)
    question: What private placements have been filed across all issuers recently?
  - id: formd_issuer_v1_formd__ident__get
    intent: List an issuer's private placements
    question: What private placements has a particular issuer filed?
  phrasing_ops: 5
  slug: edgrapi-filings-api
- description: Financial statements & ratios.
  name: Paper and Beyond Fundamentals API
  phrasing_intents:
  - id: company_v1_company__ticker__get
    intent: Look up a company's profile and CIK
    question: What is the CIK and industry of a ticker like AAPL?
  - id: fundamentals_v1_fundamentals__ticker__get
    intent: Get a company's financial statements
    question: Where do I get the income statement, balance sheet and cash flow for a company?
  - id: ratios_v1_ratios__ticker__get
    intent: Get a company's financial ratios
    question: What are a company's ROE, ROA and debt-to-equity ratios?
  - id: shares_v1_shares__ticker__get
    intent: Get shares outstanding and public float
    question: How many shares are outstanding and floating for a company?
  phrasing_ops: 4
  slug: edgrapi-fundamentals-api
- description: 'US government data beyond the SEC: federal contract opportunities and more.'
  name: Paper and Beyond Government API
  phrasing_intents:
  - id: opportunities_v1_opportunities_get
    intent: List federal contract opportunities
    question: What federal contract opportunities are posted in SAM.gov right now?
  - id: awards_v1_awards_get
    intent: List federal spending awards
    question: Which federal contracts, grants or loans were awarded last year?
  - id: grants_v1_grants_get
    intent: List federal grant opportunities
    question: What federal grant opportunities are open right now?
  - id: congress_feed_v1_congress_get
    intent: List recent congressional stock trades
    question: What did members of Congress buy or sell recently?
  - id: congress_ticker_v1_congress__ticker__get
    intent: List congressional trades in one stock
    question: What did members of Congress do with a particular stock?
  phrasing_ops: 5
  slug: edgrapi-government-api
- description: The holdings API from Paper and Beyond — 1 operation(s) for holdings.
  name: Paper and Beyond Holdings API
  phrasing_intents:
  - id: institutional_holdings_v1_holdings__identifier__get
    intent: Get a fund's 13F holdings
    question: What does Berkshire Hathaway hold in its latest 13F?
  phrasing_ops: 1
  slug: edgrapi-holdings-api
- description: Parsed Form 4 insider trades and the market-wide buy feed.
  name: Paper and Beyond Insider API
  phrasing_intents:
  - id: insider_trades_v1_insider__ticker__get
    intent: Get insider trades and market-wide buys
    question: Which insiders bought or sold shares of a company recently?
  - id: form144_v1_form144__ticker__get
    intent: Get Form 144 intent-to-sell notices
    question: Which insiders filed Form 144 to sell restricted stock?
  phrasing_ops: 2
  slug: edgrapi-insider-api
- description: Health & discovery.
  name: Paper and Beyond Meta API
  phrasing_intents:
  - id: create_free_key_v1_keys_post
    intent: Get a free API key
    question: How do I get a free API key without a card?
  - id: health_health_get
    intent: Check the API health
    question: Is the API up right now?
  phrasing_ops: 2
  slug: edgrapi-meta-api
- description: The reference API from Paper and Beyond — 2 operation(s) for reference.
  name: Paper and Beyond Reference API
  phrasing_intents:
  - id: resolve_entity_v1_resolve_get
    intent: Look up a company by ticker, CIK or CUSIP
    question: What is the CIK and ticker of a company from its CUSIP?
  - id: company_subsidiaries_v1_subsidiaries__ident__get
    intent: List a company's subsidiaries
    question: Which subsidiaries does a company have according to its 10-K?
  phrasing_ops: 2
  slug: edgrapi-reference-api
- description: The search API from Paper and Beyond — 1 operation(s) for search.
  name: Paper and Beyond Search API
  phrasing_intents:
  - id: search_fulltext_v1_search_fulltext_get
    intent: Search SEC filings by full text
    question: How do I search every SEC filing since 2001 for a phrase?
  phrasing_ops: 1
  slug: edgrapi-search-api
- description: Get a signed POST the moment a watched company files.
  name: Paper and Beyond Webhooks API
  phrasing_intents:
  - id: webhook_list_v1_webhooks_get
    intent: List my filing webhooks
    question: Which webhooks am I watching for filings?
  - id: webhook_create_v1_webhooks_post
    intent: Watch filings for tickers with a webhook
    question: How do I get a webhook that fires when a company files an insider Form 4?
  - id: webhook_delete_v1_webhooks__wid__delete
    intent: Delete a filing webhook
    question: How do I stop a webhook from firing for good?
  - id: webhook_test_v1_webhooks__wid__test_post
    intent: Test a webhook endpoint
    question: How can I check my endpoint receives and verifies a signed webhook?
  - id: webhook_deliveries_v1_webhooks__wid__deliveries_get
    intent: Check a webhook's delivery attempts
    question: Did my endpoint receive a webhook delivery, and what status did it return?
  phrasing_ops: 5
  slug: edgrapi-webhooks-api
- description: The xbrl API from Paper and Beyond — 2 operation(s) for xbrl.
  name: Paper and Beyond Xbrl API
  phrasing_intents:
  - id: xbrl_by_accession_v1_xbrl_by_accession__accession__get
    intent: Get all XBRL concepts in one filing
    question: Can I see every tag and value reported in a single 10-K filing?
  - id: xbrl_v1_xbrl__ident__get
    intent: Get a company's full XBRL financials as JSON
    question: Can I get a company's income statement, balance sheet and cash flow as JSON?
  phrasing_ops: 2
  slug: edgrapi-xbrl-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/edgrapi/capabilities/edgrapi-capability-edges.yml
  title: Paper and Beyond Business Capability Map
  type: CapabilityMap
  url: capabilities/edgrapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edgrapi/agentic-access/edgrapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edgrapi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/edgrapi/rate-limits/edgrapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edgrapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edgrapi/plans/edgrapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgrapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edgrapi/rules/edgrapi-rules.yml
  title: ''
  type: Spectral
  url: rules/edgrapi-rules.yml
- group: design
  href: https://artifacts.apis.io/edgrapi/json-ld/edgrapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edgrapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/edgrapi/vocabulary/edgrapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edgrapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/edgrapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edgrapi/data-model/edgrapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edgrapi-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://edgrapi.com/contact
- group: auth
  href: https://artifacts.apis.io/edgrapi/authentication/edgrapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edgrapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/edgrapi/errors/edgrapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edgrapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edgrapi/conformance/edgrapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgrapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edgrapi/llms/edgrapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgrapi-llms.txt
- group: build
  href: https://artifacts.apis.io/edgrapi/mcp/edgrapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/edgrapi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/edgrapi/mcp/edgrapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edgrapi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/edgrapi/well-known/edgrapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgrapi-security.txt
- group: auth
  href: https://artifacts.apis.io/edgrapi/well-known/edgrapi-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgrapi-api-security.txt
- group: agent
  href: https://artifacts.apis.io/edgrapi/well-known/edgrapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgrapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgrapi/hosts/edgrapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgrapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgrapi/vendors/edgrapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgrapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/edgrapi/packages/edgrapi-packages.yml
  title: ''
  type: SDKs
  url: packages/edgrapi-packages.yml
- group: build
  href: https://artifacts.apis.io/edgrapi/packages/edgrapi-packages.yml
  title: ''
  type: Packages
  url: packages/edgrapi-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://edgrapi.com/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.edgrapi.com</code
- group: auth
  href: https://artifacts.apis.io/edgrapi/security/edgrapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edgrapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edgrapi/security/edgrapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgrapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgrapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://edgrapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://edgrapi.com/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://edgrapi.com/docs
- group: operate
  title: ''
  type: Support
  url: https://edgrapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://edgrapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://edgrapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://edgrapi.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgrapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgrapi.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/edgrapi/workspace
- group: commercial
  href: https://artifacts.apis.io/edgrapi/terms/edgrapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edgrapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edgrapi/privacy/edgrapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edgrapi-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://edgrapi.com/.well-known/agent-skills/index.json
created: '2026-10-16'
description: Paper and Beyond provides a US Government Data API for developers and AI agents, aggregating data from SAM.gov contracts, USAspending awards, Grants.gov, Congress trades, and SEC EDGAR into a single JSON schema. The service offers a hosted MCP server with a free tier, no credit card required, and supports REST access. It targets AI agents and developers needing comprehensive federal data via a unified API.
finops:
- has_sources: true
  method: derived
  name: Paper and Beyond Finops
  primary_unit: subscription
  service_category: ''
  slug: edgrapi-finops
  template: false
image: https://edgrapi.com/static/og-edgrapi.png
jsonld:
- class_count: 2
  name: Edgrapi Context
  property_count: 6
  slug: edgrapi-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.edgrapi.com requiring an API key.
  name: Paper and Beyond MCP Server
  slug: edgrapi-mcp-yml
modified: '2026-10-16'
name: Paper and Beyond
nav: Providers
network: true
overview: 'Paper and Beyond publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Activist API, Events API, Filings API, and 9 more. Tagged areas include Company, Data, Government, and Artificial Intelligence.


  The Paper and Beyond catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paper and Beyond''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Paper and Beyond Plans Pricing
  plan_count: 8
  slug: edgrapi-plans-pricing
- name: Paper and Beyond Price Estimates
  plan_count: 0
  slug: edgrapi-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: Paper and Beyond Rate Limits
  slug: edgrapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Paper and Beyond API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: edgrapi-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.09
  coverage:
    artifact_dirs: 35
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 47.6
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 47.6
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edgrapi/edgrapi-2026-11-03T131314.png
security:
- kind: authentication
  name: Paper and Beyond Authentication
  slug: edgrapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Paper and Beyond Domain Security
  slug: edgrapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paper and Beyond Vulnerability Disclosure
  slug: edgrapi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: edgrapi-webhook-create-test-delete
  slug: edgrapi-webhook-create-test-delete
  url: https://artifacts.apis.io/edgrapi/skills/edgrapi-webhook-create-test-delete.md
slug: edgrapi
tags:
- Company
- Data
- Government
- Artificial Intelligence
website: https://edgrapi.com/
---
