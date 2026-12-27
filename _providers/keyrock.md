---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://keyrock.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://keyrock.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/keyrock/security/keyrock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keyrock-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keyrock/security/keyrock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyrock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyrock.com/
- group: company
  title: ''
  type: About
  url: https://keyrock.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://keyrock.com/knowledge-hub/
- group: operate
  title: ''
  type: Support
  url: https://keyrock.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keyrock.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keyrock.com/privacy-complaints-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KeyrockEU
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keyrock
- group: agent
  href: https://artifacts.apis.io/keyrock/llms/keyrock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyrock-llms.txt
- group: build
  href: https://artifacts.apis.io/keyrock/packages/keyrock-packages.yml
  title: ''
  type: Packages
  url: packages/keyrock-packages.yml
- group: design
  href: https://artifacts.apis.io/keyrock/conformance/keyrock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyrock-conformance.yml
- group: auth
  href: https://artifacts.apis.io/keyrock/conformance/keyrock-conformance.yml
  title: ''
  type: Compliance
  url: conformance/keyrock-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/keyrock/plans/keyrock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keyrock-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/keyrock/terms/keyrock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keyrock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keyrock/privacy/keyrock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keyrock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keyrock/eligibility/keyrock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keyrock-eligibility.yml
coverage:
  checked: '2026-08-23'
  detail: Keyrock's own Yoast-generated llms.txt (HTTP 200) enumerates every public page on keyrock.com — five services, the FAQ, knowledge hub, testimonials, legal and about — and contains no developer, API, documentation or sign-up entry; the firm sells market making, OTC, options and onchain liquidity under bilateral contracts and reports to clients through a credentialed dashboard, so there is no public contract to harvest.
  evidence:
  - status: 200
    url: https://keyrock.com/llms.txt
  - status: 404
    url: https://keyrock.com/.well-known/api-catalog
  - status: 403
    url: https://keyrock.com/openapi.json
  - status: 404
    url: https://keyrock.com/.well-known/agent-card.json
  - status: 403
    url: https://trust.keyrock.com/
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'Keyrock is a digital asset market maker and liquidity provider founded in Brussels in 2017 and now operating as a global crypto investment group. It runs in-house algorithmic and high-frequency trading infrastructure to supply market making, over-the-counter (OTC) trading, an options desk, onchain/DEX liquidity, validator services, ecosystem development and a Smart Beta fund to token issuers, exchanges, brokerages and institutional counterparties across 85+ centralised and decentralised venues. Keyrock also publishes proprietary crypto, FX, commodity and US equity pricing into the Pyth Network oracle. Its commercial surface is bilateral rather than self-serve: engagements are contracted, and clients receive execution analytics and PnL attribution through a credentialed dashboard. As of this profiling round Keyrock publishes no public developer portal, API reference or machine-readable contract of any kind. The group holds a MiCA licence through its French entity Keyrock FR
  SAS and has publicly announced SOC 2 Type II compliance.'
image: https://avatars.githubusercontent.com/u/41155949?v=4
layout: provider
modified: '2026-10-06'
name: Keyrock
nav: Providers
network: true
overview: 'Keyrock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Making, Liquidity, Digital Assets, and Cryptocurrency.


  Keyrock''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Keyrock Plans Pricing
  plan_count: 0
  slug: keyrock-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 20.6
      score: 26.3
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keyrock/keyrock-2026-09-02T150032.png
security:
- kind: domain-security
  name: Keyrock Domain Security
  slug: keyrock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Keyrock Trust Center
  slug: keyrock-trust-center
  summary_line: SOC 2 Type 2, DORA
slug: keyrock
tags:
- Company
- Market Making
- Liquidity
- Digital Assets
- Cryptocurrency
- Trading
- OTC
- Options
- Market Data
- Financial Services
website: https://keyrock.com/
---
