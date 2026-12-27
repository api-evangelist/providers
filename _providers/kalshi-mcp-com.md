---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ''
  name: Kalshi MCP API
  slug: mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kalshi-mcp-com/plans/kalshi-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kalshi-mcp-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kalshi-mcp-com/changelog/kalshi-mcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kalshi-mcp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/kalshi-mcp-com/conformance/kalshi-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalshi-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kalshi-mcp-com/llms/kalshi-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalshi-mcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kalshi-mcp-com/well-known/kalshi-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kalshi-mcp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kalshi-mcp-com/well-known/kalshi-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kalshi-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kalshi-mcp-com/hosts/kalshi-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kalshi-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalshi-mcp-com/vendors/kalshi-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kalshi-mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kalshi-mcp.com/terms
- group: auth
  title: ''
  type: Security
  url: https://kalshi-mcp.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kalshi-mcp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://kalshi-mcp.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://kalshi-mcp.com/changelog
- group: auth
  href: https://artifacts.apis.io/kalshi-mcp-com/security/kalshi-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kalshi-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kalshi-mcp-com/security/kalshi-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalshi-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kalshi-mcp.com/
coverage:
  checked: '2026-11-13'
  detail: MCP endpoint https://kalshi-mcp.com/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://kalshi-mcp.com/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-13'
description: Kalshi MCP provides a Model Context Protocol server that connects AI assistants like ChatGPT, Claude, and Gemini to Kalshi prediction markets. It offers free public market data, paid tiers for portfolio and trading tools, and non‑custodial integration using users' own Kalshi keys. The service emphasizes encrypted credential storage and member‑directed tool configuration.
image: https://kalshi-mcp.com/opengraph-image
layout: provider
modified: '2026-11-13'
name: Kalshi MCP
nav: Providers
network: true
overview: 'Kalshi MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Artificial Intelligence, Prediction Markets, and Non-custodial.


  Kalshi MCP''s developer surface includes changelog and 15 more developer resources.'
plans:
- name: Kalshi MCP Plans Pricing
  plan_count: 5
  slug: kalshi-mcp-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalshi-mcp-com/kalshi-mcp-com-2026-12-08T222351.png
security:
- kind: domain-security
  name: Kalshi MCP Domain Security
  slug: kalshi-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kalshi MCP Vulnerability Disclosure
  slug: kalshi-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kalshi-mcp-com
tags:
- Company
- Finance
- Artificial Intelligence
- Prediction Markets
- Non-custodial
website: https://kalshi-mcp.com/
---
