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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Goldbridge's partner program page advertises an "Open API Architecture" with "marketplace-ready integrations with comprehensive documentation. Built for the PMS ecosystem." No public API reference, Op
  name: Goldbridge Partner API
  slug: goldbridge-partner-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/goldbridge/conformance/goldbridge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goldbridge-conformance.yml
- group: other
  href: https://artifacts.apis.io/goldbridge/hosts/goldbridge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goldbridge-hosts.yml
- group: other
  href: https://artifacts.apis.io/goldbridge/vendors/goldbridge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goldbridge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goldbridge/security/goldbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldbridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goldbridgebanking.com/
- group: start
  title: ''
  type: Login
  url: https://app.goldbridgebanking.com/
created: '2026-12-16'
description: Goldbridge (Goldbridge Technologies, Inc., Y Combinator-backed) is a spend intelligence platform for real estate owners. It connects to a portfolio's property management system (PMS) and related accounts, scans invoices, contracts, bills, balances and payment flows, and surfaces hidden NOI across property taxes, vendor contracts, utilities, rebates and idle cash. Its partner offering pairs a real estate corporate card with FDIC-insured deposit accounts that earn earnings credit rate (ECR) credits to offset PMS fees, with automated trust compliance and GL sync.
image: https://www.trygoldbridge.com/logos/goldbridge-full.png
layout: provider
modified: '2026-12-16'
name: Goldbridge
nav: Providers
network: true
overview: Goldbridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Management, Fintech, and Spend Management.
plans:
- name: Goldbridge Plans Pricing
  plan_count: 0
  slug: goldbridge-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Goldbridge Rate Limits
  slug: goldbridge-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Goldbridge Domain Security
  slug: goldbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goldbridge
tags:
- Company
- Real Estate
- Property Management
- Fintech
- Spend Management
- Corporate Cards
- Banking
website: https://www.goldbridgebanking.com/
---
