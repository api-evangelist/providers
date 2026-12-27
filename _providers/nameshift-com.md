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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Marketplace API for buying, selling, and auctioning premium domain names. Documentation appears at the dashboard but no OpenAPI spec was found.
  name: Nameshift API
  slug: nameshift-api
- description: 'Nameshift API as documented publicly: 89 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nameshift API
  slug: nameshift-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/nameshift-com/rules/nameshift-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nameshift-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nameshift-com/vocabulary/nameshift-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nameshift-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nameshift-com/conformance/nameshift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nameshift-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nameshift-com/well-known/nameshift-com-buy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nameshift-com-buy-security.txt
- group: agent
  href: https://artifacts.apis.io/nameshift-com/well-known/nameshift-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nameshift-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nameshift-com/hosts/nameshift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nameshift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nameshift-com/vendors/nameshift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nameshift-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nameshift.com/en-gb/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nameshift.com/en-gb/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://nameshift.com/en-gb/news
- group: start
  title: ''
  type: Login
  url: https://dashboard.nameshift.com/en-gb/auth/login
- group: auth
  href: https://artifacts.apis.io/nameshift-com/security/nameshift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nameshift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nameshift.com/
coverage:
  checked: '2026-11-19'
  detail: Dashboard documentation pages return HTML shells for OpenAPI URLs, no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://dashboard.nameshift.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nameshift is a marketplace platform that enables buying, selling, and auctioning of premium domain names. With over 2 million domains listed, the service offers tools for sellers to list portfolios, buyers to search and bid, and secure payment and transfer processes. Operating globally from its Netherlands headquarters, Nameshift provides low commissions, buyer protection, and fast domain transfers, serving both individual investors and corporate brands.
layout: provider
modified: '2026-11-19'
name: Nameshift
nav: Providers
network: true
overview: 'Nameshift is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Domains, Auctions, E-Commerce, and Global.


  The Nameshift catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Nameshift API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: nameshift-com-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nameshift Domain Security
  slug: nameshift-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nameshift-com
tags:
- Marketplace
- Domains
- Auctions
- E-Commerce
- Global
website: https://nameshift.com/
---
