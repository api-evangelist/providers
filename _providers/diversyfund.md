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
  url: https://diversyfund.com/
- group: company
  title: ''
  type: About
  url: https://diversyfund.com/about
- group: company
  title: ''
  type: Blog
  url: https://diversyfund.com/insights-education
- group: operate
  title: ''
  type: Support
  url: https://diversyfund.com/support
- group: operate
  title: ''
  type: Contact
  url: https://diversyfund.com/contact
- group: start
  title: ''
  type: Login
  url: https://portal.diversyfund.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://portal.diversyfund.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diversyfund.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diversyfund.com/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://diversyfund.com/documents
- group: company
  title: Forge Global secondary-market listing
  type: Investors
  url: https://forgeglobal.com/diversyfund_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diversyfund/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DiversyFund
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/DiversyFund
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/diversyfund/
- group: agent
  href: https://artifacts.apis.io/diversyfund/llms/diversyfund-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diversyfund-llms.txt
- group: auth
  href: https://artifacts.apis.io/diversyfund/security/diversyfund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diversyfund-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/diversyfund/terms/diversyfund-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diversyfund-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diversyfund/eligibility/diversyfund-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diversyfund-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/diversyfund/data-license/diversyfund-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diversyfund-data-license.yml
- group: other
  href: https://artifacts.apis.io/diversyfund/privacy/diversyfund-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diversyfund-privacy-policy.yml
created: '2026-08-04'
description: DiversyFund is a San Diego based private-markets investment platform that packages institutional-style fixed income and multifamily real estate offerings for individual accredited investors. Formed in 2016 and qualified under SEC Regulation A+, the firm acts as sponsor, developer and manager of its own funds rather than as a broker, and reports having acquired more than $300 million across 20+ multifamily properties for a base of 28,000+ investors. Its current offering, the Distressed Income Fund, is a Reg D 506(c) preferred-equity vehicle sold to accredited investors with a target allocation of $100K to $1M. Investing is transacted through a private, authenticated investor portal at portal.diversyfund.com (WorkOS AuthKit); DiversyFund publishes no public developer portal, API documentation, SDKs, or machine-readable API contract.
image: https://diversyfund.com/images/diversyfund-logo.svg
layout: provider
modified: '2026-08-04'
name: DiversyFund
nav: Providers
network: true
overview: 'DiversyFund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Investing, Private Markets, and Fixed Income.


  DiversyFund''s developer surface includes engineering blog, support, signup flow, legal docs, and 17 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diversyfund/diversyfund-2026-08-07T164422.png
security:
- kind: domain-security
  name: DiversyFund Domain Security
  slug: diversyfund-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diversyfund
tags:
- Company
- Real Estate
- Investing
- Private Markets
- Fixed Income
- Fintech
- Wealth Management
- Crowdfunding
website: https://diversyfund.com/
---
