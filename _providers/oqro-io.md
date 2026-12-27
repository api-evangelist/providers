---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Free · Self-serve signup (API key required)
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - https://oqro.io/pricing
  - https://oqro.io/docs/api
  - https://oqro.io/openapi.json
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OQRO Agentic Access
  operation_count: 41
  slug: oqro-io-agentic-access
  summary_line: 41 operations
api_count: 1
apis:
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: 'Returns disclosure baskets: companies that insiders, members of Congress and funds reported buying, held under a written rule and measured against the S&P 500.'
  name: OQRO Baskets API
  slug: oqro-io-baskets-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns upcoming S&P 500 earnings dates, US economic releases, SEC filing deadlines, dividends and stock splits.
  name: OQRO Calendar API
  slug: oqro-io-calendar-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Finds covered companies and returns their profile, filings context, owners, fund holders, executive pay, revenue breakdown, risk factors, SEC enforcement, patents and a dated timeline, with sources.
  name: OQRO Companies API
  slug: oqro-io-companies-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns the same company facts for two covered companies side by side.
  name: OQRO Compare API
  slug: oqro-io-compare-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns stock transactions disclosed by members of Congress in House and Senate periodic transaction reports, newest first.
  name: OQRO Congress Trades API
  slug: oqro-io-congress-trades-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns prime federal contract awards from USAspending.gov mapped to covered public companies.
  name: OQRO Contracts API
  slug: oqro-io-contracts-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns the main US economic figures at their latest official release, and the history of official series such as Treasury yields, the fed funds rate, CPI, payrolls, exchange rates and central bank po
  name: OQRO Economy API
  slug: oqro-io-economy-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns position changes disclosed in SEC Form 13F by the managers OQRO follows.
  name: OQRO Fund Moves API
  slug: oqro-io-fund-moves-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns SEC Form 4 insider trades and Form 144 notices of planned sales, newest filing first.
  name: OQRO Insider Trades API
  slug: oqro-io-insider-trades-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Ranks members of Congress or insiders by how their disclosed purchases did against the S&P 500 after they were reported.
  name: OQRO Leaderboard API
  slug: oqro-io-leaderboard-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns federal lobbying spending for a company from Lobbying Disclosure Act reports.
  name: OQRO Lobbying API
  slug: oqro-io-lobbying-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns daily, weekly or monthly closing prices for a company next to the S&P 500.
  name: OQRO Prices API
  slug: oqro-io-prices-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Ranks covered companies on one figure from their own SEC reports, such as buybacks, revenue growth or cash.
  name: OQRO Rankings API
  slug: oqro-io-rankings-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Filters and sorts covered companies on published price and financial figures.
  name: OQRO Screen API
  slug: oqro-io-screen-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns yearly statistics on insider buying from SEC Form 4 and on stock trades reported by members of Congress.
  name: OQRO Stats API
  slug: oqro-io-stats-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns roll-call votes members of Congress cast within 30 days of their own trades, on bills that touch the traded company.
  name: OQRO Votes Near Trades API
  slug: oqro-io-votes-near-trades-api
- description: The primary OQRO API providing disclosures and data.
  name: OQRO API
  slug: oqro-io-main-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Lists covered companies whose English Wikipedia article is being read far more than usual.
  name: OQRO Attention API
  slug: oqro-io-attention-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Exports disclosure events as a CSV file, with the official source and OQRO page on every row.
  name: OQRO Export API
  slug: oqro-io-export-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns Federal Register and presidential documents that name covered companies, each with its official link.
  name: OQRO Government Documents API
  slug: oqro-io-government-documents-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns mergers and acquisitions read from the SEC 8-K filings of covered companies, and the published developments of one deal with quoted filing passages.
  name: OQRO M&A API
  slug: oqro-io-ma-api
- baseURL: https://oqro.io/api/v1
  baseurl_source: declared
  description: Returns bills a member of the current Congress sponsored or cosponsored, with their latest action.
  name: OQRO Member Bills API
  slug: oqro-io-member-bills-api
artifact_total: 35
common:
- group: operate
  href: https://artifacts.apis.io/oqro-io/rate-limits/oqro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oqro-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/oqro-io/conventions/oqro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oqro-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oqro-io/scopes/oqro-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oqro-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://oqro.io/developers#versioning
- group: design
  href: https://artifacts.apis.io/oqro-io/lifecycle/oqro-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oqro-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/oqro-io/mcp/oqro-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oqro-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oqro-io/mcp/oqro-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oqro-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oqro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/oqro-io/integrations/oqro-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oqro-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oqro-io/capabilities/oqro-io-capability-edges.yml
  title: OQRO Business Capability Map
  type: X-CapabilityMap
  url: capabilities/oqro-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oqro-io/agentic-access/oqro-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oqro-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oqro-io/plans/oqro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oqro-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oqro-io/rules/oqro-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oqro-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oqro-io/json-ld/oqro-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oqro-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/oqro-io/vocabulary/oqro-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oqro-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oqro-io/data-model/oqro-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oqro-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/LdwS123/oqro-mcp/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/oqro-io/errors/oqro-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oqro-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oqro-io/conformance/oqro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oqro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oqro-io/llms/oqro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oqro-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/oqro-io/well-known/oqro-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oqro-io-security.txt
- group: agent
  href: https://artifacts.apis.io/oqro-io/well-known/oqro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oqro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oqro-io/hosts/oqro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oqro-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/oqro-io/vendors/oqro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oqro-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://oqro.io/app/news
- group: auth
  href: https://artifacts.apis.io/oqro-io/authentication/oqro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oqro-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oqro-io/security/oqro-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oqro-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oqro-io/security/oqro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oqro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oqro.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oqro.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://oqro.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://oqro.io/learn/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://oqro.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://oqro.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oqro.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oqro.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://oqro.io/signup
- group: start
  title: ''
  type: Login
  url: https://oqro.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://oqro.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://oqro.io/developers
- group: operate
  title: ''
  type: HelpCenter
  url: https://oqro.io/help
- group: operate
  title: ''
  type: Support
  url: https://oqro.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oqro.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://oqro.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://oqro.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://oqro.io/terms
created: '2026-11-20'
description: 'OQRO collects US public-market disclosures and explains each one in plain words, with a link to the official filing: insider trades, stock trades by members of Congress, hedge fund 13F holdings, federal contracts, lobbying, mergers and acquisitions, company financials and official economic series. The data is available on the website, through a read-only REST API and through a remote MCP server. The API and the MCP server are free with an OQRO account; the API needs a personal key, and no credit card or paid subscription is required.'
image: https://oqro.io/opengraph-image?78b45d024353e2b9
jsonld:
- class_count: 1
  name: Oqro Io Context
  property_count: 1
  slug: oqro-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at oqro.io over streamable HTTP requiring OAuth; 54 tools listed.
  name: OQRO public disclosures
  slug: io-oqro-disclosures
modified: '2026-12-24'
name: OQRO
nav: Providers
network: true
overview: 'OQRO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Baskets API, Calendar API, Companies API, and 19 more. Tagged areas include Insider Trades, Politician Trades, Fund Moves, Federal Contracts, and Mergers and Acquisitions.


  The OQRO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OQRO''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, API reference, getting-started guide, and 39 more developer resources.'
plans:
- name: OQRO Plans Pricing
  plan_count: 3
  slug: oqro-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: OQRO Rate Limits
  slug: oqro-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: OQRO API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: oqro-io-rules
scopes:
- name: OQRO Scopes
  scope_count: 1
  slug: oqro-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.54
      facet: regulatory
      mean: 13.3
      score: 50.2
      weight: 0.15
    base: 57.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 50.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: OQRO Authentication
  slug: oqro-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: OQRO Domain Security
  slug: oqro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OQRO Vulnerability Disclosure
  slug: oqro-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: oqro-io-read-economic-series
  slug: oqro-io-read-economic-series
  url: https://artifacts.apis.io/oqro-io/skills/oqro-io-read-economic-series.md
- name: oqro-io-research-company-disclosures
  slug: oqro-io-research-company-disclosures
  url: https://artifacts.apis.io/oqro-io/skills/oqro-io-research-company-disclosures.md
- name: oqro-io-track-insider-and-congress-trades
  slug: oqro-io-track-insider-and-congress-trades
  url: https://artifacts.apis.io/oqro-io/skills/oqro-io-track-insider-and-congress-trades.md
slug: oqro-io
tags:
- Insider Trades
- Politician Trades
- Fund Moves
- Federal Contracts
- Mergers and Acquisitions
- Financial Data API
- US public filings
website: https://oqro.io/
---
