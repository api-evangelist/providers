---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/capi-money/security/capi-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capi-money-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://capimoney.com/blog
- group: company
  title: ''
  type: Website
  url: https://capimoney.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.capimoney.com/sign-up?locale=en
- group: start
  title: ''
  type: Login
  url: https://app.capimoney.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://capi-money.zendesk.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capimoney.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capimoney.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CapiMoney
- group: other
  href: https://artifacts.apis.io/capi-money/privacy/capi-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capi-money-privacy-policy.yml
created: '2026-07-17'
description: Capi Money is a cross-border payments fintech that lets businesses pay their suppliers in more than 30 currencies, targeting importers in Africa and other emerging markets who have historically faced high fees and multi-week settlement times on international invoices. Founded in 2023 by Mitch Riley and Scott Liddle and headquartered in Wilmington, Delaware, the company offers instant FX rate quotes, settlement within 24 hours, real-time payment tracking, and holds customer funds with licensed financial institutions. Capi is a Y Combinator company backed by Creandum, Firstminute Capital, and Raba, having raised roughly EUR 17.2 million in Series A funding. The product is delivered through a web application (app.capimoney.com) and an FX Partner Program; there is no public developer API, OpenAPI definition, or developer portal published at this time.
image: https://cdn.sanity.io/images/y6kgvqnx/production/06bbda02dacbc705e032a3cc5b100e7855872d4e-700x301.png
layout: provider
modified: '2026-10-06'
name: Capi Money
nav: Providers
network: true
overview: 'Capi Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Foreign Exchange.


  Capi Money''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.44
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - north-america
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capi-money/capi-money-2026-07-25T204411.png
security:
- kind: domain-security
  name: Capi Money Domain Security
  slug: capi-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capi-money
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Foreign Exchange
- International Payments
- Emerging Markets
- Africa
website: https://capimoney.com/
---
