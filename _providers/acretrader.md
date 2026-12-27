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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://acretrader.com/
- group: start
  title: ''
  type: SignUp
  url: https://acretrader.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acretrader.com/company/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acretrader.com/company/privacy
- group: operate
  title: ''
  type: Support
  url: https://acretrader.com/company/contact-us
- group: company
  title: ''
  type: Blog
  url: https://acretrader.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://api.acretrader.com/v1/cms/learn/rss
- group: start
  title: ''
  type: Login
  url: https://acretrader.com/sign-in
- group: company
  title: ''
  type: About
  url: https://acretrader.com/company/about-us
- group: operate
  title: ''
  type: FAQ
  url: https://acretrader.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acretrader
- group: auth
  href: https://artifacts.apis.io/acretrader/security/acretrader-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acretrader-domain-security.yml
- group: build
  href: https://artifacts.apis.io/acretrader/packages/acretrader-packages.yml
  title: ''
  type: Packages
  url: packages/acretrader-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acretrader/plans/acretrader-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acretrader-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acretrader/rate-limits/acretrader-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acretrader-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/acretrader/llms/acretrader-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acretrader-llms.txt
- group: commercial
  href: https://artifacts.apis.io/acretrader/terms/acretrader-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acretrader-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acretrader/privacy/acretrader-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acretrader-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acretrader/eligibility/acretrader-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acretrader-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acretrader/ai-preferences/acretrader-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acretrader-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acretrader/data-license/acretrader-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acretrader-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: AcreTrader ships only an end-user accredited-investor portal — the 101 KB sitemap contains no developer, API, docs or status page, and api.acretrader.com answers /healthz but 404s every OpenAPI, GraphQL, MCP and /.well-known/ path, serving only an undocumented CMS backend for the marketing site.
  evidence:
  - status: 404
    url: https://acretrader.com/llms.txt
  - status: 404
    url: https://acretrader.com/developers
  - status: 404
    url: https://api.acretrader.com/openapi.json
  - status: 404
    url: https://api.acretrader.com/graphql
  - status: 404
    url: https://api.acretrader.com/.well-known/agent-card.json
  - status: 200
    url: https://api.acretrader.com/healthz
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AcreTrader is a farmland investment platform headquartered in Fayetteville, Arkansas that lets accredited investors buy fractional, passive ownership stakes in individual US row-crop, permanent-crop and timberland farms. AcreTrader sources and vets each farm, then handles the legal entity, farm management and administration while investors earn returns from annual cash rent and long-term land appreciation. Securities are offered through North Capital Private Securities Corporation, a FINRA/SIPC member broker-dealer that is not an affiliate of the platform. Since 2018 AcreTrader has enabled investment in over 140 farmland properties spanning roughly 44,000 acres across 20 states, and its investment management arm, AcreTrader Management LLC, reports net IRR of 9.4% to 30.3% on realized deals. Proterra Investment Partners LP acquired AcreTrader in August 2025. AcreTrader publishes no public developer API, no developer portal and no machine-readable specification; contract discovery
  was run in full against acretrader.com and api.acretrader.com on 2026-08-10 and every discovery path returned 404.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acretrader.png
layout: provider
modified: '2026-08-10'
name: Acretrader
nav: Providers
network: true
overview: 'Acretrader is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Farmland, Investing, Alternative Investments, and Real Estate.


  Acretrader''s developer surface includes signup flow, support, engineering blog, FAQ, and 17 more developer resources.'
plans:
- name: Acretrader Plans Pricing
  plan_count: 0
  slug: acretrader-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Acretrader Rate Limits
  slug: acretrader-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acretrader/acretrader-2026-07-25T181516.png
security:
- kind: domain-security
  name: Acretrader Domain Security
  slug: acretrader-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acretrader
tags:
- Company
- Farmland
- Investing
- Alternative Investments
- Real Estate
- Fintech
- Agriculture
- Marketplace
- Farmland Investing
- Accredited Investors
- Private Placements
- AgTech
website: https://acretrader.com/
---
