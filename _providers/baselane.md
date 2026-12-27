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
  href: https://artifacts.apis.io/baselane/security/baselane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baselane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baselane.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.baselane.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.baselane.com/resources
- group: operate
  title: ''
  type: Support
  url: https://support.baselane.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baselane.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baselane.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://app.baselane.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.baselane.com
- group: commercial
  href: https://artifacts.apis.io/baselane/terms/baselane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baselane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baselane/privacy/baselane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baselane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baselane/eligibility/baselane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baselane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baselane/ai-preferences/baselane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baselane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baselane/data-license/baselane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baselane-data-license.yml
created: '2026-07-17'
description: 'Baselane is an all-in-one financial platform (financial operating system) for independent landlords and real estate investors, combining FDIC-insured landlord banking, automated rent collection, bookkeeping and expense tracking, analytics and reporting, and cash-flow tools in a single product. Banking services are provided through partner Thread Bank, and account connectivity to external banks is powered by Plaid. Baselane is a consumer/SMB fintech application (web and mobile apps) rather than an API platform: it publishes no first-party public developer API, developer portal, or API reference. It was surfaced as a portfolio company of Matrix Partners and added to the API Evangelist network. Sector: fintech / proptech.'
image: https://cdn.prod.website-files.com/682db4934265432d4c302617/69b17e4405a5f7a27a224959_baselane-opengraph.png
layout: provider
modified: '2026-07-18'
name: Baselane
nav: Providers
network: true
overview: 'Baselane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, PropTech, Landlord Banking, and Rent Collection.


  Baselane''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 11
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
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baselane/baselane-2026-07-25T202420.png
security:
- kind: domain-security
  name: Baselane Domain Security
  slug: baselane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baselane
tags:
- Company
- Fintech
- PropTech
- Landlord Banking
- Rent Collection
- Real Estate
- Banking
- Bookkeeping
website: https://baselane.com
---
