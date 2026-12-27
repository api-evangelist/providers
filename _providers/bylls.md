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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bylls/vendors/bylls-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bylls-vendors.yml
- group: agent
  href: https://artifacts.apis.io/bylls/llms/bylls-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bylls-llms.txt
- group: auth
  href: https://artifacts.apis.io/bylls/well-known/bylls-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bylls-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bylls/well-known/bylls-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bylls-well-known.yml
- group: other
  href: https://artifacts.apis.io/bylls/hosts/bylls-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bylls-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bullbitcoin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bullbitcoin.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://bullbitcoin.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.bullbitcoin.com/
- group: auth
  href: https://artifacts.apis.io/bylls/security/bylls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bylls-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bullbitcoin.com/
coverage:
  checked: '2026-11-16'
  detail: No public API documentation or machine‑readable contract is provided; the site only offers a payment service.
  evidence:
  - status: 200
    url: https://www.bullbitcoin.com/
  reason: tenant-only
  state: none
created: '2026-11-16'
description: Bylls is a Canadian Bitcoin payment service integrated with Bull Bitcoin, allowing users to pay bills and make purchases using Bitcoin. The service is highlighted on Bull Bitcoin’s website, where customers report using Bylls to pay internet bills, conduct recurring purchases, and benefit from fast support. Bylls positions itself as a convenient, crypto‑friendly payment option for Canadians seeking to use Bitcoin for everyday transactions.
image: https://www.bullbitcoin.com/_next/static/media/default-meta.b9aebde5.jpg
layout: provider
modified: '2026-11-16'
name: Bylls
nav: Providers
network: true
overview: 'Bylls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Bitcoin, Cryptocurrency, and Canada.


  Bylls'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bylls Domain Security
  slug: bylls-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bylls
tags:
- Company
- Payments
- Bitcoin
- Cryptocurrency
- Canada
- Financial Services
website: https://bullbitcoin.com/
---
