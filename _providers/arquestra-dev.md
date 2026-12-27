---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Read-only GET endpoints serving market cards by country (ISO 3166 alpha-3, ALL, EUI) and kind of work, plus firm and buyer cards, each as JSON or Markdown with its data date, chart-ready blocks and at
  name: Arquestra Consulting Market Radar Cards API
  slug: consulting-market-radar-cards-api
- description: 'Remote Streamable HTTP MCP server, read-only and without a key, for searching the public consulting calls open in Europe and the awards behind them: search and get calls, market summaries, buyers, top'
  name: Arquestra Consulting Radar MCP Server
  slug: consulting-radar-mcp-server
- description: 'Remote Streamable HTTP MCP server ("The pink elephant in the box") that walks an AI assistant through an audit of a data file before results are published from it: agree how to read each column, measu'
  name: Arquestra Audit MCP Server
  slug: audit-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/arquestra-dev/rate-limits/arquestra-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arquestra-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arquestra-dev/plans/arquestra-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arquestra-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arquestra-dev/conventions/arquestra-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arquestra-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arquestra-dev/security/arquestra-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arquestra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arquestra-dev/authentication/arquestra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arquestra-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/arquestra-dev/lifecycle/arquestra-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arquestra-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arquestra-dev/conformance/arquestra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arquestra-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arquestra-dev/llms/arquestra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arquestra-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/arquestra-dev/well-known/arquestra-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arquestra-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/arquestra-dev/well-known/arquestra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arquestra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/arquestra-dev/hosts/arquestra-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arquestra-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/arquestra-dev/vendors/arquestra-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arquestra-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://arquestra.dev/
- group: auth
  href: https://artifacts.apis.io/arquestra-dev/security/arquestra-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arquestra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arquestra-dev/security/arquestra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arquestra-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://arquestra.dev/assets/consulting/api
- group: start
  title: ''
  type: GettingStarted
  url: https://arquestra.dev/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://arquestra.dev/assets/consulting/plans
- group: start
  title: ''
  type: Login
  url: https://arquestra.dev/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arquestra.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arquestra.dev/privacy
- group: commercial
  title: ''
  type: License
  url: https://arquestra.dev/assets/consulting/licence
- group: company
  title: ''
  type: About
  url: https://arquestra.dev/about
- group: docs
  title: ''
  type: Documentation
  url: https://arquestra.dev/guides/find-public-consulting-tenders
- group: company
  title: ''
  type: Blog
  url: https://arquestra.dev/assets/consulting/monthly
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/pablo-ramossanchez/arquestra-audit-mcp
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://arquestra.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arquestra.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://arquestra.dev/privacy
created: '2026-12-24'
description: Arquestra runs the Consulting Market Radar, a free search engine for open public consulting tenders in Europe, built from TED and national procurement registers (PLACSP, BOAMP, oeffentlichevergabe.de, TenderNed, ANAC, DECP). It shows the calls open now with a page per call to prepare the bid, and who buys, who wins and at what price. For developers and AI agents it publishes read-only JSON and Markdown market, firm and buyer cards, a free no-key remote MCP server for searching calls and awards, and a separate MCP server for auditing a data file before publishing figures from it. Operated by Pablo Ramos-Sanchez, Frankfurt am Main (per the site's impressum).
image: https://arquestra.dev/arquestra-logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at arquestra.dev over streamable HTTP; 15 tools listed.
  name: Arquestra MCP servers
  slug: arquestra-consulting-radar
modified: '2026-12-24'
name: Arquestra
nav: Providers
network: true
overview: 'Arquestra is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Procurement, Tenders, Consulting, and Open Data.


  Arquestra''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Arquestra Plans Pricing
  plan_count: 2
  slug: arquestra-dev-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Arquestra Rate Limits
  slug: arquestra-dev-rate-limits
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.47
      facet: regulatory
      mean: 13.3
      score: 43.1
      weight: 0.15
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 90.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arquestra Authentication
  slug: arquestra-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Arquestra Domain Security
  slug: arquestra-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Arquestra Vulnerability Disclosure
  slug: arquestra-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arquestra-dev
tags:
- Company
- Public Procurement
- Tenders
- Consulting
- Open Data
- Europe
- MCP
- Market Intelligence
website: https://arquestra.dev/
---
