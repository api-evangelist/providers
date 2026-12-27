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
- group: auth
  href: https://artifacts.apis.io/fidelity-investments/security/fidelity-investments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fidelity-investments-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fidelity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fidelity-investments
- group: company
  title: ''
  type: Website
  url: https://www.fidelity.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.fidelity.com/go/marketplace/overview
- group: other
  title: ''
  type: Institutional
  url: https://institutional.fidelity.com/
- group: other
  title: ''
  type: Wealthscape
  url: https://wealthscape.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.fidelity.com/about-fidelity/corporate
- group: company
  title: ''
  type: News
  url: https://www.fidelity.com/about-fidelity/newsroom
- group: company
  title: ''
  type: Careers
  url: https://jobs.fidelity.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.fidelity.com/customer-service/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fidelity.com/privacy/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fidelity.com/customer-service/conditions-of-use
- group: start
  title: ''
  type: Login
  url: https://login.fidelity.com/
- group: other
  href: https://artifacts.apis.io/fidelity-investments/privacy/fidelity-investments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fidelity-investments-privacy-policy.yml
created: '2026-05-05'
description: One of the largest financial services companies in the world providing investment management, retirement planning, brokerage, and wealth management services. Manages trillions of dollars in assets and serves tens of millions of individual investors and institutions. Fidelity does not run a public developer portal; partner integrations are delivered through curated marketplace relationships and through Fidelity Institutional / Wealthscape for advisors.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fidelity-investments.png
layout: provider
modified: '2026-05-16'
name: Fidelity Investments
nav: Providers
network: true
overview: 'Fidelity Investments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Asset Management, Brokerage, Wealth Management, and Retirement.


  Fidelity Investments'' developer surface includes product news and 14 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.6
      score: 8.4
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fidelity-investments/fidelity-investments-2026-06-20T181152.png
security:
- kind: domain-security
  name: Fidelity Investments Domain Security
  slug: fidelity-investments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fidelity-investments
tags:
- Financial Services
- Asset Management
- Brokerage
- Wealth Management
- Retirement
website: https://www.fidelity.com/
---
