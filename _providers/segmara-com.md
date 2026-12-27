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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Segmara Agentic Access
  operation_count: 29
  slug: segmara-com-agentic-access
  summary_line: 29 operations · 2 acting
api_count: 1
apis:
- description: Hosted Streamable-HTTP Model Context Protocol server exposing SEC EDGAR insider trades, 8-K, 13F, Form D, IPO lock-up, financials and pre-IPO fund tools to AI agents, usable with no key for a small fr
  name: Segmara SEC EDGAR MCP Server
  slug: segmara-mcp-server
- baseURL: https://segmara.com
  baseurl_source: declared
  description: The Public API from Segmara, for public.
  name: Segmara Public API
  slug: segmara-com-public-api
- baseURL: https://segmara.com
  baseurl_source: declared
  description: The X402 API from Segmara, for x402.
  name: Segmara X402 API
  slug: segmara-com-x402-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/segmara-com/agentic-access/segmara-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/segmara-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/segmara-com/rate-limits/segmara-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/segmara-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/segmara-com/plans/segmara-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segmara-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/segmara-com/rules/segmara-com-rules.yml
  title: ''
  type: Spectral
  url: rules/segmara-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/segmara-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/segmara-com/conventions/segmara-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/segmara-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/segmara-com/sandbox/segmara-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/segmara-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/segmara-com/security/segmara-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/segmara-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/segmara-com/authentication/segmara-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/segmara-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/segmara-com/errors/segmara-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/segmara-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/segmara-com/conformance/segmara-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/segmara-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/segmara-com/llms/segmara-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segmara-com-llms.txt
- group: other
  href: https://artifacts.apis.io/segmara-com/a2a/segmara-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/segmara-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/segmara-com/mcp/segmara-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/segmara-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/segmara-com/well-known/segmara-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/segmara-com-security.txt
- group: agent
  href: https://artifacts.apis.io/segmara-com/well-known/segmara-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/segmara-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/segmara-com/hosts/segmara-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/segmara-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/segmara-com/integrations/segmara-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/segmara-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/segmara-com/vendors/segmara-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/segmara-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://segmara.com/
- group: auth
  href: https://artifacts.apis.io/segmara-com/security/segmara-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/segmara-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/segmara-com/security/segmara-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segmara-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://segmara.com/edgar-venture-index/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://segmara.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://segmara.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://segmara.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segmara.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segmara.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://segmara.com/pro
created: '2026-12-23'
description: 'Segmara is an independent SEC EDGAR research publisher that serves live US filings data to people and AI agents: Form 4 insider trades, Form 8-K catalysts, 13F institutional holdings, Form D private raises, S-1 and IPO lock-up schedules, XBRL company financials and SEC N-PORT pre-IPO venture fund marks. It ships a REST API described by a published OpenAPI document, a hosted Streamable-HTTP MCP server, an A2A agent card, zero-auth public JSON and RSS feeds, Slack/Discord/email/webhook filing alerts and embeddable widgets, paid per call through x402/MPP stablecoin payments, a free sandbox key, a 30-day pass or monthly plans.'
image: https://segmara.com/media/sec-lockups-dec-2026-card.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at segmara.com over streamable HTTP requiring an API key; 28 tools listed.
  name: Segmara SEC EDGAR MCP Server
  slug: segmara-edgar-index
modified: '2026-12-23'
name: Segmara
nav: Providers
network: true
overview: 'Segmara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public API, X402 API, and 1 more. Tagged areas include Company, SEC EDGAR, Financial Data, Insider Trading, and IPOs.


  The Segmara catalog on APIs.io includes 1 Spectral governance ruleset.


  Segmara''s developer surface includes sandbox, authentication, documentation, pricing, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: Segmara Plans Pricing
  plan_count: 6
  slug: segmara-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Segmara Rate Limits
  slug: segmara-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Segmara API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 2
  slug: segmara-com-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 54.4
    developer_ergonomics: 41.3
    discoverability: 91.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Segmara Authentication
  slug: segmara-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Segmara Domain Security
  slug: segmara-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Segmara Vulnerability Disclosure
  slug: segmara-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: filing-alerts
  slug: segmara-com-filing-alerts
  url: https://artifacts.apis.io/segmara-com/skills/segmara-com-filing-alerts.md
- name: segmara-com-get-company-overview
  slug: segmara-com-get-company-overview
  url: https://artifacts.apis.io/segmara-com/skills/segmara-com-get-company-overview.md
- name: ipo-lockup-watch
  slug: segmara-com-ipo-lockup-watch
  url: https://artifacts.apis.io/segmara-com/skills/segmara-com-ipo-lockup-watch.md
- name: ticker-sec-dossier
  slug: segmara-com-ticker-sec-dossier
  url: https://artifacts.apis.io/segmara-com/skills/segmara-com-ticker-sec-dossier.md
slug: segmara-com
tags:
- Company
- SEC EDGAR
- Financial Data
- Insider Trading
- IPOs
- MCP
- x402
- Investment Research
website: https://segmara.com/
---
