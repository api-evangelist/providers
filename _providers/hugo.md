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
  href: https://artifacts.apis.io/hugo/security/hugo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withhugo.com
- group: start
  title: ''
  type: SignUp
  url: https://app.withhugo.com/
- group: start
  title: ''
  type: Login
  url: https://app.withhugo.com/
- group: operate
  title: ''
  type: Support
  url: https://withhugo.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withhugo.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withhugo.com/legal
- group: commercial
  href: https://artifacts.apis.io/hugo/terms/hugo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hugo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hugo/privacy/hugo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hugo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hugo/eligibility/hugo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hugo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hugo/data-license/hugo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hugo-data-license.yml
created: '2026-07-17'
description: Hugo is a mobile-first, usage-based car insurance company that lets drivers turn coverage on and off from their phone and pay in short intervals rather than a large upfront down payment. Through the Hugo app and web portal, customers can activate liability or comprehensive coverage in minutes, get instant proof of insurance, auto-reload their balance, and extend protection as needed. Hugo positions itself as a modern, micropayment alternative to traditional insurers for budget-conscious and gig-economy drivers, and is a seed-stage InsurTech company backed by Canaan Partners. Hugo operates in select U.S. states with expansion underway. Hugo is a consumer insurance application and does not currently publish a public API or developer program.
image: https://www.withhugo.com/images/social.png
layout: provider
modified: '2026-07-19'
name: Hugo
nav: Providers
network: true
overview: 'Hugo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Car Insurance, and Automotive.


  Hugo''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/hugo/hugo-2026-07-25T221625.png
security:
- kind: domain-security
  name: Hugo Domain Security
  slug: hugo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hugo
tags:
- Company
- Insurance
- Insurtech
- Car Insurance
- Automotive
- Usage-Based Insurance
- Micropayments
- Mobile
- Consumer
website: https://withhugo.com
---
