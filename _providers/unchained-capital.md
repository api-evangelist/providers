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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/unchained-capital/security/unchained-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unchained-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unchained.com/
- group: operate
  title: ''
  type: Support
  url: https://help.unchained.com/
- group: company
  title: ''
  type: Blog
  url: https://www.unchained.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unchained-capital
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unchained.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.unchained.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://my.unchained.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unchained.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unchained.com/privacy
- group: operate
  href: https://artifacts.apis.io/unchained-capital/changelog/unchained-capital-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unchained-capital-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.unchained.com/legal-regulatory
- group: agent
  href: https://artifacts.apis.io/unchained-capital/llms/unchained-capital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unchained-capital-llms.txt
- group: build
  href: https://artifacts.apis.io/unchained-capital/packages/unchained-capital-packages.yml
  title: ''
  type: Packages
  url: packages/unchained-capital-packages.yml
- group: design
  href: https://artifacts.apis.io/unchained-capital/conformance/unchained-capital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unchained-capital-conformance.yml
- group: design
  href: https://artifacts.apis.io/unchained-capital/lifecycle/unchained-capital-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unchained-capital-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/unchained-capital/terms/unchained-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unchained-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unchained-capital/privacy/unchained-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unchained-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unchained-capital/eligibility/unchained-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unchained-capital-eligibility.yml
created: '2026-08-02'
description: Unchained (Unchained Capital, Inc.) is an Austin, Texas bitcoin-native financial services company built around collaborative multisig custody. Clients hold bitcoin in 2-of-3 multisig vaults where the client holds two keys and Unchained holds one, so no single party — including Unchained — can move funds unilaterally, and clients can recover independently with open-source tooling such as Caravan and Sparrow. On top of that custody base Unchained offers a trading desk for buying and selling bitcoin directly to cold storage, bitcoin-backed loans, the Unchained IRA (Traditional, Roth, SEP and 401(k) rollovers), business and trust vaults, inheritance planning, and — through Gannett Trust and Gannett Wealth Advisors — fiduciary trust and wealth advisory services. Unchained publishes no public REST or GraphQL API; its public developer surface is a set of open-source bitcoin libraries (unchained-bitcoin, unchained-wallets, hermit, and the Caravan multisig coordinator, now maintained
  in the caravan-bitcoin organization) plus an llms.txt for AI agents.
image: https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69b7f0c8519a0659d860ca54_Unchained%20logo.svg
layout: provider
modified: '2026-08-02'
name: Unchained Capital
nav: Providers
network: true
overview: 'Unchained Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Cryptocurrency, Financial Services, and Custody.


  Unchained Capital''s developer surface includes support, engineering blog, pricing, signup flow, changelog, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 19.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unchained-capital/unchained-capital-2026-09-02T164832.png
security:
- kind: domain-security
  name: Unchained Capital Domain Security
  slug: unchained-capital-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: unchained-capital
tags:
- Company
- Bitcoin
- Cryptocurrency
- Financial Services
- Custody
- Wealth Management
- Lending
- Retirement
- Trading
- Open Source
website: https://www.unchained.com/
---
