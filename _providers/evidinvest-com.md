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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 1
  name: evidinvest-com Agentic Access
  operation_count: 60
  slug: evidinvest-com-agentic-access
  summary_line: 60 operations · 42 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST API exposing 54 financial data, valuation, SEC filing, and portfolio tools, every figure traceable to an SEC filing.
  name: EvidInvest Financial Data API
  slug: evidinvest-financial-data-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The Calculations API from evidinvest-com — 5 operation(s) for calculations.
  name: evidinvest-com Calculations API
  slug: evidinvest-com-calculations-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The Financial Data API from evidinvest-com — 13 operation(s) for financial data.
  name: evidinvest-com Financial Data API
  slug: evidinvest-com-financial-data-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Machine Payments API from evidinvest-com — 6 operation(s) for machine payments.
  name: evidinvest-com Machine Payments API
  slug: evidinvest-com-machine-payments-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The Market Data API from evidinvest-com — 5 operation(s) for market data.
  name: evidinvest-com Market Data API
  slug: evidinvest-com-market-data-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The Portfolio API from evidinvest-com — 2 operation(s) for portfolio.
  name: evidinvest-com Portfolio API
  slug: evidinvest-com-portfolio-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The SEC Filings API from evidinvest-com — 6 operation(s) for sec filings.
  name: evidinvest-com SEC Filings API
  slug: evidinvest-com-sec-filings-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The User Lists API from evidinvest-com — 6 operation(s) for user lists.
  name: evidinvest-com User Lists API
  slug: evidinvest-com-user-lists-api
- baseURL: https://mcp.evidinvest.com
  baseurl_source: declared
  description: The Valuation API from evidinvest-com — 17 operation(s) for valuation.
  name: evidinvest-com Valuation API
  slug: evidinvest-com-valuation-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/evidinvest-com/capabilities/evidinvest-com-capability-edges.yml
  title: evidinvest-com Business Capability Map
  type: CapabilityMap
  url: capabilities/evidinvest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evidinvest-com/mcp/evidinvest-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/evidinvest-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evidinvest-com/agentic-access/evidinvest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evidinvest-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/evidinvest-com/rules/evidinvest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evidinvest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/evidinvest-com/vocabulary/evidinvest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evidinvest-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/evidinvest-com/errors/evidinvest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evidinvest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evidinvest-com/conformance/evidinvest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evidinvest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evidinvest-com/llms/evidinvest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evidinvest-com-llms.txt
- group: other
  href: https://artifacts.apis.io/evidinvest-com/a2a/evidinvest-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/evidinvest-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/evidinvest-com/well-known/evidinvest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evidinvest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evidinvest-com/hosts/evidinvest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evidinvest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evidinvest-com/vendors/evidinvest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evidinvest-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://evidinvest.com/sign-up?redirect_url=%2Fsettings%2Fapi-keys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evidinvest
- group: auth
  href: https://artifacts.apis.io/evidinvest-com/authentication/evidinvest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evidinvest-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evidinvest-com/security/evidinvest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidinvest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evidinvest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://evidinvest.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://evidinvest.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://evidinvest.com/blog
- group: operate
  title: ''
  type: Support
  url: https://evidinvest.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidinvest.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evidinvest.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/evidinvest-com/terms/evidinvest-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evidinvest-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evidinvest-com/privacy/evidinvest-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evidinvest-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evidinvest-com/eligibility/evidinvest-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evidinvest-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evidinvest-com/ai-preferences/evidinvest-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evidinvest-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evidinvest-com/data-license/evidinvest-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evidinvest-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evidinvest/aether-developer
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://aether.evidinvest.com/mcp
  - status: null
    url: https://mcp.evidinvest.com/v1/openapi.json
  - status: null
    url: https://api.aether.evidinvest.com/mcp
  - status: 401
    url: https://mcp.evidinvest.com/mcp
  - status: 401
    url: https://evidinvest.com/api/graphql
  - status: 200
    url: https://evidinvest.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: EvidInvest provides a valuation platform that delivers fair value estimates for over 500 US public companies, derived from SEC filings using seven independent methods. The service offers a web interface and a free REST API for developers to retrieve valuation data, sector information, and financial metrics without requiring an account. EvidInvest aims to democratize financial analysis by making rigorous valuation models accessible via both UI and programmatic access.
image: https://evidinvest.com/logo-1800x500.png
layout: provider
modified: '2026-10-30'
name: evidinvest-com
nav: Providers
network: true
overview: 'evidinvest-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Calculations API, Financial Data API, Machine Payments API, and 6 more. Tagged areas include Company, Finance, Valuation, and Data.


  The evidinvest-com catalog on APIs.io includes 1 Spectral governance ruleset.


  evidinvest-com''s developer surface includes signup flow, authentication, documentation, pricing, engineering blog, support, and 23 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: evidinvest-com API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: evidinvest-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 34.2
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: evidinvest-com Authentication
  slug: evidinvest-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: evidinvest-com Domain Security
  slug: evidinvest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evidinvest-com
tags:
- Company
- Finance
- Valuation
- Data
website: https://evidinvest.com/
---
