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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nomior Agentic Access
  operation_count: 91
  slug: nomior-com-agentic-access
  summary_line: 91 operations
api_count: 1
apis:
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Public records outside filings joined to listed companies: state WARN Act layoff notices (via Big Local News), daily views of a company''s English Wikipedia article, and US patent grants and applicatio'
  name: Nomior Alternative data API
  slug: nomior-com-alternative-data-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Company directory: search the coverage universe and fetch a company profile.'
  name: Nomior Companies API
  slug: nomior-com-companies-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'One SEC filing by accession: form, dates and EDGAR links, with the parsed Form 4 rows, XBRL facts, 13D/G or 13F summary held for it.'
  name: Nomior Filings API
  slug: nomior-com-filings-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Point-in-time fundamentals from SEC filings: annual history, LTM, and labeled forward estimates.'
  name: Nomior Financials API
  slug: nomior-com-financials-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Public government records joined to listed companies: company-affiliated PAC contributions (FEC), and congressional periodic transaction reports on deployments that serve them.'
  name: Nomior Government API
  slug: nomior-com-government-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'SEC Form 4 insider transactions: open-market buys and sells, plan sales, ownership changes.'
  name: Nomior Insider API
  slug: nomior-com-insider-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Clustered market-news stories as headline metadata: title, source, link, linked tickers, popularity. Never article bodies.'
  name: Nomior News API
  slug: nomior-com-news-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'One record per person or filer across SEC insider filings, 13F books, 13D/G stakes and the congressional roster: name search and a person page.'
  name: Nomior People API
  slug: nomior-com-people-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Institutional 13F disclosures: tracked manager portfolios and their reported holdings.'
  name: Nomior Portfolios API
  slug: nomior-com-portfolios-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Coverage metadata: universes, sectors, snapshot freshness. Check here before bulk queries.'
  name: Nomior Reference API
  slug: nomior-com-reference-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: Nomior-computed composite and factor scores with archetype classification, per published snapshot.
  name: Nomior Scores API
  slug: nomior-com-scores-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: Filter the scored universe by market cap, scores, sector, and speculative flag.
  name: Nomior Screener API
  slug: nomior-com-screener-api
- baseURL: https://invest.nomior.com
  baseurl_source: declared
  description: 'Crypto tokens: identities, Nomior crypto factor scores, and on-chain / supply facts from the published crypto snapshot.'
  name: Nomior Tokens API
  slug: nomior-com-tokens-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/nomior-com/capabilities/nomior-com-capability-edges.yml
  title: Nomior Business Capability Map
  type: CapabilityMap
  url: capabilities/nomior-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nomior-com/agentic-access/nomior-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nomior-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nomior-com/rules/nomior-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nomior-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nomior-com/json-ld/nomior-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nomior-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nomior-com/vocabulary/nomior-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nomior-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nomior-com/data-model/nomior-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nomior-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nomior-com/errors/nomior-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nomior-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nomior-com/conformance/nomior-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomior-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nomior-com/llms/nomior-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomior-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nomior-com/well-known/nomior-com-memory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nomior-com-memory-security.txt
- group: agent
  href: https://artifacts.apis.io/nomior-com/well-known/nomior-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomior-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomior-com/hosts/nomior-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomior-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomior-com/vendors/nomior-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomior-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nomior-com/authentication/nomior-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nomior-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nomior-com/security/nomior-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomior-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomior.com/
- group: other
  title: ''
  type: Image
  url: https://nomior.com/og.png
created: '2026-11-19'
description: Nomior builds sourced data for AI and serves it over MCP, offering primary‑source information for global equities, corporate meeting memory, code and chat. Their platform provides Invest, Memory and other applications that deliver transparent, source‑attributed answers, enabling intelligent agents to access verified data across finance and knowledge domains.
image: https://nomior.com/og.png
json_schemas:
- name: Changes
  property_count: 5
  slug: nomior-com-changes
- name: CompanyScoresV2
  property_count: 15
  slug: nomior-com-company-scores-v2
- name: MarketConditions
  property_count: 21
  slug: nomior-com-market-conditions
- name: SecFiling
  property_count: 17
  slug: nomior-com-sec-filing
- name: Signals
  property_count: 9
  slug: nomior-com-signals
- name: TradeSearchResult
  property_count: 8
  slug: nomior-com-trade-search-result
jsonld:
- class_count: 120
  name: Nomior Com Context
  property_count: 436
  slug: nomior-com-context
layout: provider
modified: '2026-11-19'
name: Nomior
nav: Providers
network: true
overview: 'Nomior publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Alternative data API, Companies API, Filings API, and 10 more. Tagged areas include Company, Artificial Intelligence, Data, Finance, and Knowledge.


  The Nomior catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nomior''s developer surface includes authentication and 16 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nomior API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 13
  slug: nomior-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 33.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nomior Authentication
  slug: nomior-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nomior Domain Security
  slug: nomior-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nomior-com
tags:
- Company
- Artificial Intelligence
- Data
- Finance
- Knowledge
website: https://nomior.com/
---
