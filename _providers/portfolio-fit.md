---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/portfolio-fit/security/portfolio-fit-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/portfolio-fit-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/portfolio-fit/well-known/portfolio-fit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portfolio-fit-well-known.yml
- group: other
  href: https://artifacts.apis.io/portfolio-fit/hosts/portfolio-fit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portfolio-fit-hosts.yml
- group: other
  href: https://artifacts.apis.io/portfolio-fit/vendors/portfolio-fit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portfolio-fit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/portfolio-fit/security/portfolio-fit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/portfolio-fit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/portfolio-fit/security/portfolio-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portfolio-fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portfolio.fit/
- group: docs
  title: ''
  type: Documentation
  url: https://portfolio.fit/mcp-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://portfolio.fit/mcp-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://portfolio.fit/accounts/signup/
- group: operate
  title: ''
  type: Support
  url: https://portfolio.fit/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portfolio.fit/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portfolio.fit/privacy/
coverage:
  checked: '2026-11-21'
  detail: Provider only offers an MCP endpoint returning 405 for GET and no OpenAPI or GraphQL spec is publicly accessible.
  evidence:
  - status: 405
    url: https://portfolio.fit/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PortfolioFit provides AI‑driven portfolio analysis directly within your agent. Users can submit holdings, mandates, or time‑series data and receive compliance checks, risk metrics, and traceable results. The service offers demo data, supports OAuth‑based connections, and exposes a remote MCP endpoint for integration.
layout: provider
modified: '2026-11-21'
name: PortfolioFit
nav: Providers
network: true
overview: 'PortfolioFit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Portfolio, Analytics, and Agents.


  PortfolioFit''s developer surface includes documentation, API reference, getting-started guide, support, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PortfolioFit Domain Security
  slug: portfolio-fit-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PortfolioFit Vulnerability Disclosure
  slug: portfolio-fit-vulnerability-disclosure
  summary_line: no policy recorded
slug: portfolio-fit
tags:
- Finance
- Artificial Intelligence
- Portfolio
- Analytics
- Agents
website: https://portfolio.fit/
---
