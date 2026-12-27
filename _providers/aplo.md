---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/aplo/conformance/aplo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aplo-conformance.yml
- group: other
  href: https://artifacts.apis.io/aplo/hosts/aplo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aplo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aplo/security/aplo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aplo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aplo.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.aplo.io/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.aplo.io/rss/
- group: start
  title: ''
  type: SignUp
  url: https://www.aplo.io/sign-up/
- group: start
  title: ''
  type: Login
  url: https://sheeldmatch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aplo.io/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aplocrypto/
coverage:
  checked: '2026-12-09'
  detail: 'Aplo says onboarded clients get "full self-service access via GUI or API" after KYB, but publishes no API reference, contract or developer portal: aplo.io has no docs pages in its sitemap, the sheeldmatch.com client app denies spec paths (403 AccessDenied), and github.com/sheeldmarket holds no public repositories.'
  evidence:
  - status: 200
    url: https://www.aplo.io/our-product/
  - status: 200
    url: https://www.aplo.io/sitemap.xml
  - status: 403
    url: https://sheeldmatch.com/openapi.json
  - status: 0
    url: https://docs.aplo.io/
  reason: customer-only-docs
  state: gated
created: '2026-12-09'
description: Aplo (formerly SheeldMarket; Aplo SAS, Paris) is a digital-assets prime broker for financial institutions -- asset managers, hedge funds, neobrokers, fintechs and Web3 foundations -- offering agency execution with smart order routing and execution algorithms across multiple crypto liquidity venues, RFQ, synthetic pairs and qualified custody, authorised as a MiCA Crypto-Asset Service Provider by the French AMF. Clients trade through a web GUI or an API that is provided to onboarded clients after KYB; no public API documentation or contract is published.
image: https://www.aplo.io/wp-content/uploads/2024/12/Aplo.jpeg
layout: provider
modified: '2026-12-09'
name: Aplo
nav: Providers
network: true
overview: 'Aplo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, Prime Brokerage, and Trading.


  Aplo''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: Aplo Plans Pricing
  plan_count: 0
  slug: aplo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Aplo Rate Limits
  slug: aplo-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 20.6
      score: 18.4
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aplo Domain Security
  slug: aplo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aplo
tags:
- Company
- Cryptocurrency
- Digital Assets
- Prime Brokerage
- Trading
- Custody
- Financial Services
- MiCA
website: https://www.aplo.io/
---
