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
  url: https://www.jetty.com
- group: company
  title: ''
  type: About
  url: https://www.jetty.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.jetty.com/blog
- group: operate
  title: ''
  type: Support
  url: https://jettyplusrhino.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://jettyplusrhinospartners.zendesk.com/hc/en-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jetty.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetty.com/privacy
- group: auth
  href: https://artifacts.apis.io/jetty/security/jetty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetty-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jetty/terms/jetty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jetty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jetty/privacy/jetty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jetty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jetty/eligibility/jetty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jetty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jetty/data-license/jetty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jetty-data-license.yml
created: '2026-07-17'
description: 'Jetty is a financial-services company built for the real estate industry, making renting more accessible and affordable for renters while helping property managers reduce risk and bad debt. Following its merger with Rhino, Jetty operates across more than 6 million rental units in the United States and offers three core products: Jetty Deposit, a security-deposit replacement that swaps large cash deposits for a low monthly or one-time payment; Jetty Protect, integrated renters insurance and liability coverage; and Jetty Credit, a rent-reporting and credit-building service that helps renters establish credit history while lowering delinquencies for property managers. Jetty is backed by Ribbit Capital. No public developer/API surface is currently published; this profile is maintained in the API Evangelist network as a company record.'
image: https://assets.jetty.com/1631113925-how-we-re-building-the-financial-services-platform-for-real-estate.png?auto=format&fit=max&w=1200
layout: provider
modified: '2026-07-19'
name: Jetty
nav: Providers
network: true
overview: 'Jetty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Renters Insurance, Security Deposit, and Real Estate.


  Jetty''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jetty/jetty-2026-07-25T223136.png
security:
- kind: domain-security
  name: Jetty Domain Security
  slug: jetty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jetty
tags:
- Company
- Insurtech
- Renters Insurance
- Security Deposit
- Real Estate
- PropTech
- Fintech
- Credit Building
website: https://www.jetty.com
---
