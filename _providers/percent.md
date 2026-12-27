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
- group: company
  title: ''
  type: BlogRSS
  url: https://percent.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/percent/security/percent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://percent.com
- group: start
  title: ''
  type: Portal
  url: https://portal.percent.com/investor
- group: company
  title: ''
  type: Blog
  url: https://percent.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://portal.percent.com/investor/account/signup
- group: start
  title: ''
  type: Login
  url: https://portal.percent.com/investor
- group: operate
  title: ''
  type: Support
  url: https://percent.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://percent.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://percent.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/percent/llms/percent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/percent-llms.txt
- group: commercial
  href: https://artifacts.apis.io/percent/terms/percent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/percent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/percent/privacy/percent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/percent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/percent/eligibility/percent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/percent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/percent/ai-preferences/percent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/percent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/percent/data-license/percent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/percent-data-license.yml
created: '2026-07-17'
description: Percent is a private credit platform that opens privately negotiated loans and debt financing from non-bank lenders to accredited and institutional investors, specialty-finance borrowers, and debt underwriters. The marketplace lets individual accredited investors access institutional-grade private credit deals (asset-backed securities and corporate loans) with entry points from $500 for direct deals, $5,000 for diversified Blended Notes, and $50,000 for Separately Managed Accounts, alongside a secondary market for eligible positions. Percent Securities, LLC is a U.S. registered broker-dealer and member of FINRA and SIPC; Percent Advisors LLC provides advisory services. Investor, borrower, and manager workflows run through authenticated portals; the public percent.com surface is marketing, education, performance, and regulatory disclosure. Percent has no public developer API — programmatic/deal-level access is not published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/percent.png
layout: provider
modified: '2026-10-06'
name: Percent
nav: Providers
network: true
overview: 'Percent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Private Credit, Investing, and Debt Capital Markets.


  Percent''s developer surface includes developer portal, engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/percent/percent-2026-09-02T151031.png
security:
- kind: domain-security
  name: Percent Domain Security
  slug: percent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: percent
tags:
- Company
- Fintech
- Private Credit
- Investing
- Debt Capital Markets
- Broker-Dealer
- Asset-Backed Securities
- Financial Services
website: https://percent.com
---
