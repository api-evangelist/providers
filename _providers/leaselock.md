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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://leaselock.com
- group: company
  title: ''
  type: About
  url: https://leaselock.com/about/
- group: company
  title: ''
  type: Blog
  url: https://leaselock.com/market-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://leaselock.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://leaselock.com/contact-page/
- group: operate
  title: ''
  type: FAQ
  url: https://leaselock.com/how-it-works/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leaselock
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leaselock.com/terms-and-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaselock.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://leaselock.com/compliance/
- group: build
  href: https://artifacts.apis.io/leaselock/packages/leaselock-packages.yml
  title: ''
  type: Packages
  url: packages/leaselock-packages.yml
- group: agent
  href: https://artifacts.apis.io/leaselock/llms/leaselock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaselock-llms.txt
- group: auth
  href: https://artifacts.apis.io/leaselock/security/leaselock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaselock-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leaselock/terms/leaselock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leaselock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leaselock/privacy/leaselock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaselock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leaselock/eligibility/leaselock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leaselock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leaselock/ai-preferences/leaselock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leaselock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leaselock/data-license/leaselock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leaselock-data-license.yml
created: '2026-07-17'
description: LeaseLock is an insurtech platform for rental housing that replaces the traditional cash security deposit with lease insurance. Its Zero Deposit program embeds coverage into the lease through a signed addendum, removing thousands of dollars of move-in cost for residents while protecting owners and operators against unpaid rent and damage. LeaseLock Shield applies AI to ledger data, market trends and lease profiles to underwrite risk, and LeaseLock Central gives property teams a portal for claims, support tickets and training. Founded in 2016 and headquartered in Dallas, Texas, the company says it integrates with all major property management systems, but publishes no public developer API, developer portal, API reference or client SDKs — integration is arranged as a managed engagement. Its public engineering output is two open-source PostgreSQL extensions, pgasync and pgflow.
image: https://leaselock.com/wp-content/uploads/2024/01/multiple-modern-apartment-buildings.jpg
layout: provider
modified: '2026-07-19'
name: LeaseLock
nav: Providers
network: true
overview: 'LeaseLock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Real Estate, and Rental Housing.


  LeaseLock''s developer surface includes engineering blog, support, FAQ, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaselock/leaselock-2026-07-25T224811.png
security:
- kind: domain-security
  name: LeaseLock Domain Security
  slug: leaselock-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leaselock
tags:
- Company
- Insurance
- Insurtech
- Real Estate
- Rental Housing
- Property Management
- Risk Management
- Financial Services
website: https://leaselock.com
---
