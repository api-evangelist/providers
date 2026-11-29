---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Algoum Agentic Access
  operation_count: 18
  slug: algoum-de-agentic-access
  summary_line: 18 operations
api_count: 2
apis:
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Ticker/CIK resolution and company search, the raw SEC filing behind every record, and the freshness of each data source.
  name: algoum-de Common API
  slug: algoum-de-common-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Material events a company has to disclose – leadership changes, mergers, bankruptcies, cyber incidents and more. Available as searchable history, as a cross-market feed and as a push stream.
  name: algoum-de Events API
  slug: algoum-de-events-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Buys and sells reported by officers, directors and 10% owners, plus the signals derived from them (cluster buys, buy/sell ratio). Source are the SEC forms 4 and 5, which reach the API within minutes o
  name: algoum-de Insider API
  slug: algoum-de-insider-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Quarterly portfolios of institutional investors and the aggregated picture per stock. 13F filings are due 45 days after quarter end, so the most recent quarter fills up over several weeks.
  name: algoum-de Institutional API
  slug: algoum-de-institutional-api
artifact_total: 27
asyncapis:
- description: ''
  name: Algoum De Webhooks
  slug: algoum-de-webhooks
common:
- group: design
  href: https://artifacts.apis.io/algoum-de/asyncapi/algoum-de-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/algoum-de-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/algoum-de/changelog/algoum-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/algoum-de-changelog.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/algoum-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algoum-de-security.txt
- group: auth
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algoum-de-api-security.txt
- group: agent
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algoum-de-well-known.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/algoum-de-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/agentic-access/algoum-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algoum-de-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/algoum-de/plans/algoum-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algoum-de-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://algoum.de/docs/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://algoum.de/docs/changelog
- group: agent
  href: https://artifacts.apis.io/algoum-de/llms/algoum-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algoum-de-llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://algoum.de/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://algoum.de/.well-known/api-catalog
- group: operate
  href: https://artifacts.apis.io/algoum-de/rate-limits/algoum-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algoum-de-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/rules/algoum-de-rules.yml
  title: ''
  type: Spectral
  url: rules/algoum-de-rules.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/json-ld/algoum-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algoum-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/algoum-de/vocabulary/algoum-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algoum-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/data-model/algoum-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algoum-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/conventions/algoum-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algoum-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/authentication/algoum-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algoum-de-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.algoum.de/v1/status
- group: design
  href: https://artifacts.apis.io/algoum-de/lifecycle/algoum-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algoum-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/errors/algoum-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algoum-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/conformance/algoum-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algoum-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/mcp/algoum-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algoum-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/hosts/algoum-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algoum-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algoum-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algoum.de/
- group: docs
  title: ''
  type: APIReference
  url: https://algoum.de/docs
- group: docs
  title: ''
  type: Documentation
  url: https://algoum.de/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://algoum.de/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://algoum.de/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algoum.de/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algoum.de/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://algoum.de/signup
- group: start
  title: ''
  type: Login
  url: https://algoum.de/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fi4all
- group: commercial
  href: https://artifacts.apis.io/algoum-de/terms/algoum-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algoum-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/privacy/algoum-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algoum-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/eligibility/algoum-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algoum-de-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/algoum-de/data-license/algoum-de-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algoum-de-data-license.yml
created: '2026-10-30'
description: algoum provides a SEC EDGAR API delivering insider trades, 8‑K filings and 13F data in clear, plain‑language JSON. It transforms official company disclosures into easy‑to‑read updates for investors and algorithmic traders, offering free access (currently an open test phase) and no ads; every request needs a free personal API key sent as a bearer token. The service includes real‑time streaming, MCP integration, and comprehensive documentation, aiming to make financial filings transparent and actionable.
finops:
- has_sources: true
  method: derived
  name: Algoum Finops
  primary_unit: requests
  service_category: ''
  slug: algoum-de-finops
  template: false
image: https://algoum.de/favicon.svg
json_schemas:
- name: ClusterBuy
  property_count: 15
  slug: algoum-de-cluster-buy
- name: Disclosure
  property_count: 7
  slug: algoum-de-disclosure
- name: Envelope
  property_count: 1
  slug: algoum-de-envelope
- name: Event
  property_count: 9
  slug: algoum-de-event
- name: Filing
  property_count: 6
  slug: algoum-de-filing
- name: Holding
  property_count: 11
  slug: algoum-de-holding
- name: InsiderTransaction
  property_count: 20
  slug: algoum-de-insider-transaction
- name: InstitutionalSentiment
  property_count: 11
  slug: algoum-de-institutional-sentiment
- name: SourceStatus
  property_count: 5
  slug: algoum-de-source-status
- name: TickerEntry
  property_count: 3
  slug: algoum-de-ticker-entry
jsonld:
- class_count: 19
  name: Algoum De Context
  property_count: 71
  slug: algoum-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.algoum.de requiring an API key.
  name: Algoum MCP Server
  slug: algoum-de-mcp-yml
modified: '2026-10-30'
name: Algoum
nav: Providers
network: true
overview: 'Algoum publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including algoum-de Common API, algoum-de Events API, algoum-de Insider API, and 1 more. Tagged areas include Company, Finance, SEC, and Insider Trading.


  The Algoum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Algoum''s developer surface includes changelog, pricing, authentication, API reference, documentation, getting-started guide, support, and 36 more developer resources.'
plans:
- name: Algoum Plans Pricing
  plan_count: 1
  slug: algoum-de-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Algoum Rate Limits
  slug: algoum-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Algoum API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 3
  slug: algoum-de-rules
scopes:
- name: Algoum Scopes
  scope_count: 0
  slug: algoum-de-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 20.6
      score: 43.5
      weight: 0.15
    base: 59.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.84
  coverage:
    artifact_dirs: 44
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 51.7
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/algoum-de/algoum-de-2026-11-03T120620.png
security:
- kind: authentication
  name: Algoum Authentication
  slug: algoum-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Algoum Domain Security
  slug: algoum-de-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Algoum Vulnerability Disclosure
  slug: algoum-de-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-recent-insider-transactions
  slug: algoum-de-get-recent-insider-transactions
slug: algoum-de
tags:
- Company
- Finance
- SEC
- Insider Trading
website: https://algoum.de/
---
