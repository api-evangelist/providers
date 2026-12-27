---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/stashaway/rate-limits/stashaway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stashaway-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.stashaway.sg/
- group: operate
  title: ''
  type: Support
  url: https://www.stashaway.sg/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.stashaway.sg/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stashaway.sg/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.stashaway.sg/register
- group: start
  title: ''
  type: Login
  url: https://app.stashaway.sg/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stashaway.sg/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stashaway.sg/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stashaway-engineering
- group: agent
  href: https://artifacts.apis.io/stashaway/llms/stashaway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stashaway-llms.txt
- group: build
  href: https://artifacts.apis.io/stashaway/packages/stashaway-packages.yml
  title: ''
  type: Packages
  url: packages/stashaway-packages.yml
- group: design
  href: https://artifacts.apis.io/stashaway/conformance/stashaway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stashaway-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stashaway/conformance/stashaway-conformance.yml
  title: ''
  type: Compliance
  url: conformance/stashaway-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stashaway/security/stashaway-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stashaway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stashaway/security/stashaway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stashaway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stashaway/security/stashaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stashaway-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stashaway/plans/stashaway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stashaway-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/stashaway/terms/stashaway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stashaway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stashaway/privacy/stashaway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stashaway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stashaway/eligibility/stashaway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stashaway-eligibility.yml
coverage:
  checked: '2026-08-29'
  detail: StashAway's only live API host, api.stashaway.sg, is the private mobile-app backend — its root returns a 68-byte company teaser and every other path, including /openapi.json, /graphql, /api-docs and every /.well-known/ path, returns 426 Upgrade Required from a client-version gate — and no developer.stashaway.com or developers.stashaway.com host exists at all, so there is no public API, SDK, webhook or developer portal to profile.
  evidence:
  - status: 426
    url: https://api.stashaway.sg/openapi.json
  - status: 200
    url: https://api.stashaway.sg/
  - status: 0
    url: https://developers.stashaway.com/
  - status: 404
    url: https://www.stashaway.sg/.well-known/api-catalog
  - status: 200
    url: https://www.stashaway.sg/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: 'StashAway is a digital wealth manager and robo-advisor headquartered in Singapore, operating as Asia Wealth Platform Pte Ltd under Monetary Authority of Singapore Capital Markets Services licence CMS100604 (issued May 2017). Founded in 2016, it offers goal-based, globally diversified ETF portfolios driven by its proprietary ERAA (Economic Regime-based Asset Allocation) framework, a self-directed ETF Explorer covering 80+ asset classes, Flexible, Thematic, Income, Responsible and Singapore-focused portfolios, StashAway Simple and Simple Plus cash management, and StashAway Reserve private-market access for accredited investors. It runs consumer web and mobile apps across Singapore, Malaysia, Hong Kong, Thailand and the UAE/MENA, with client assets held in segregated accounts at DBS, HSBC, Saxo Capital Markets and Lion Global. StashAway is an end-user wealth product: it publishes no public developer API, SDK or developer portal, though it does publish an llms.txt for AI agents
  and runs a public vulnerability disclosure programme.'
image: https://cms-assets.stashaway.com/202402_Website_Homepage_SG_b53f4d30db.jpg
layout: provider
modified: '2026-08-29'
name: StashAway
nav: Providers
network: true
overview: 'StashAway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Investing, Robo-Advisor, and Financial Services.


  StashAway''s developer surface includes support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: StashAway Plans Pricing
  plan_count: 0
  slug: stashaway-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: StashAway Rate Limits
  slug: stashaway-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 20.6
      score: 34.7
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stashaway/stashaway-2026-09-02T160817.png
security:
- kind: domain-security
  name: StashAway Domain Security
  slug: stashaway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StashAway Vulnerability Disclosure
  slug: stashaway-vulnerability-disclosure
  summary_line: Hackerone
slug: stashaway
tags:
- Company
- Wealth Management
- Investing
- Robo-Advisor
- Financial Services
- Asset Management
- ETFs
- Cash Management
- Fintech
- Singapore
- Private Markets
website: https://www.stashaway.sg/
---
