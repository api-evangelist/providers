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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/linebank-com/vendors/linebank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linebank-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.linebank.com.tw/login
- group: company
  title: ''
  type: Website
  url: https://www.linebank.com.tw
- group: other
  href: https://artifacts.apis.io/linebank-com/hosts/linebank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linebank-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/linebank-com/security/linebank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linebank-com-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linebank.com.tw/terms
- group: company
  title: ''
  type: Blog
  url: https://corp.linebank.com.tw/blog?page=1
- group: operate
  title: ''
  type: Support
  url: https://www.linebank.com.tw/support/contact-us
coverage:
  checked: '2026-12-15'
  detail: The provider's domains return 404 for standard OpenAPI discovery paths and no documentation host is identified.
  evidence:
  - status: 404
    url: https://api.com.tw/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-14'
description: Linebank Com, operating as LINE Bank Taiwan Limited, offers a full suite of digital banking services including deposits, loans, foreign exchange, investment funds, and payment solutions. The platform emphasizes convenient mobile access, multi‑factor security, and integration with LINE messaging. It serves both personal and corporate customers in Taiwan, providing features such as pocket accounts, installment loans, FX remittance, and wealth‑investment products. The company is regulated by Taiwanese financial authorities and participates in deposit insurance schemes.
layout: provider
modified: '2026-12-14'
name: LINE Bank
nav: Providers
network: true
overview: 'LINE Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Fintech, Digital Banking, Taiwan, and Payments.


  LINE Bank''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 20.4
      score: 5.3
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LINE Bank Domain Security
  slug: linebank-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linebank-com
tags:
- Banking
- Fintech
- Digital Banking
- Taiwan
- Payments
- Investment
website: https://www.linebank.com.tw
---
