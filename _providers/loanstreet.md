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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LoanStreet provides a fintech API for loan data exchange, servicing, reporting and analytics. Documentation is hosted on the help site, but the OpenAPI spec is gated behind authentication.
  name: LoanStreet API
  slug: loanstreet-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/loanstreet/well-known/loanstreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loanstreet-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.loan-street.com/
- group: operate
  title: ''
  type: Support
  url: https://help.loan-street.com/knowledge
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loan-street.com/
- group: company
  title: ''
  type: Blog
  url: https://loan-street.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.loan-street.com/
- group: other
  href: https://artifacts.apis.io/loanstreet/hosts/loanstreet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loanstreet-hosts.yml
- group: other
  href: https://artifacts.apis.io/loanstreet/vendors/loanstreet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/loanstreet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loanstreet/security/loanstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loanstreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loan-street.com
coverage:
  checked: '2026-12-19'
  detail: OpenAPI spec endpoints return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.loan-street.com/openapi.json
  - status: 401
    url: https://api.loan-street.com/openapi.yaml
  - status: 401
    url: https://api.loan-street.com/swagger.json
  - status: 401
    url: https://api.loan-street.com/v1/openest.json
  - status: 401
    url: https://api.loan-street.com/api-docs
  - status: 401
    url: https://api.loan-street.com/docs
  - status: 401
    url: https://api.loan-street.com/redoc
  reason: auth-required
  state: gated
created: '2026-12-06'
description: LoanStreet is a fintech platform that streamlines loan sharing, servicing, reporting and analytics for credit unions, banks and direct lenders. It offers a fully integrated online marketplace to trade, manage and scale loan portfolios, providing tools for loan servicing, reporting, analytics and compliance. The company positions itself as a leading loan technology innovator, delivering SaaS solutions and a secure API for loan data exchange and secondary market transactions.
layout: provider
modified: '2026-12-06'
name: LoanStreet
nav: Providers
network: true
overview: 'LoanStreet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Loans, Marketplace, and Software-as-a-Service.


  LoanStreet''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loanstreet/loanstreet-2026-12-08T225108.png
security:
- kind: domain-security
  name: LoanStreet Domain Security
  slug: loanstreet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loanstreet
tags:
- Fintech
- Loans
- Marketplace
- Software-as-a-Service
website: https://loan-street.com
---
