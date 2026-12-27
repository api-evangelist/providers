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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Anonymous crypto exchange API providing asset catalogue and exchange operations.
  name: ChangeNOW Exchange API
  slug: changenow-exchange-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/changenow-io/well-known/changenow-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/changenow-io-status-security.txt
- group: design
  href: https://artifacts.apis.io/changenow-io/vocabulary/changenow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/changenow-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/changenow-io/conformance/changenow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/changenow-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/changenow-io/llms/changenow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changenow-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/changenow-io/well-known/changenow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/changenow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/changenow-io/hosts/changenow-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/changenow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/changenow-io/vendors/changenow-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/changenow-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://changenow.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.changenow.io/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.changenow.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://changenow.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://changenow.io/press
- group: company
  title: ''
  type: Blog
  url: https://changenow.io/blog
- group: auth
  href: https://artifacts.apis.io/changenow-io/security/changenow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changenow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://changenow.io/
- group: other
  href: https://artifacts.apis.io/changenow-io/privacy/changenow-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/changenow-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/changenow-io/eligibility/changenow-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/changenow-io-eligibility.yml
created: '2026-11-03'
description: ChangeNOW is a crypto super‑app that empowers newcomers, professionals and businesses to handle their Web3 finances in a simple and secure way. Since 2017 it has evolved from a fast, secure instant crypto exchange to a platform where millions of users worldwide safely store, exchange, trade and stake over 1,000 crypto assets, supporting 47 fiat currencies across 175+ countries.
image: https://changenow.io/images/changenow-logo-new.png
layout: provider
modified: '2026-11-03'
name: ChangeNOW
nav: Providers
network: true
overview: 'ChangeNOW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Exchange, Finance, Web3, and Platform.


  ChangeNOW''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/changenow-io/changenow-io-2026-12-08T195814.png
security:
- kind: domain-security
  name: ChangeNOW Domain Security
  slug: changenow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: changenow-io
tags:
- Cryptocurrency
- Exchange
- Finance
- Web3
- Platform
- Company
website: https://changenow.io/
---
