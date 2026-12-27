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
  type: Website
  url: https://www.artafinance.com
- group: company
  title: ''
  type: About
  url: https://www.artafinance.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.artafinance.com/insights
- group: operate
  title: ''
  type: Support
  url: https://faq.artafinance.com
- group: start
  title: ''
  type: SignUp
  url: https://www.artafinance.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.artafinance.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artafinance.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artafinance.com/terms-of-service
- group: auth
  title: ''
  type: Disclosures
  url: https://www.artafinance.com/disclosures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arta-finance/
- group: auth
  href: https://artifacts.apis.io/arta/security/arta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arta-domain-security.yml
created: '2026-07-17'
description: Arta Finance (Arta Finance Wealth Management LLC) is a global digital wealth management platform that gives accredited investors and professionals from leading technology companies access to sophisticated investment strategies historically reserved for the ultra-wealthy and institutions. Its products include a High-Yield Cash Reserve (an automated U.S. Treasuries portfolio), curated private-market funds spanning private equity, private credit, real estate, venture capital and hedge funds, bespoke structured investments, private placement life insurance, and AI-assisted portfolio tools (AI for Wealth). Founded by former Google executives and backed by Ribbit Capital and other venture investors, Arta is an SEC-registered investment adviser (with a Singapore entity regulated by the Monetary Authority of Singapore), with clearing and custody provided by Pershing LLC. Arta operates as a consumer/member wealth application and does not publish a public developer API, SDKs, or MCP surface.
image: https://artafinance.com/icons/icon-512x512.png
layout: provider
modified: '2026-07-18'
name: Arta
nav: Providers
network: true
overview: 'Arta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Investing, and Private Markets.


  Arta''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arta/arta-2026-07-25T201323.png
security:
- kind: domain-security
  name: Arta Domain Security
  slug: arta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arta
tags:
- Company
- Fintech
- Wealth Management
- Investing
- Private Markets
- Alternative Investments
- Financial Services
- Investment Adviser
website: https://www.artafinance.com
---
