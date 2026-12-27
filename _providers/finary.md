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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/finary/security/finary-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finary-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://finary.com/en/security
- group: auth
  href: https://artifacts.apis.io/finary/security/finary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finary-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finary/well-known/finary-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finary-security.txt
- group: agent
  href: https://artifacts.apis.io/finary/well-known/finary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finary-well-known.yml
- group: build
  href: https://artifacts.apis.io/finary/packages/finary-packages.yml
  title: ''
  type: Packages
  url: packages/finary-packages.yml
- group: design
  href: https://artifacts.apis.io/finary/lifecycle/finary-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finary-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://finary.statuspage.io
- group: agent
  href: https://artifacts.apis.io/finary/llms/finary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finary-llms.txt
- group: company
  title: ''
  type: Website
  url: https://finary.com
- group: company
  title: ''
  type: Blog
  url: https://finary.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://help.finary.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.finary.com/en/
- group: operate
  title: ''
  type: Community
  url: https://community.finary.com
- group: commercial
  title: ''
  type: Pricing
  url: https://finary.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.finary.com/v2/signup
- group: start
  title: ''
  type: Login
  url: https://app.finary.com/v2/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finary.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finary.com/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finary-wealth
- group: commercial
  href: https://artifacts.apis.io/finary/terms/finary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finary/privacy/finary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finary-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finary/eligibility/finary-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finary-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finary/ai-preferences/finary-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finary-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finary/data-license/finary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finary-data-license.yml
created: '2026-07-17'
description: Finary is a French fintech platform for personal wealth tracking and management that aggregates a user's entire net worth — stocks, funds, ETFs, cryptocurrency, real estate, savings, life insurance, startups and other alternative assets — into a single dashboard by connecting to 20,000+ banks and brokers worldwide. Beyond tracking, Finary offers fee detection, diversification and sector/geo allocation analysis, dividend monitoring, budgeting, in-app crypto buying/selling and staking, and life-insurance products. The company reports more than one million users and is regulated in France by the AMF and ACPR. Finary does not publish an official public REST API or SDKs; the app frontends talk to a private API that the developer community has reverse-engineered into an unofficial OpenAPI spec and language wrappers.
image: https://avatars.githubusercontent.com/u/66436486?v=4
layout: provider
modified: '2026-07-19'
name: Finary
nav: Providers
network: true
overview: 'Finary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Personal Finance, and Investing.


  Finary''s developer surface includes engineering blog, support, pricing, signup flow, and 21 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finary/finary-2026-10-11T185721.png
security:
- kind: domain-security
  name: Finary Domain Security
  slug: finary-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Finary Vulnerability Disclosure
  slug: finary-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: finary
tags:
- Company
- Fintech
- Wealth Management
- Personal Finance
- Investing
- Cryptocurrency
- Net Worth Tracking
- Account Aggregation
- Budgeting
website: https://finary.com
---
